# Results

Summary of the RAGAs evaluation over the 50-question clinical reference. Full per-metric
values are in [`summary_metrics.csv`](summary_metrics.csv).

## Answer quality

| Metric | Statistic | LLM (no RAG) | RAG-Direct | RAG-MP |
|---|---|---|---|---|
| **Answer Correctness** | Mean | 0.447 | 0.763 | **0.855** |
| | Median | 0.442 | 0.777 | 0.884 |
| | SD | 0.151 | **0.097** | 0.139 |
| **Faithfulness** | Mean | N/A | 0.947 | 0.960 |
| | Median | N/A | 1.000 | 1.000 |
| **Answer Relevancy** | Mean | 0.905 | 0.895 | 0.887 |

## Retrieval performance

| Metric | Statistic | RAG-Direct | RAG-MP |
|---|---|---|---|
| **Context Recall** | Mean | 0.944 | **0.969** |
| | SD | 0.121 | 0.067 |
| **Context Precision** | Mean | 0.813 | 0.837 |

RAG-MP reached the highest mean correctness, driven by superior context recall. RAG-Direct
was the most consistent (lowest SD in correctness). Both RAG variants were highly faithful
to the retrieved context (median 1.0), effectively removing hallucination.

N/A: Faithfulness does not apply to the baseline, which has no retrieved context.
