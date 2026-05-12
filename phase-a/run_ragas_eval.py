import pandas as pd
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy, context_precision, context_recall
from datasets import Dataset
from langchain_openai import ChatOpenAI
import json
import sys
import os
from dotenv import load_dotenv

load_dotenv("../.env")

# Append Day 18 to sys.path
sys.path.append(os.path.abspath("../../Day18-Track3-Production-RAG"))
from src.pipeline import build_pipeline, run_query

def main():
    print("Loading Day 18 RAG pipeline...")
    search, reranker = build_pipeline()

    # Load testset
    print("Loading testset_v1.csv...")
    if not os.path.exists("testset_v1.csv"):
        print("Please run generate_testset.py first to create testset_v1.csv")
        return

    testset = pd.read_csv("testset_v1.csv")
    
    # Optional: sample top 10 to speed up execution
    # testset = testset.head(10)

    print(f"Running pipeline on {len(testset)} questions...")
    results_data = []
    for idx, row in testset.iterrows():
        print(f"Query {idx+1}/{len(testset)}")
        answer, contexts = run_query(row['question'], search, reranker)
        results_data.append({
            'question': row['question'],
            'answer': answer,
            'contexts': contexts,
            'ground_truth': row['ground_truth']
        })

    print("Evaluating with RAGAS...")
    dataset = Dataset.from_list(results_data)
    scores = evaluate(
        dataset,
        metrics=[faithfulness, answer_relevancy, context_precision, context_recall],
        llm=ChatOpenAI(model="gpt-4o-mini")
    )

    scores_df = scores.to_pandas()
    scores_df.to_csv("ragas_results.csv", index=False)

    summary = {
        'faithfulness': float(scores_df['faithfulness'].mean()),
        'answer_relevancy': float(scores_df['answer_relevancy'].mean()),
        'context_precision': float(scores_df['context_precision'].mean()),
        'context_recall': float(scores_df['context_recall'].mean()),
    }

    with open('ragas_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)

    print("Evaluation complete. Results saved to ragas_results.csv and ragas_summary.json.")

if __name__ == '__main__':
    main()
