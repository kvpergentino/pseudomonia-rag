<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/brand/banner-light.svg">
  <img alt="PseudomonIA: grounded RAG for antimicrobial prescribing, anchored in the WHO AWaRe antibiotic book. Peer-reviewed, Brazilian Journal of Infectious Diseases, 2026." src="docs/brand/banner-dark.svg" width="100%">
</picture>

<p>
<a href="https://doi.org/10.1016/j.bjid.2026.105539"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/badge-doi-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/brand/badge-doi-light.svg"><img alt="DOI 10.1016/j.bjid.2026.105539" src="docs/brand/badge-doi-dark.svg" height="32"></picture></a>
<a href="https://www.python.org/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/badge-python-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/brand/badge-python-light.svg"><img alt="Python 3.11" src="docs/brand/badge-python-dark.svg" height="32"></picture></a>
<a href="https://streamlit.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/badge-streamlit-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/brand/badge-streamlit-light.svg"><img alt="Streamlit app" src="docs/brand/badge-streamlit-dark.svg" height="32"></picture></a>
<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/badge-license-dark.svg"><source media="(prefers-color-scheme: light)" srcset="docs/brand/badge-license-light.svg"><img alt="MIT License" src="docs/brand/badge-license-dark.svg" height="32"></picture></a>
</p>

A Retrieval-Augmented Generation (RAG) assistant that answers antimicrobial-prescribing questions strictly from the WHO AWaRe antibiotic book. On 50 clinical questions, grounding the model in the book raised mean answer correctness from 0.447 to 0.855.

