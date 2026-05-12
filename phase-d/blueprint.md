# Production Blueprint

## Section 1: SLO Definition
| Metric | Target | Alert Threshold | Severity |
|---|---|---|---|
| Faithfulness | ≥ 0.85 | < 0.80 for 30 min | P2 |
| Answer Relevancy | ≥ 0.80 | < 0.75 for 30 min | P2 |
| Context Precision | ≥ 0.70 | < 0.65 for 1h | P3 |
| Context Recall | ≥ 0.75 | < 0.70 for 1h | P3 |
| P95 Latency (with guardrails) | < 2.5s | > 3s for 5 min | P1 |
| Guardrail Detection Rate | ≥ 90% | < 85% | P2 |
| False Positive Rate | < 5% | > 10% | P2 |

## Section 2: Architecture Diagram
```mermaid
graph TD
    A[User Input] --> B[L1: Input Guards]
    B --> C{PII OK?}
    C -->|Yes| D{Topic OK?}
    C -->|No| Z[Refuse]
    D -->|Yes| E[L2: RAG LLM]
    D -->|No| Z
    E --> F[L3: Llama Guard]
    F -->|Safe| G[Response to User]
    F -->|Unsafe| Z
    G --> H[L4: Audit Log Async]
```

## Section 3: Alert Playbook

### Incident 1: Faithfulness drops < 0.80
**Severity:** P2
**Detection:** Continuous eval alert
**Likely causes:** Retriever returning bad chunks; LLM prompt drift; Document corpus updated without re-index
**Investigation steps:** Check CP score same timeframe; Check prompt version; Check document update log
**Resolution:** Re-index or tune retriever; rollback prompt; re-run indexing pipeline

### Incident 2: Guardrail L1 Latency P95 Spikes > 100ms
**Severity:** P2
**Detection:** Prometheus/Grafana latency alert
**Likely causes:** Presidio NER model overloaded; High payload size from attacker (DoS attempt); Container resource throttling
**Investigation steps:** Check CPU utilization on Presidio pod; Check incoming request size distribution; Verify if specific IP is spamming
**Resolution:** Auto-scale Presidio pods; Implement strict input length truncation (< 2000 chars); Rate limit suspicious IPs.

### Incident 3: False Positive Rate > 10% on Topic Validator
**Severity:** P2
**Detection:** High user bounce rate / Manual Audit log review
**Likely causes:** Topic embeddings shifted; New legitimate topics were launched without updating the allowed topic vector space
**Investigation steps:** Extract top 50 "Off-topic" refused queries; Cluster them to see if they align with a new legitimate feature/product
**Resolution:** Update `ValidTopic` whitelist; Add embedding representations for the new queries; Re-deploy topic validator.

## Section 4: Cost Analysis
Monthly Cost Estimate (assumption: 100k queries/month)
| Component | Unit Cost | Volume | Monthly Cost |
|---|---|---|---|
| RAG generation (GPT-4o-mini) | $0.001/q | 100k | $100 |
| RAGAS continuous eval (1% sample) | $0.01/q | 1k | $10 |
| LLM Judge (T2 tier) | $0.001/q | 10k | $10 |
| Presidio (self-hosted) | - | 100k | $0 |
| Llama Guard 3 API | $0.001/q | 100k | $100 |
| **Total** | | | **$220** |
