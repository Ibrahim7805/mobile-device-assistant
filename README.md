
# Mobile Device Assistant API

A modular FastAPI application that provides:

- Structured mobile device specification extraction using an LLM.
- Pydantic validation and retry handling.
- Prompt injection defense.
- Hybrid search using BM25 and Dense Retrieval.
- Reciprocal Rank Fusion (RRF).

## Tech Stack

- Python
- FastAPI
- Pydantic
- OpenAI-compatible API (Inception Labs / Mercury 3)
- Sentence Transformers
- BM25
- NumPy

## Setup

1. Clone the repository.
2. Create and activate your Python environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file based on `.env.example`.
5. Add your API credentials and model configuration.

## Run

```bash
uvicorn app.main:app --reload
```

## API Documentation

After running the application, visit:

http://127.0.0.1:8000/docs
