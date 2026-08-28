# Architecture Documentation

## System Architecture

The AI Research Scientist platform follows a modular, service-oriented architecture designed for scalability, maintainability, and clear separation of concerns.

## High-Level Components

### 1. Frontend (Next.js)

The frontend is a Next.js 14 application using the App Router, TypeScript, Tailwind CSS, and shadcn/ui components. It provides:

- **Dashboard** — Overview of research projects and quick actions
- **Project Workspace** — 3-panel layout with navigation, main content, and evidence panel
- **Paper Explorer** — Search, view, and compare research papers
- **Research Gap Map** — Visualize identified gaps in existing literature
- **Hypothesis Board** — View and manage AI-generated hypotheses
- **Experiment Planner** — Configure and track experiments
- **Research Report** — View and export generated reports
- **Citation Explorer** — Inspect sources and evidence

State management uses Zustand. API communication uses a typed fetch client.

### 2. API Gateway (FastAPI)

The API layer is a FastAPI application providing:

- RESTful endpoints for all platform operations
- OpenAPI/Swagger documentation
- Request validation via Pydantic v2
- Structured logging with request tracing
- Rate limiting and authentication-ready middleware
- Async database operations via SQLAlchemy 2.0

### 3. Research Orchestrator

The orchestrator manages the multi-step research workflow:

```
Research Question
    → Problem Decomposition
    → Search Planning
    → Multi-source Retrieval
    → Reranking
    → Paper Analysis
    → Evidence Extraction
    → Cross-paper Synthesis
    → Gap Detection
    → Hypothesis Generation
    → ML Recommendation
    → Experiment Design
    → Research Report
```

Each stage is handled by a dedicated agent that produces structured output.

### 4. Research Agents

Specialized agents handle distinct research tasks:

| Agent | Responsibility |
|-------|---------------|
| Research Planning | Decompose research question, plan search strategy |
| Retrieval | Multi-source literature search and retrieval |
| Paper Analysis | Extract structured information from papers |
| Knowledge Synthesis | Cross-paper analysis and evidence aggregation |
| Hypothesis Generation | Generate evidence-based research hypotheses |
| Experiment Design | Create reproducible experiment plans |
| ML Recommendation | Recommend models, architectures, metrics |
| Citation/Evidence | Manage citations and evidence provenance |

### 5. RAG Pipeline

The RAG pipeline implements high-quality retrieval-augmented generation:

```
Document Ingestion → Parsing → Cleaning → Metadata Extraction
    → Semantic Chunking → Embedding (BGE-base)
    → Vector Indexing (Qdrant) + Keyword Indexing (BM25)
    → Hybrid Retrieval (Dense + Sparse Fusion)
    → Cross-Encoder Reranking
    → Context Construction → LLM Generation
```

### 6. Storage Layer

- **PostgreSQL 16** — Relational data (projects, papers, users, experiments)
- **Qdrant** — Vector embeddings for semantic search
- **Redis 7** — Caching, rate limiting, task queue

## Data Flow

### Research Workflow

1. User creates a project and enters a research question
2. Research Orchestrator decomposes the question into sub-queries
3. Retrieval Agent searches arXiv, Semantic Scholar, PubMed, and local documents
4. Retrieved documents are chunked, embedded, and stored
5. Hybrid retrieval combines dense and sparse search results
6. Cross-encoder reranks results for relevance
7. Paper Analysis Agent extracts structured information
8. Knowledge Synthesis Agent identifies patterns and contradictions
9. Gap Detection Agent finds unexplored research areas
10. Hypothesis Generation Agent formulates evidence-based hypotheses
11. ML Recommendation Agent suggests suitable approaches
12. Experiment Design Agent creates reproducible experiment plans
13. Citation Agent ensures all claims are properly cited
14. Research Report is generated with full citations

### Citation Flow

Every piece of generated text that references external evidence carries:

- `source_id` — unique identifier of the source document
- `document_id` — database ID of the paper/document
- `chunk_id` — specific chunk within the document
- `page` / `section` — location within the source
- `URL` — link to the original source

This enables click-through citation inspection in the UI.

## Security Model

- External documents are treated as **untrusted data**
- Input validation on all user inputs
- File type validation for uploads
- SSRF protection on URL fetching
- Prompt injection protection in LLM calls
- Document-level trust boundaries
- API rate limiting

## Observability

Every request is traced through:

```
Request → Retrieval → Reranking → Context Construction → LLM → Response
```

Each step logs:
- Latency
- Token usage
- Input/output sizes
- Error details
- Retrieval scores
