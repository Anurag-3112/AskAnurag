# AskAnurag

RAG-powered personal AI portfolio assistant representing **Anurag Kumar**, built with FastAPI, FastEmbed, Qdrant, Google Gemini, and React.

## Architecture

- **`client/`**: React 19 + Vite frontend with chat UI, suggested prompts, source citations, and Developer Mode telemetry.
- **`ai-service/`**: FastAPI service running semantic retrieval (`BAAI/bge-small-en-v1.5` + Qdrant) and grounded answer generation (`google-genai`).
- **`knowledge/`**: Markdown documentation and PDF resume indexed into Qdrant.
- **`docker-compose.yml`**: Local Qdrant vector database service.

## Quick Start

### 1. Start Qdrant

```bash
docker compose up -d
```

### 2. Configure & Run `ai-service`

Copy `.env.example` values into `ai-service/.env` and `client/.env`, then:

```bash
cd ai-service
../venv/bin/pip install -r requirements.txt
../venv/bin/python -m app.ingestion.index_knowledge
../venv/bin/uvicorn app.main:app --reload --port 8000
```

### 3. Run Frontend

```bash
cd client
npm install
npm run dev
```

## Testing & Evaluation

```bash
# Backend unit tests
cd ai-service && ../venv/bin/python -m unittest discover -s tests -v

# Knowledge indexing dry-run
cd ai-service && ../venv/bin/python -m app.ingestion.index_knowledge --dry-run

# Retrieval evaluation (requires running Qdrant with indexed data)
cd ai-service && ../venv/bin/python -m evaluation.evaluate_retrieval

# Frontend lint & build
cd client && npm run lint && npm run build
```

GenAI: RAG architecture and Gemini integration.



Backend: Python, FastAPI and API design.



Vector databases: Qdrant and semantic retrieval.



Embeddings: FastEmbed and BGE.



Engineering: Document ingestion, chunking, metadata and evaluation.



Frontend: React and Vite.



Deployment: Docker and cloud infrastructure, if included.