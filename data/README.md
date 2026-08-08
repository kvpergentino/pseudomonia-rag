# Data

**`golden_dataset.json`** — the clinical validation reference: 50 questions across
antimicrobial prescribing, mechanism of action and spectrum of activity. Each record has a
`question`, the ideal `ground_truth_answer`, and the `ground_truth_contexts` (the exact
chunks required to answer it). It is the input for the evaluation notebooks.

The WHO AWaRe knowledge base (564 chunks) is served from a managed Qdrant Cloud collection
and is not stored here. The raw per-question result files and RAGAs score dumps were left
out on purpose; the aggregated tables in [`../results`](../results) are the reproducible
record of the evaluation.

> Source guideline: World Health Organization. *The WHO AWaRe (Access, Watch, Reserve)
> antibiotic book*. Geneva: WHO, 2022.
