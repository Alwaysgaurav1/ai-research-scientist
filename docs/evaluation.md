# Evaluation Framework

## Overview

The AI Research Scientist includes a built-in evaluation framework to measure the quality of:

1. **Retrieval** — How well does the system find relevant documents?
2. **Generation** — How faithful and relevant are the generated outputs?
3. **Research Quality** — How good are the gap analyses, hypotheses, and recommendations?

## Retrieval Metrics

| Metric | Description |
|--------|-------------|
| Recall@K | Fraction of relevant documents found in top-K results |
| Precision@K | Fraction of top-K results that are relevant |
| MRR | Mean Reciprocal Rank of the first relevant result |
| NDCG | Normalized Discounted Cumulative Gain |

## Generation Metrics

| Metric | Description |
|--------|-------------|
| Faithfulness | Are generated claims supported by retrieved evidence? |
| Answer Relevance | Does the output answer the research question? |
| Citation Correctness | Do citations point to the correct source? |
| Citation Completeness | Are all factual claims properly cited? |
| Context Utilization | How much of the retrieved context is used? |

## Research Quality Metrics

| Metric | Description |
|--------|-------------|
| Evidence Coverage | Are all major findings from retrieved papers captured? |
| Gap Detection Accuracy | Are identified gaps truly unexplored? |
| Hypothesis Grounding | Are hypotheses supported by cited evidence? |
| Experiment Plan Quality | Are experiment plans reproducible and complete? |

## Experiment Tracking

The system tracks:

- Embedding model and version
- Chunking strategy and parameters
- Retrieval parameters (top-K, fusion weights)
- Reranker model
- LLM model and version
- Prompt version
- Latency per component
- Token usage
- All metrics above

## Implementation Status

This framework will be implemented in Phase 12.
