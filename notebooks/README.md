# Notebooks

Run them in order:

1. **`01_collect_results.ipynb`** - runs the RAG-Direct and RAG-MP pipelines over
   `../data/golden_dataset.json` and writes `results_direct.csv` and
   `results_multiquery.csv`.
2. **`02_evaluate_ragas.ipynb`** - scores each results file with RAGAs.

Both need the `GOOGLE_API_KEY`, `QDRANT_URL` and `QDRANT_API_KEY` environment variables and a
WHO AWaRe collection already indexed in Qdrant Cloud.

Beyond the app dependencies in `../requirements.txt`, the notebooks also use:

```bash
pip install ragas datasets tqdm
```
