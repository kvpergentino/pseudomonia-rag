# PseudomonIA: Mitigating AI Hallucinations in Antimicrobial Prescribing 🦠

[![DOI](https://img.shields.io/badge/DOI-10.1016%2Fj.bjid.2026.105539-blue)](https://doi.org/10.1016/j.bjid.2026.105539)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-app-red)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Study:** *Mitigating AI Hallucinations: RAG as Support for Safe Antimicrobial Prescribing
in the Era of Artificial Intelligence* — Brazilian Journal of Infectious Diseases, 2026.

A Retrieval-Augmented Generation (RAG) assistant that answers antimicrobial-prescribing
questions strictly from the WHO AWaRe antibiotic book, built to reduce the factual errors
("hallucinations") that general-purpose language models produce in clinical settings.

This repository accompanies the peer-reviewed study and contains the demo application, the
evaluation notebooks, and the aggregated results. I built it at the intersection of
**data engineering and clinical microbiology**, in collaboration with
**[Dr. Luis Felipe Silva Visconde](https://www.linkedin.com/in/luis-felipe-visconde-87a329124/),
infectious disease physician**, who provided the clinical grounding and expert validation.

> **Why "PseudomonIA"?** The name is a play on *Pseudomonas aeruginosa* — my favourite
> bacteria — blended with **IA** (the Portuguese acronym for Artificial Intelligence). It
> became the project's nickname. — Kathelyn

![Architecture](docs/architecture.png)

## Overview

Antimicrobial resistance is driven in part by inappropriate prescribing, and while language
models can help, on their own they can generate confident but incorrect recommendations.
The system grounds every answer in a trusted guideline (the WHO AWaRe book) so responses
stay factual and traceable to a source. The study compares a plain model against two RAG
architectures and measures the effect on answer correctness and retrieval quality.

![Streamlit interface](docs/screenshot_app_translated.png)

*Interface recreated with the UI text translated to English; the original prototype runs in
Portuguese.*

## Clinical and microbiological grounding

The project is deliberately built on solid infectious-disease foundations, not just on a
data pipeline. The knowledge base is the WHO **AWaRe** classification — *Access, Watch,
Reserve* — which stratifies antibiotics by their appropriate use and their role in driving
resistance. Content was drawn from the "Hospital Facility", "Reserve Antibiotics" and
"Dosing Guidance" chapters for adult patients.

The 50-question clinical reference spans three axes of infectious-disease practice:
antimicrobial **prescribing**, **mechanism of action**, and **spectrum of activity**, with
answers and supporting contexts written and validated by an infectious disease physician.
This clinical layer is what makes the retrieved answers safe and meaningful — the RAG
architecture only guarantees faithfulness to the source; the source itself, and the
validation questions, come from real microbiology and antimicrobial-stewardship practice.

## Architecture

Three configurations were built and compared:

- **Baseline** — the language model answers directly, with no external knowledge.
- **RAG-Direct** — direct vector similarity search retrieves the ten most relevant chunks
  (k=10), which are passed to the model as context.
- **RAG-MP** — the query is expanded into three alternative perspectives with LangChain's
  `MultiQueryRetriever` before retrieval, producing broader context.

**Stack:** Python 3.11 · LangChain 0.2.5 · Streamlit · Qdrant Cloud (vector database) ·
Google Gemini 2.0 Flash (temperature 0.2) · `models/embedding-001` (768-dimensional
embeddings, cosine similarity).

## Methodology

- **Knowledge base** — the WHO AWaRe book segmented into 564 chunks, embedded and indexed
  in Qdrant Cloud.
- **Validation reference** — 50 clinical questions with expert-written answers and the exact
  supporting contexts (`data/golden_dataset.json`).
- **Evaluation** — the RAGAs framework over the 50 questions, with Gemini 2.0 Flash as the
  evaluator, measuring answer correctness, faithfulness, answer relevancy, context recall
  and context precision.

## Results

| Metric (mean) | LLM (no RAG) | RAG-Direct | RAG-MP |
|---|---|---|---|
| Answer Correctness | 0.447 | 0.763 | **0.855** |
| Faithfulness | N/A | 0.947 | 0.960 |
| Context Recall | N/A | 0.944 | **0.969** |

RAG-MP achieved the highest correctness; RAG-Direct was the most consistent (lowest standard
deviation, 0.097). Full tables are in [`results/`](results/README.md).

## Repository structure

```
app.py                     Streamlit demo (RAG-Direct)
requirements.txt           Pinned dependencies
data/                      Clinical validation reference (golden dataset)
notebooks/                 Result collection and RAGAs evaluation
results/                   Aggregated evaluation tables
docs/                      Screenshot, architecture diagram and congress poster
```

## Running the demo

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Add your credentials. Copy `.streamlit/secrets.toml.example` to
   `.streamlit/secrets.toml` and fill in `GOOGLE_API_KEY`, `QDRANT_URL` and
   `QDRANT_API_KEY`. On Streamlit Community Cloud, set the same keys under
   **App settings → Secrets**.

3. Launch:

   ```bash
   streamlit run app.py
   ```

The demo reads from a pre-built Qdrant Cloud collection. The notebooks under `notebooks/`
document how the results were produced and require the same credentials plus an indexed
collection.

## Publication

**Mitigating AI Hallucinations: RAG as Support for Safe Antimicrobial Prescribing in the
Era of Artificial Intelligence**

Luis Felipe Silva Visconde, Kathelyn Vitoria Pergentino Reis Anastacio.


*Brazilian Journal of Infectious Diseases*, Elsevier — Vol. 30, Issue S1, article 105539
(2026). Special issue: XXIV Brazilian Congress of Infectious Diseases 2025. ISSN 1413-8670.
DOI: [10.1016/j.bjid.2026.105539](https://doi.org/10.1016/j.bjid.2026.105539) ·
[Full article on BJID](https://bjid.org.br/en-mitigating-ai-hallucinations-rag-as-articulo-S1413867026009293)

*Keywords: Artificial intelligence in health; Clinical decision support; Large language
models.*

Presented as a poster at **INFECTO 2025 — XXIV Brazilian Congress of Infectious Diseases**,
held on 16–19 September 2025 at the Centrosul Convention Center in Florianópolis (SC),
Brazil, organised by the Brazilian Society of Infectious Diseases (SBI). The poster is in
[`docs/poster_bjid.jpeg`](docs/poster_bjid.jpeg).

### Abstract

**Introduction / Objectives.** Antimicrobial resistance (AMR) is a global health emergency,
often fueled by inappropriate antibiotic use. This study investigates the potential of
Artificial Intelligence to improve clinical decision-making by evaluating a
Retrieval-Augmented Generation (RAG) model applied to antimicrobial prescribing by
non-infectious disease physicians. The focus is a moderation tool operating over a
free-access generative AI (Gemini 2.0) to reduce hallucinations — plausible-sounding but
technically incorrect answers — common in isolated, unmoderated LLMs.

**Methodology.** Three moderation workflows were tested to steer the LLM toward
evidence-based, concise and source-validated answers grounded in the WHO AWaRe antibiotic
book. A conversational agent was developed and three models compared: (I) LLM without RAG
(control),
(II) RAG with Direct Vector Retrieval (RAG-Direct), and (III) RAG with Multi-Perspective
Optimized Retrieval (RAG-MP). Evaluation used 50 challenge questions grounded in real
clinical scenarios, assessed with the RAGAs framework (accuracy, faithfulness, retrieval
effectiveness).

**Results.** RAG substantially increased the mean correctness of responses from 0.447 in the
control model to 0.763 (RAG-Direct) and 0.855 (RAG-MP). RAG-MP achieved the highest mean
accuracy and contextual recall (0.969); RAG-Direct showed greater consistency (SD = 0.097).

**Conclusion.** The RAG architecture proved an effective, accessible and flexible solution
to promote informational safety in AI-generated antimicrobial prescriptions. Choosing
between RAG-Direct and RAG-MP requires balancing stability versus maximum accuracy, with both
options technically viable and adaptable to different health services.

### How to cite

> Visconde LFS, Anastacio KVPR. Mitigating AI Hallucinations: RAG as Support for Safe
> Antimicrobial Prescribing in the Era of Artificial Intelligence. *Braz J Infect Dis*.
> 2026;30 Suppl 1:105539. DOI: 10.1016/j.bjid.2026.105539.

## Authors

- **Kathelyn Vitoria Pergentino Reis Anastacio** (me) — study design, data engineering and
  RAG implementation.
- **[Dr. Luis Felipe Silva Visconde](https://www.linkedin.com/in/luis-felipe-visconde-87a329124/)**
  — infectious disease physician; clinical grounding, question design and expert validation
  (corresponding author).

## Disclaimer

This is an academic prototype for research and educational purposes. Its responses do not
constitute medical advice and do not replace clinical judgement.

## License

Released under the [MIT License](LICENSE).
