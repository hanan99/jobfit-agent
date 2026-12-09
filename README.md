# JobFit Agent

> An AI career assistant that reads your CV and job postings, scores how well they match, explains which skills you are missing, and drafts a tailored cover letter using only facts from your CV.

🚧 **Status: work in progress** (2-week MVP, started December 2026)

<!-- TODO (Day 13): replace with docs/demo.gif -->
<!-- ![Demo](docs/demo.gif) -->

## The problem

Job seekers read dozens of postings and guess which ones fit. Keyword filters miss synonyms ("PyTorch" vs "deep learning frameworks"), and generic LLM chats invent experience you don't have when they write cover letters.

JobFit Agent does three things:

1. **Extracts** structured data (skills, years of experience, education, languages, seniority) from a CV (PDF) and job postings, validated with Pydantic.
2. **Matches** your CV to postings with embeddings plus simple rules, and explains the result: *"matches 7/10 required skills; missing: Docker, Kubernetes"*.
3. **Chats** with you through a small tool-calling agent that can search jobs, compare your CV to a job and draft a cover letter **grounded only in your CV**.

It runs fully locally with [Ollama](https://ollama.com), with an optional switch to a cloud LLM API.

## Architecture

```mermaid
flowchart LR
    CV[CV PDF] --> EX[Extractor<br/>LLM + Pydantic<br/>validate & retry]
    JP[Job postings<br/>public dataset] --> EX
    EX --> JSON[(Structured JSON)]
    JSON --> EMB[Embeddings<br/>MiniLM + FAISS]
    JSON --> SC[Scorer<br/>similarity + skill rules]
    EMB --> SC
    UI[Streamlit chat] <--> AG[Agent loop<br/>hand-written tool calling]
    AG --> T1[search_jobs]
    AG --> T2[compare_cv_to_job]
    AG --> T3[draft_cover_letter]
    T1 --> EMB
    T2 --> SC
    T3 --> JSON
    AG <--> LLM[Ollama local<br/>or cloud API]
```

**Design choices**

- **Hand-written tool-calling loop**, no agent framework, so every step is visible and easy to debug.
- **Validate-and-retry:** if the model returns invalid JSON, the Pydantic error is sent back to the model (max 2 retries).
- **Hybrid score:** semantic similarity catches related wording; required-skill coverage keeps the score explainable.
- **Grounded cover letters:** the letter is built from the extracted CV JSON only, and every skill it claims is checked against the CV.

## Tech stack

Python · Pydantic · Ollama (Qwen3) · sentence-transformers · FAISS · Streamlit · pypdf · pytest · Docker

## Quick start

> TODO (Day 12): one-command run with Docker Compose.

```bash
git clone https://github.com/<your-username>/jobfit-agent.git
cd jobfit-agent
cp .env.example .env        # choose LLM_PROVIDER=ollama or a cloud provider
docker compose up
```

Then open http://localhost:8501.

### Run without Docker

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3:8b
streamlit run src/jobfit/app.py
```

## Configuration

All settings live in `.env` (gitignored). See `.env.example`.

| Variable | Example | Meaning |
|---|---|---|
| `LLM_PROVIDER` | `ollama` | `ollama` or a cloud provider |
| `OLLAMA_MODEL` | `qwen3:8b` | Local model name |
| `OLLAMA_HOST` | `http://localhost:11434` | Ollama server URL |
| `CLOUD_API_KEY` | — | Only needed for the cloud provider |

## Evaluation

> TODO (Day 11): results from `eval/evaluate.py`.

Skill extraction measured on **15 hand-labelled job postings** (gold skills written from the raw posting text before looking at model output).

| Model | Precision | Recall | F1 (micro) | F1 (macro) |
|---|---|---|---|---|
| qwen3:8b (local) | – | – | – | – |
| cloud model (optional) | – | – | – | – |

Typical errors: _to be filled in after error analysis._

## Project structure

```
jobfit-agent/
├── data/
│   ├── samples/      # job postings sample (public dataset), made-up CVs
│   ├── processed/    # extracted JSON, FAISS index (generated, gitignored)
│   └── labels/       # gold.json (15 hand-labelled postings)
├── src/jobfit/
│   ├── config.py     # settings from .env
│   ├── llm.py        # chat() for Ollama / cloud
│   ├── schemas.py    # Pydantic models
│   ├── extract.py    # PDF text, extraction, validate & retry
│   ├── normalize.py  # skill aliases
│   ├── match.py      # embeddings, FAISS, scoring
│   ├── tools.py      # agent tools + JSON schemas
│   ├── agent.py      # tool-calling loop
│   └── app.py        # Streamlit UI
├── eval/             # evaluate.py, results.md
├── tests/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Data and privacy

- Job postings come from a **public dataset** (<!-- TODO: name + link + license -->). No job sites are scraped.
- Sample CVs are **made up**. No real people's data is included in this repository.
- API keys are read from a local `.env` file that is never committed.

## Limitations

- Small local models sometimes miss skills or produce malformed tool calls. The retry step helps but does not remove this.
- The skill alias map is hand-written and covers common tech skills only.
- The evaluation set is small (15 postings), so the numbers show trends, not precise performance.
- English postings and CVs only.

## Next steps

- Larger evaluation set and LLM-as-judge for cover-letter quality
- Swap FAISS for Qdrant and expose the pipeline through a FastAPI service
- CI with tests on every push

## License

MIT
