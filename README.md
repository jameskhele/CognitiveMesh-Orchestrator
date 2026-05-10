# ⚛️ CognitiveMesh-Orchestrator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=flat&logo=fastapi)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![RAG](https://img.shields.io/badge/GenAI-RAG%20Orchestrator-FF6F00)](https://langchain.com)

**CognitiveMesh-Orchestrator** is an enterprise-grade backend platform engineered for managing distributed multi-agent intelligence, high-throughput vector ingestion, and asynchronous task propagation. Designed for high-load production environments, it leverages scalable design patterns including the Command Query Responsibility Segregation (CQRS) inspired models, centralized cache locking, and transactional retrieval logic.

---

## 🏛️ High-Level Architecture

The system utilizes a hub-and-spoke dispatch pattern where the `Core Engine` manages the state of memory retrieval while worker nodes asynchronously execute dynamic prompt-chaining and tool interactions.

```mermaid
graph TD
    subgraph "Client Space"
        UI[Admin Dashboard] --> API[FastAPI Gateway]
    end
    
    subgraph "Application Core"
        API --> |Rate Limited Request| Auth[JWT Auth Context]
        Auth --> Controller[Agent Orchestrator]
        Controller --> |Lock State| Redis[(Redis Cache)]
    end
    
    subgraph "Processing Grid"
        Controller --> |Submit Job| Celery{{Celery Worker Pool}}
        Celery --> RAG[Retriever Module]
        Celery --> LLM[Inference Bridge]
        RAG --> |Query Embeddings| Chroma[(Vector DB)]
    end
    
    subgraph "Persistence"
        Celery --> |Write Ops| PSQL[(PostgreSQL Log)]
    end
```

## 🔑 Key Enterprise Features

*   **⚡ Async Vector Pipeline:** Decoupled ingestion workers utilizing standard producer-consumer logic for high volume PDF/Doc text chunking and embedding.
*   **🔒 Fault-Tolerant Orchestration:** Graceful recovery mechanisms for handling transient LLM API rate limits (429s) via exponential backoff.
*   **🏗️ Abstract Integration Layers:** Clean architecture implementations utilizing Abstract Base Classes (`ABCs`) allows swapping between OpenAI, Anthropic, or Local Llama providers seamlessly.
*   **🐳 Container-First Deployment:** Pre-configured production-grade multi-container topology orchestration orchestration via Docker Compose.
*   **📈 Observability-Ready:** Pre-wired with Prometheus middleware for monitoring core system telemetry and response latency metrics.

## 📂 Domain Hierarchy

```text
├── .github/workflows        # CI/CD CI Pipelines
├── docker/                  # Multi-stage Dockerfiles for optimized layers
├── src/
│   ├── api/                 # FastAPI routers, middleware, and DTO definitions
│   ├── core/                # Core config, database connection pooling, logging
│   ├── agents/              # RAG strategies, tool definitions, LLM abstraction
│   └── workers/             # Async Celery task handlers
├── tests/                   # Unit & Integration (PyTest) test suites
└── docker-compose.yml       # Full stack definition (API, Redis, VectorDB)
```

## 🚀 Rapid Deployment

### Using Docker Compose (Recommended)

Spin up the entire ecosystem including Redis, the API, and PostgreSQL instantly:

```bash
docker-compose up --build -d
```

The dynamic API documentation will automatically deploy and populate at `http://localhost:8000/docs`.

### Standard Installation

1. **Clone and Configure Environment:**
   ```bash
   git clone https://github.com/jameskhele/CognitiveMesh-Orchestrator.git
   cd CognitiveMesh-Orchestrator
   cp .env.example .env
   ```

2. **Initialize Dependency Matrix:**
   ```bash
   poetry install
   # OR
   pip install -r requirements.txt
   ```

3. **Execute Local Server Matrix:**
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

## 🛠️ Tech Stack

*   **Runtime Platform:** Python 3.11+ (Type annotated strictly)
*   **Web Infrastructure:** FastAPI + Pydantic v2
*   **Caching / Message Broker:** Redis 7.0
*   **AI Framework:** LangGraph, ChromaDB for vector search
*   **Telemetry:** Prometheus, Structured logging (JSON format)
*   **Testing Strategy:** Pytest with dependency inversion overrides

---
*Developed focusing on extensibility, performance guarantees, and resilience.*
