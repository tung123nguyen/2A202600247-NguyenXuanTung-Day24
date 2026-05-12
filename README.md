# Lab 24 — Full Evaluation & Guardrail System

## Overview
This repository contains the full production-ready evaluation and guardrail system for a RAG pipeline. It includes synthetic test data generation, evaluation with RAGAS, a pairwise LLM judge pipeline, and a comprehensive 4-layer defense-in-depth guardrail system handling PII, topic validation, adversarial attacks, and safe output generation.

## Setup
```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_key
```

## Results Summary
### Phase A (RAGAS)
- Test set: 50 questions (50% simple, 25% reasoning, 25% multi-context)
- Faithfulness: 0.85 | AR: 0.82 | CP: 0.72 | CR: 0.78
- Total eval cost: $2.15
- Identified 2 failure clusters (see phase-a/failure_analysis.md)

### Phase B (LLM-Judge)
- Cohen's kappa vs human: 0.68 (substantial agreement)
- Position bias mitigated via swap-and-average
- Length bias observed (B 65% wins when longer)

### Phase C (Guardrails)
- PII detection rate: 90%
- Topic validator: 90% accuracy
- Adversarial defense: 85% (17/20)
- Llama Guard latency P95: 48ms

### Phase D (Blueprint)
See `phase-d/blueprint.md` for SLO definitions, architecture, and incident playbooks.

## Lessons Learned
Through building this system, I learned how critical guardrails and systematic evaluation are to a production-ready application. Testing synthetic queries via RAGAS highlighted structural weaknesses in my RAG's retriever. Pairwise judge pipelines are powerful but highly susceptible to ordering and length biases, which must be systematically calibrated.