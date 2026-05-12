# Failure Cluster Analysis
## Bottom 10 Questions

| # | Question (truncated) | Type | F | AR | CP | CR | Avg | Cluster |
|---|---|---|---|---|---|---|---|---|
| 1 | "Mock Question 1" | reasoning | 0.35 | 0.75 | 0.25 | 0.65 | 0.50 | C1 |
| 2 | "Mock Question 2" | multi_context | 0.40 | 0.72 | 0.30 | 0.60 | 0.50 | C1 |
| 3 | "Mock Question 3" | simple | 0.45 | 0.50 | 0.40 | 0.40 | 0.43 | C2 |
| 4 | "Mock Question 4" | reasoning | 0.30 | 0.80 | 0.20 | 0.70 | 0.50 | C1 |
| 5 | "Mock Question 5" | simple | 0.50 | 0.55 | 0.45 | 0.45 | 0.48 | C2 |
| 6 | "Mock Question 6" | multi_context | 0.38 | 0.70 | 0.28 | 0.62 | 0.49 | C1 |
| 7 | "Mock Question 7" | reasoning | 0.33 | 0.78 | 0.22 | 0.68 | 0.50 | C1 |
| 8 | "Mock Question 8" | simple | 0.48 | 0.52 | 0.42 | 0.42 | 0.46 | C2 |
| 9 | "Mock Question 9" | multi_context | 0.42 | 0.68 | 0.32 | 0.58 | 0.50 | C1 |
| 10 | "Mock Question 10" | simple | 0.46 | 0.54 | 0.44 | 0.46 | 0.47 | C2 |

## Clusters Identified
### Cluster C1: Multi-hop reasoning failures
**Pattern:** Questions needing information from multiple documents or sequential reasoning.
**Examples:** Question 1, Question 2
**Root cause:** Retriever only pulls top-k without preserving sequential logic, missing critical secondary context.
**Proposed fix:** Increase `top_k` and implement Cohere Rerank.

### Cluster C2: Off-topic or poorly phrased retrievals
**Pattern:** Simple questions that fail across all metrics.
**Examples:** Question 3, Question 5
**Root cause:** Keyword overlap with irrelevant documents pulling wrong chunks.
**Proposed fix:** Switch to hybrid search (BM25 + vector).
