# 🔬 AI Research Scientist

<div align="center">

![License](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Next.js](https://img.shields.io/badge/Next.js%2014-black?style=for-the-badge&logo=next.js&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL%2016-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector%20DB-DC2626?style=for-the-badge)
![Redis](https://img.shields.io/badge/Redis%207-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Python](https://img.shields.io/badge/Python%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript%205-3178C6?style=for-the-badge&logo=typescript&logoColor=white)

**An autonomous, production-grade AI research assistant designed to assist scientists and engineers in discovering literature, extracting evidence, detecting research gaps, formulating hypotheses, designing experiments, and synthesizing citation-grounded research reports.**

[Quick Start](#-quick-start) • [Architecture](#-system-architecture) • [Features](#-key-features) • [Tech Stack](#-tech-stack) • [API Documentation](#-api-endpoints) • [License](#-license)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Core Principles](#-core-principles)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Quick Start with Docker](#-quick-start-with-docker)
- [Local Standalone Setup](#-local-standalone-setup-without-docker)
- [Configuration & API Keys](#-configuration--api-keys)
- [API Reference](#-api-endpoints)
- [Research Workflow](#-end-to-end-research-workflow)
- [RAG & Evaluation Framework](#-rag--evaluation-framework)
- [Development & Testing](#-development--testing)
- [Roadmap](#-development-roadmap)
- [License](#-license)

---

## 🌟 Overview

**AI Research Scientist** is not a generic PDF chat interface. It is an end-to-end autonomous research orchestrator that integrates **hybrid information retrieval (Dense + Sparse/BM25)**, **cross-encoder reranking**, **multi-agent reasoning**, and **rigorous evidence citation tracing** into a seamless research workspace.

When given a complex scientific challenge such as:
> *"How can de novo peptide sequencing be optimized for real-time inference on edge mass spectrometers?"*

The system executes a structured 12-stage research pipeline to deliver actionable, verifiable scientific insights.

---

## 🎯 Core Principles

| Principle | Implementation |
| :--- | :--- |
| **Evidence > Speculation** | Every factual statement is anchored directly to retrieved paper passages. |
| **Citation Traceability** | Citations link to specific chunk IDs, sections, page numbers, and original URLs. |
| **Explicit Uncertainty** | Clearly reports *"Insufficient evidence found"* instead of hallucinating answers. |
| **Hypothesis Separation** | AI-generated hypotheses are explicitly tagged and distinguished from verified facts. |
| **Reproducibility** | Experiment designs are emitted in machine-readable JSON/YAML configs with metric baselines. |

---

## ✨ Key Features

- 🔍 **Multi-Source Literature Ingestion**: Ingests papers from arXiv, Semantic Scholar, PubMed, PDF uploads, and research notes.
- ⚡ **Hybrid RAG Pipeline**: High-speed dense vector search (BGE-base / Qdrant) combined with BM25 keyword matching and cross-encoder reranking (`ms-marco-MiniLM-L-6-v2`).
- 🔬 **Structured Paper Decomposition**: Automatically extracts problem definitions, methodologies, datasets, models, metrics, results, and stated limitations.
- 💡 **Research Gap Detection**: Compares methodologies and benchmarks across multiple papers to identify contradictory findings, unattempted combinations, and under-explored domains.
- 🧪 **Evidence-Grounded Hypothesis Generation**: Formulates scientific hypotheses complete with rationale, expected outcomes, suggested metrics, and risk assessments.
- 🤖 **ML Architecture Recommendation Engine**: Context-aware recommendation of neural architectures, loss functions, optimizers, and compute requirements.
- 📊 **Reproducible Experiment Planner**: Generates ablation studies, train/val/test splits, statistical significance criteria, and failure thresholds.
- 📝 **Citation-Aware Report Synthesizer**: Produces publication-grade research reports with verified inline citations.
- 🎨 **Modern 3-Panel Workspace**: Next.js 14 App Router UI with collapsible navigation, center research canvas, evidence inspection drawer, and dark mode.

---

## 🏗️ System Architecture

```mermaid
graph TB
    subgraph "Frontend Layer (Next.js 14 + Tailwind + shadcn/ui)"
        UI["Web Dashboard & 3-Panel Research Workspace<br/>(Port 3000)"]
    end

    subgraph "API & Orchestration Layer (FastAPI)"
        GW["API Gateway & Middleware<br/>(Rate Limiter, Auth, Logging, Structlog)"]
        RO["Research Orchestrator"]
        
        subgraph "Autonomous Research Agents"
            RPA["Research Planning Agent"]
            RA["Retrieval Agent"]
            PAA["Paper Analysis Agent"]
            KSA["Knowledge Synthesis Agent"]
            HGA["Hypothesis Generation Agent"]
            EDA["Experiment Design Agent"]
            MRA["ML Recommendation Agent"]
            CEA["Citation & Evidence Agent"]
        end
    end

    subgraph "Hybrid RAG Pipeline"
        ING["Document Ingestion & Semantic Chunking"]
        EMB["BGE-base Dense Embeddings"]
        SPARSE["BM25 Keyword Indexing"]
        HYB["Hybrid Fusion (RRF / Weighted Score)"]
        RERANK["Cross-Encoder Reranker<br/>(ms-marco-MiniLM)"]
    end

    subgraph "Storage & Infrastructure"
        PG[("PostgreSQL 16<br/>Relational Metadata")]
        QD[("Qdrant Vector DB<br/>Dense Embeddings")]
        RD[("Redis 7<br/>Cache & Task Queue")]
    end

    subgraph "External Academic Sources"
        ARXIV["arXiv API"]
        SS["Semantic Scholar API"]
        PUBMED["NCBI / PubMed API"]
    end

    UI -->|REST / Streaming| GW
    GW --> RO
    RO --> RPA & RA & PAA & KSA & HGA & EDA & MRA & CEA
    RA --> ING
    ING --> EMB & SPARSE
    EMB --> QD
    SPARSE & EMB --> HYB
    HYB --> RERANK
    RERANK --> RO
    GW --> PG
    GW --> RD
    RA --> ARXIV & SS & PUBMED
```

---

## 💻 Tech Stack

### Frontend
- **Framework**: [Next.js 14](https://nextjs.org/) (App Router, Server Components)
- **Language**: TypeScript 5
- **Styling**: [Tailwind CSS](https://tailwindcss.com/)
- **UI Primitives**: [Radix UI](https://www.radix-ui.com/) & [shadcn/ui](https://ui.shadcn.com/)
- **State Management**: [Zustand](https://github.com/pmndrs/zustand)
- **Theming**: `next-themes` (Dark / Light mode)
- **Icons**: Lucide React

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python 3.12)
- **ORM & DB Access**: [SQLAlchemy 2.0](https://www.sqlalchemy.org/) (AsyncIO) + [asyncpg](https://github.com/MagicStack/asyncpg) / [aiosqlite](https://github.com/omnilib/aiosqlite)
- **Validation**: [Pydantic v2](https://docs.pydantic.dev/latest/) & Pydantic Settings
- **Logging**: [Structlog](https://www.structlog.org/) (Structured JSON logging with request tracing)
- **Database Migrations**: [Alembic](https://alembic.sqlalchemy.org/)

### Machine Learning & RAG
- **Vector Database**: [Qdrant](https://qdrant.tech/)
- **Embeddings**: `BAAI/bge-base-en-v1.5`
- **Reranker**: `cross-encoder/ms-marco-MiniLM-L-6-v2`
- **LLM Reasoning**: OpenAI GPT-4o / Claude 3.5 / Gemini (configurable)
- **Retrieval**: Dense + Sparse BM25 Reciprocal Rank Fusion

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Database**: PostgreSQL 16 (Alpine)
- **Cache**: Redis 7 (Alpine)

---

## 📁 Project Structure

```
ai-research-scientist/
├── apps/
│   └── web/                          # Next.js 14 frontend application
│       ├── src/
│       │   ├── app/                  # App router (Dashboard, Projects, Workspace)
│       │   ├── components/
│       │   │   ├── ui/               # 17+ shadcn/ui components (Button, Dialog, etc.)
│       │   │   ├── layout/           # AppShell, Sidebar, Header, ThreePanel
│       │   │   ├── projects/         # ProjectCard, CreateProjectDialog, ProjectNav
│       │   │   └── research/         # ProjectOverview, EvidencePanel
│       │   ├── lib/                  # Typed API Client, TypeScript Interfaces, Utils
│       │   └── stores/               # Zustand state stores (project-store, ui-store)
│       ├── package.json
│       ├── tailwind.config.ts
│       └── Dockerfile
│
├── services/
│   ├── api/                          # FastAPI REST API & Gateway
│   │   ├── app/
│   │   │   ├── main.py               # Application factory & lifespan manager
│   │   │   ├── config.py             # Pydantic settings & environment loader
│   │   │   ├── database.py           # Async SQLAlchemy engine & session factory
│   │   │   ├── dependencies.py       # FastAPI dependency injection
│   │   │   ├── models/               # 15 SQLAlchemy 2.0 ORM models
│   │   │   ├── schemas/              # Pydantic v2 request/response schemas
│   │   │   ├── routers/              # REST routes (projects, health, research, papers, etc.)
│   │   │   ├── services/             # Business logic layer (project_service)
│   │   │   └── middleware/           # Structlog logging, error handlers, rate limiter, auth
│   │   ├── tests/                    # Async pytest suite
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── research-agent/               # Agent orchestration & prompt workflows (Phase 5+)
│   ├── ingestion/                    # PDF parsing & academic API connectors (Phase 2)
│   ├── retrieval/                    # Hybrid retrieval & cross-encoder reranking (Phase 3-4)
│   └── evaluation/                   # RAG evaluation benchmark framework (Phase 12)
│
├── packages/
│   ├── schemas/                      # Shared Pydantic data models & enums
│   └── config/                       # Common settings & configurations
│
├── infrastructure/
│   ├── docker-compose.yml            # Production 5-container Docker stack
│   └── scripts/
│       └── init-db.sql               # PostgreSQL extensions (UUID, trigram, unaccent)
│
├── docs/                             # Architecture, API & Evaluation documentation
│   ├── architecture.md
│   ├── api.md
│   └── evaluation.md
│
├── .env.example                      # Master configuration template
├── Makefile                          # Convenient developer shortcuts
├── README.md
└── LICENSE                           # MIT License
```

---

## 🚀 Quick Start with Docker

The fastest way to launch the complete platform (Web UI + API + PostgreSQL + Redis + Qdrant) is with Docker Compose:

### 1. Clone the repository
```bash
git clone https://github.com/Alwaysgaurav1/ai-research-scientist.git
cd ai-research-scientist
```

### 2. Configure Environment
```bash
cp .env.example .env
```
*(Open `.env` and configure your `OPENAI_API_KEY` or academic search keys if desired).*

### 3. Launch with Docker Compose
```bash
docker compose -f infrastructure/docker-compose.yml --env-file .env -p ai-research up -d --build
```
*Or using the Makefile shortcut:*
```bash
make up-build
```

### 4. Access Live Services
- 🖥️ **Web Dashboard**: [http://localhost:3000](http://localhost:3000)
- 📑 **Projects Workspace**: [http://localhost:3000/projects](http://localhost:3000/projects)
- ⚡ **Interactive Swagger API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
- 📖 **ReDoc API Documentation**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- 🩺 **Health Endpoint**: [http://localhost:8000/api/v1/health](http://localhost:8000/api/v1/health)
- 🔍 **Qdrant Vector Dashboard**: [http://localhost:6333/dashboard](http://localhost:6333/dashboard)

---

## 💻 Local Standalone Setup (Without Docker)

You can run the backend with zero external dependencies using local SQLite:

### 1. Setup Python Environment
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r services/api/requirements.txt
```

### 2. Run API Server
```bash
cd services/api
DATABASE_URL="sqlite+aiosqlite:///./ai_research.db" uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

---

## ⚙️ Configuration & API Keys

All configuration is centralized in [`.env`](.env). Below is the reference:

```ini
# =============================================================================
# 1. LLM & AI PROVIDER CONFIGURATION
# =============================================================================
LLM_PROVIDER=openai
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Optional Providers
ANTHROPIC_API_KEY=
GEMINI_API_KEY=
HF_TOKEN=

# =============================================================================
# 2. ACADEMIC SEARCH APIS (Optional for higher rate limits)
# =============================================================================
SEMANTIC_SCHOLAR_API_KEY=
NCBI_API_KEY=
CROSSREF_MAILTO=researcher@example.com

# =============================================================================
# 3. MODELS & DATABASE
# =============================================================================
EMBEDDING_MODEL=BAAI/bge-base-en-v1.5
RERANKER_MODEL=cross-encoder/ms-marco-MiniLM-L-6-v2
DATABASE_URL=postgresql+asyncpg://researcher:changeme_postgres_password@postgres:5432/ai_research
REDIS_URL=redis://redis:6379/0
QDRANT_URL=http://qdrant:6333
```

---

## 📡 API Endpoints

| Method | Route | Description | Status |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/health` | Comprehensive system health & dependency status | ✅ Active |
| `POST` | `/api/v1/projects` | Create a new research project | ✅ Active |
| `GET` | `/api/v1/projects` | List research projects (paginated) | ✅ Active |
| `GET` | `/api/v1/projects/{id}` | Retrieve specific project details | ✅ Active |
| `PATCH`| `/api/v1/projects/{id}` | Update research project metadata | ✅ Active |
| `DELETE`| `/api/v1/projects/{id}`| Delete research project (204) | ✅ Active |
| `POST` | `/api/v1/research/analyze` | Execute 12-stage research decomposition | 🔄 Phase 5 |
| `POST` | `/api/v1/research/search` | Multi-source academic literature search | 🔄 Phase 5 |
| `POST` | `/api/v1/research/gaps` | Cross-paper research gap detection | 🔄 Phase 7 |
| `POST` | `/api/v1/research/hypotheses`| Evidence-based hypothesis formulation | 🔄 Phase 8 |
| `POST` | `/api/v1/research/experiments`| Machine-readable experiment planning | 🔄 Phase 10 |
| `POST` | `/api/v1/research/report` | Citation-grounded research report synthesis | 🔄 Phase 11 |

---

## 🔄 End-to-End Research Workflow

```
1. Research Question Input
   └─> 2. Problem Decomposition
        └─> 3. Search Planning
             └─> 4. Multi-Source Retrieval (arXiv, Semantic Scholar, PubMed)
                  └─> 5. Hybrid Fusion & Cross-Encoder Reranking
                       └─> 6. Deep Paper Analysis & Extraction
                            └─> 7. Cross-Paper Knowledge Synthesis
                                 └─> 8. Gap Detection (Contradictions, Unexplored Spaces)
                                      └─> 9. Hypothesis Generation (AI-labeled)
                                           └─> 10. ML Model & Architecture Recommendation
                                                └─> 11. Experiment Design (JSON/YAML)
                                                     └─> 12. Final Citation-Backed Report
```

---

## 📊 RAG & Evaluation Framework

The platform includes a dedicated evaluation harness tracking:
- **Retrieval Performance**: Recall@K, Precision@K, MRR (Mean Reciprocal Rank), NDCG.
- **Generation Quality**: Faithfulness, Answer Relevance, Context Utilization.
- **Citation Integrity**: Citation Correctness (pointing to accurate source text) and Citation Completeness (all claims backed).
- **Research Quality**: Grounding score, gap validity, and experimental reproducibility.

---

## 🧪 Development & Testing

Run unit and integration tests using pytest:

```bash
# Run backend test suite (8 tests)
source .venv/bin/activate
cd services/api
python -m pytest tests/ -v
```

*Using Makefile:*
```bash
make test-api   # Run backend tests
make test-web   # Run frontend tests
make lint       # Run ruff and next linter
make logs       # Follow docker container logs
```

---

## 🗺️ Development Roadmap

- [x] **Phase 1: Foundation**: Monorepo architecture, FastAPI backend, 15 ORM models, Next.js 14 3-panel UI, Docker Compose stack.
- [ ] **Phase 2: Ingestion**: PDF parsing, semantic chunking, arXiv / Semantic Scholar / PubMed API clients.
- [ ] **Phase 3: Embedding**: BGE-base dense vector indexing in Qdrant with batching.
- [ ] **Phase 4: Hybrid Retrieval**: Dense + Sparse BM25 fusion with cross-encoder reranking.
- [ ] **Phase 5: Orchestration**: Multi-agent research coordination with token streaming.
- [ ] **Phase 6: Paper Analysis**: Structured extraction of methodologies, datasets, and benchmarks.
- [ ] **Phase 7: Gap Detection**: Cross-paper contradiction analysis and unexplored combinations.
- [ ] **Phase 8: Hypotheses**: Grounded hypothesis formulation with risk profiles.
- [ ] **Phase 9: ML Recommendation**: Architecture ranking, loss function and optimizer suggestion.
- [ ] **Phase 10: Experiment Planner**: Reproducible experiment configuration generator.
- [ ] **Phase 11: Reports**: Citation-anchored research report synthesizer.
- [ ] **Phase 12: Evaluation**: RAG benchmark suite and experiment tracking.
- [ ] **Phase 13: Knowledge Graph**: Interactive citation and concept network visualization.
- [ ] **Phase 14: Hardening**: Security audit, SSRF protection, prompt guardrails, and production tuning.

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for more details.

---

<div align="center">
Built with ❤️ for the open-source scientific and machine learning research community.
</div>
