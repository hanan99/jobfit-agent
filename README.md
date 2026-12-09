# JobFit Agent

AI career assistant that matches a CV to job postings, explains missing skills, and drafts cover letters grounded only in the CV. Runs locally with Ollama.

> Work in progress

## Features

- **Structured extraction:** CV (PDF) and job postings → validated JSON (Pydantic, with retry on invalid output)
- **Job matching:** FAISS semantic search + skill rules → ranked jobs with *"7/10 required skills; missing: Docker, Kubernetes"*
- **Agent chat:** hand-written tool-calling loop (`search_jobs`, `compare_cv_to_job`, `draft_cover_letter`) in Streamlit
- **Evaluation:** skill-extraction precision/recall on 15 hand-labelled postings

## Architecture

```mermaid
flowchart LR
    A[CV + job postings] --> B[LLM extraction<br/>+ Pydantic]
    B --> C[FAISS + scoring]
    C --> D[Tool-calling agent]
    D --> E[Streamlit chat]
```

## Quick start

```bash
git clone https://github.com/<your-username>/jobfit-agent.git
cd jobfit-agent
cp .env.example .env
docker compose up
```

Open http://localhost:8501

## Evaluation

| Model | Precision | Recall | F1 |
|---|---|---|---|
| qwen3:8b | – | – | – |

## Tech stack

Python · Ollama · Pydantic · FAISS · sentence-transformers · Streamlit · Docker

## Data

Job postings from a public dataset. Sample CVs are fictional.

## License

MIT
