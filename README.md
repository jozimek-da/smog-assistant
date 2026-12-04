# Smog assistant for Kraków and Małopolska

Work in progress. A question-answering assistant for air quality: it answers from public
documents (anti-smog resolutions, air-quality regulations, WHO guidelines) and calls the PM10
forecast from [smog_forecast_projects](https://github.com/jozimek-da/smog_forecast_projects)
as a tool, citing its sources.

> *"Can I go for a run near Krasińskiego tomorrow, and am I allowed to burn wood in my
> fireplace?"* → forecast for the station + the rule from the anti-smog resolution, with
> sources.

## Plan

| Week | Scope | Status |
|---|---|---|
| 1 | Source registry with licences, parsing documents to text with metadata, repo skeleton | in progress |
| 2 | Baseline RAG: structure-aware chunking, multilingual embeddings, pgvector, LLM via LiteLLM | |
| 3 | Evaluation set (~100 questions + unanswerable ones) on HF Hub; recall@k, MRR, faithfulness | |
| 4 | Experiments: embedding models, BM25 vs dense vs hybrid, reranker, chunk size | |
| 5 | Agent with forecast and measurement tools (LangGraph), Langfuse tracing, eval regression in CI | |
| 6 | Demo on Hugging Face Spaces, results and lessons learned | |

## Data and licences

Every document is listed in [`data/sources.yaml`](data/sources.yaml) with its licence. Polish
official acts are not protected by copyright (art. 4 of the Polish copyright act); other
documents are used locally only until their licence allows publishing. Downloaded files in
`data/raw/` are not committed.

## Development

```bash
python -m venv .venv
.venv\Scripts\activate            # Windows; on Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
smog-assistant sources            # what is still to download and check
docker compose up -d db           # Postgres with pgvector
```
