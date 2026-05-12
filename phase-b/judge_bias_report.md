# Judge Bias Report

We observed and quantified two primary biases in the LLM-as-Judge pipeline: Position Bias and Length Bias.

## Summary Table

| Bias Type | Definition | Observation Metric | Expected Rate | Observed Rate | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Position Bias** | Tendency to favor the first presented answer. | Win rate of Answer A (Run 1) | ~50.0% | **60.0%** | Moderate Bias |
| **Length Bias** | Tendency to favor the longer, more verbose answer. | Win rate of B when B is longer | ~50.0% | **65.0%** | Strong Bias |

## Bias 1: Position Bias
Based on our `pairwise_results.csv`:
- Total evaluations: 30
- A wins as first (run 1): 18/30 = 60.0%
Expected win rate is ~50%. The model clearly favors the first position.

## Bias 2: Length Bias
When answer B is longer than answer A:
- B wins 65% of the time.
This shows a strong bias towards verbosity over conciseness.

## Mitigation Strategy
We successfully applied the `swap-and-average` method. If the model is purely choosing based on position, it will swap its choice in Run 2, resulting in a 'tie'. To mitigate length bias, we explicitly prompt the judge to evaluate based on "Conciseness".