This repository accompanies the peer-reviewed study *Mitigating AI Hallucinations: RAG as Support for Safe Antimicrobial Prescribing in the Era of Artificial Intelligence* (Brazilian Journal of Infectious Diseases, 2026) and holds the demo app, the evaluation notebooks and the aggregated results. I built it with infectious disease physician [Dr. Luis Felipe Silva Visconde](https://www.linkedin.com/in/luis-felipe-visconde-87a329124/), who provided the clinical grounding and expert validation.

> **Why "PseudomonIA"?** A play on *Pseudomonas aeruginosa*, my favourite bacterium, and **IA**, the Portuguese acronym for artificial intelligence.

## Results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/results-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/brand/results-light.svg">
  <img alt="Answer correctness, mean over 50 clinical questions: LLM without RAG 0.447, RAG-Direct 0.763, RAG-MP 0.855." src="docs/brand/results-dark.svg" width="100%">
</picture>

| Metric (mean) | LLM, no RAG | RAG-Direct | RAG-MP |
|---|---|---|---|
| Answer correctness | 0.447 | 0.763 | **0.855** |
| Faithfulness | n/a | 0.947 | 0.960 |
| Context recall | n/a | 0.944 | **0.969** |

RAG-MP reached the highest correctness. RAG-Direct was the most consistent, with the lowest standard deviation (0.097). Full tables are in [`results/`](results/README.md).

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/architecture-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/brand/architecture-light.svg">
  <img alt="Architecture. Built once: the WHO AWaRe book is split into 564 chunks, embedded with embedding-001 (768 dimensions) and indexed in Qdrant Cloud. At question time: the Streamlit app sends the question to LangChain, which retrieves context from Qdrant with RAG-Direct (k = 10) or RAG-MP (original plus 3 variant queries); Gemini 2.0 Flash writes a grounded answer back to the clinician." src="docs/brand/architecture-dark.svg" width="100%">
</picture>

Three configurations were compared:

- **Baseline:** the language model answers directly, with no external knowledge.
- **RAG-Direct:** vector similarity search retrieves the ten most relevant chunks (k = 10) and passes them to the model as context.
- **RAG-MP:** LangChain's `MultiQueryRetriever` rewrites the question from three more perspectives before retrieval, producing broader context.

**Stack:** Python 3.11, LangChain 0.2.5, Streamlit, Qdrant Cloud, Google Gemini 2.0 Flash (temperature 0.2), `models/embedding-001` (768 dimensions, cosine similarity).

## Clinical grounding

The knowledge base is the WHO **AWaRe** classification (Access, Watch, Reserve), which groups antibiotics by appropriate use and by their role in driving resistance. Content comes from the "Hospital Facility", "Reserve Antibiotics" and "Dosing Guidance" chapters for adult patients.

The 50 validation questions cover three areas of infectious disease practice: **prescribing**, **mechanism of action** and **spectrum of activity**. An infectious disease physician wrote and validated the answers and their supporting contexts. RAG only guarantees that answers stay faithful to the source; the source and the questions are what make them clinically meaningful.

## Methodology

- **Knowledge base:** the WHO AWaRe book split into 564 chunks, embedded and indexed in Qdrant Cloud.
- **Validation reference:** 50 clinical questions with expert-written answers and the exact supporting contexts (`data/golden_dataset.json`).
- **Evaluation:** the RAGAs framework over the 50 questions, with Gemini 2.0 Flash as the evaluator, measuring answer correctness, faithfulness, answer relevancy, context recall and context precision.

## The app

![Streamlit interface](docs/screenshot_app_translated.png)

*Interface recreated with the text translated to English; the original prototype runs in Portuguese.*

## Running the demo

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Add your credentials. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and fill in `GOOGLE_API_KEY`, `QDRANT_URL` and `QDRANT_API_KEY`. On Streamlit Community Cloud, set the same keys under **App settings > Secrets**.

3. Launch:

   ```bash
   streamlit run app.py
   ```

The demo reads from a pre-built Qdrant Cloud collection. The notebooks in `notebooks/` document how the results were produced and need the same credentials plus an indexed collection.

## Repository structure

```
app.py                     Streamlit demo (RAG-Direct)
requirements.txt           Pinned dependencies
data/                      Clinical validation reference (golden dataset)
notebooks/                 Result collection and RAGAs evaluation
results/                   Aggregated evaluation tables
docs/                      Screenshot, poster and README graphics
```

## Publication

Visconde LFS, Anastacio KVPR. Mitigating AI Hallucinations: RAG as Support for Safe Antimicrobial Prescribing in the Era of Artificial Intelligence. *Braz J Infect Dis*. 2026;30 Suppl 1:105539. DOI: [10.1016/j.bjid.2026.105539](https://doi.org/10.1016/j.bjid.2026.105539).

Special issue of the XXIV Brazilian Congress of Infectious Diseases (INFECTO 2025), organised by the Brazilian Society of Infectious Diseases (SBI). Presented as a poster in Florianópolis, 16 to 19 September 2025: [`docs/poster_bjid.jpeg`](docs/poster_bjid.jpeg). [Full article on the BJID site](https://bjid.org.br/en-mitigating-ai-hallucinations-rag-as-articulo-S1413867026009293).

<details>
<summary><b>Abstract</b></summary>

**Introduction / Objectives.** Antimicrobial resistance (AMR) is a global health emergency, often fueled by inappropriate antibiotic use. This study investigates the potential of Artificial Intelligence to improve clinical decision-making by evaluating a Retrieval-Augmented Generation (RAG) model applied to antimicrobial prescribing by non-infectious disease physicians. The focus is a moderation tool operating over a free-access generative AI (Gemini 2.0) to reduce hallucinations — plausible-sounding but technically incorrect answers — common in isolated, unmoderated LLMs.

**Methodology.** Three moderation workflows were tested to steer the LLM toward evidence-based, concise and source-validated answers grounded in the WHO AWaRe antibiotic book. A conversational agent was developed and three models compared: (I) LLM without RAG (control), (II) RAG with Direct Vector Retrieval (RAG-Direct), and (III) RAG with Multi-Perspective Optimized Retrieval (RAG-MP). Evaluation used 50 challenge questions grounded in real clinical scenarios, assessed with the RAGAs framework (accuracy, faithfulness, retrieval effectiveness).

**Results.** RAG substantially increased the mean correctness of responses from 0.447 in the control model to 0.763 (RAG-Direct) and 0.855 (RAG-MP). RAG-MP achieved the highest mean accuracy and contextual recall (0.969); RAG-Direct showed greater consistency (SD = 0.097).

**Conclusion.** The RAG architecture proved an effective, accessible and flexible solution to promote informational safety in AI-generated antimicrobial prescriptions. Choosing between RAG-Direct and RAG-MP requires balancing stability versus maximum accuracy, with both options technically viable and adaptable to different health services.

</details>

## Authors

- **Kathelyn Vitoria Pergentino Reis Anastacio** (me): study design, data engineering and RAG implementation.
- **[Dr. Luis Felipe Silva Visconde](https://www.linkedin.com/in/luis-felipe-visconde-87a329124/)**: infectious disease physician; clinical grounding, question design and expert validation (corresponding author).

## Disclaimer

This is an academic prototype for research and education. Its answers are not medical advice and do not replace clinical judgement.

## License

Released under the [MIT License](LICENSE).
