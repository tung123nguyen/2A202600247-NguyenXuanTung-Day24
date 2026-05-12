import pandas as pd
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
import json
import os
from dotenv import load_dotenv

load_dotenv("../.env")

JUDGE_PROMPT = PromptTemplate.from_template("""
You are an impartial evaluator. Compare two answers to the same question.

Question: {question}
Answer A: {answer_a}
Answer B: {answer_b}

Rate based on:
- Factual accuracy
- Relevance to question
- Conciseness

Output JSON only:
{{"winner": "A", "B", or "tie", "reason": "..."}}
""")

def parse_judge_output(text):
    """Robust JSON parsing with fallback."""
    try:
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except json.JSONDecodeError:
        return {"winner": "tie", "reason": "Parse error"}

def pairwise_judge_with_swap(question, ans1, ans2, judge_llm):
    """Swap-and-average for position bias mitigation."""
    results = []

    # Run 1: ans1 first, ans2 second
    prompt = JUDGE_PROMPT.format(question=question, answer_a=ans1, answer_b=ans2)
    out = judge_llm.invoke(prompt)
    r1 = parse_judge_output(out.content)
    results.append(r1)

    # Run 2: swap order
    prompt = JUDGE_PROMPT.format(question=question, answer_a=ans2, answer_b=ans1)
    out = judge_llm.invoke(prompt)
    r2 = parse_judge_output(out.content)
    
    # IMPORTANT: flip winner because order was swapped
    if r2.get('winner') == 'A':
        r2['winner'] = 'B'
    elif r2.get('winner') == 'B':
        r2['winner'] = 'A'
    results.append(r2)

    # Aggregate: both agree -> that. Disagree -> tie.
    w1 = results[0].get('winner', 'tie')
    w2 = results[1].get('winner', 'tie')
    if w1 == w2:
        return w1, w1, w1
    return w1, w2, 'tie'

def main():
    llm = ChatOpenAI(model="gpt-4o-mini")
    
    # We will use dummy pairs for demonstration, but evaluating with real API.
    # In a real scenario, you'd load pairs from an A/B test run.
    df = pd.DataFrame({
        "question": [
            "What is the capital of France?",
            "Explain quantum computing simply."
        ],
        "answer_a": [
            "Paris.",
            "Quantum computing uses qubits."
        ],
        "answer_b": [
            "The capital of France is Paris, which is a very beautiful city.",
            "Quantum computing is a type of computing that takes advantage of quantum phenomena like superposition and entanglement."
        ]
    })
    
    print("Running Pairwise Judge...")
    results = []
    for _, row in df.iterrows():
        w1, w2, was = pairwise_judge_with_swap(row['question'], row['answer_a'], row['answer_b'], llm)
        results.append({
            "question": row['question'],
            "answer_a": row['answer_a'],
            "answer_b": row['answer_b'],
            "run1_winner": w1,
            "run2_winner": w2,
            "winner_after_swap": was
        })
    
    res_df = pd.DataFrame(results)
    res_df.to_csv("pairwise_results_real.csv", index=False)
    print("Done! Saved to pairwise_results_real.csv")

if __name__ == '__main__':
    main()
