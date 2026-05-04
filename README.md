# FastAPI LangGraph Agent Backend

A production-ready backend for AI agent applications using FastAPI and LangGraph.

## Architecture

```mermaid
graph TB
    Client[Client] -->|HTTP| FastAPI[FastAPI Backend]
    FastAPI -->|State Management| LangGraph[LangGraph Agent]
    FastAPI -->|User Data| PostgreSQL[(PostgreSQL + pgvector)]
    LangGraph -->|Traces| Langfuse[Langfuse]
    LangGraph -->|LLM Calls| OpenAI[OpenAI API]
    FastAPI -->|Metrics| Prometheus[Prometheus]
    Prometheus -->|Dashboards| Grafana[Grafana]
    LangGraph -->|Memory| Mem0[mem0ai]

    style FastAPI fill:#4A90E2,color:#fff
    style LangGraph fill:#7B68EE,color:#fff
    style PostgreSQL fill:#336791,color:#fff
```

### Component Overview

| Component | Purpose |
|-----------|---------|
| FastAPI | Async web framework for REST APIs |
| LangGraph | Stateful AI agent workflow orchestration |
| PostgreSQL + pgvector | Persistent storage with vector search |
| Langfuse | LLM observability and tracing |
| mem0ai | Semantic memory management |
| Prometheus + Grafana | Metrics and monitoring |

## Quick Start

### Prerequisites

- Python 3.13+
- Docker (for database and monitoring)
- [uv](https://github.com/astral-sh/uv) package manager

### Setup

```bash
# Install dependencies
uv sync

# Copy environment file
cp .env.example .env.development

# Edit .env.development with your API keys
# At minimum, set OPENAI_API_KEY and LANGFUSE_* keys
```

### Run with Docker (Full Stack)

```bash
# Start all services (PostgreSQL, Prometheus, Grafana, cAdvisor)
make docker-compose-up ENV=development
```

### Run Locally (Development)

```bash
# Start PostgreSQL only
docker compose --env-file .env.development up -d db

# Start the app with hot-reload
make dev
```

Access:
- **API Docs**: http://localhost:8000/docs
- **Grafana**: http://localhost:3000 (admin/admin)
- **Prometheus**: http://localhost:9090

## Authentication Flow

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Session

    User->>API: POST /auth/login (credentials)
    API-->>User: access_token (user token)
    User->>API: POST /auth/session (Bearer user_token)
    API-->>User: session_id + session token
    User->>API: POST /chatbot/chat (Bearer session_token)
    API-->>User: AI response
```

### Quick Auth Test

```bash
# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=you@example.com&password=your_password"

# Create session (use token from login)
curl -X POST http://localhost:8000/api/v1/auth/session \
  -H "Authorization: Bearer YOUR_USER_TOKEN"

# Chat (use session token)
curl -X POST http://localhost:8000/api/v1/chatbot/chat \
  -H "Authorization: Bearer YOUR_SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'
```

## Database Setup

### Option A: Local PostgreSQL (Docker)

```bash
docker compose --env-file .env.development up -d db
```

### Option B: Supabase (Cloud)

1. Create project at [supabase.com](https://supabase.com)
2. Get connection details from **Settings > Database**
3. Update `.env.development`:

```bash
POSTGRES_HOST=aws-0-us-east-1.pooler.supabase.com
POSTGRES_PORT=6543
POSTGRES_DB=postgres
POSTGRES_USER=postgres.yourproject
POSTGRES_PASSWORD=your_password
```
## Project Structure

```
fastapi-langchain-backend/
├── app/
│   ├── api/v1/           # Route handlers
│   │   ├── auth.py       # Authentication endpoints
│   │   └── chatbot.py    # Chat endpoints
│   ├── core/
│   │   ├── config.py     # Configuration (pydantic-settings)
│   │   ├── logging.py    # Structured logging setup
│   │   ├── langgraph/    # Agent graph and tools
│   │   └── prompts/      # System prompts
│   ├── models/           # SQLModel database models
│   ├── schemas/          # Pydantic request/response schemas
│   ├── services/         # Business logic (LLM, DB)
│   └── main.py           # FastAPI entry point
├── evals/                # Model evaluation framework
├── docker-compose.yml    # Full stack orchestration
├── Makefile              # Development commands
└── pyproject.toml        # Dependencies
```

## Environment Configuration

Three environments supported:

| Environment | Use Case | Features |
|-------------|----------|----------|
| development | Local dev | Debug logging, hot-reload, relaxed rate limits |
| staging | Pre-production | Production-like with test data |
| production | Live | Optimized, strict rate limits, JSON logs |

Each has its own `.env.*` file: `.env.development`, `.env.staging`, `.env.production`

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register user
- `POST /api/v1/auth/login` - Get user token
- `POST /api/v1/auth/session` - Create session (returns session token)
- `POST /api/v1/auth/logout` - Invalidate session

### Chat
- `POST /api/v1/chatbot/chat` - Send message (blocking)
- `POST /api/v1/chatbot/chat/stream` - Send message (streaming)
- `GET /api/v1/chatbot/history` - Get conversation history

### Monitoring
- `GET /health` - Health check
- `GET /metrics` - Prometheus metrics

## Model Evaluation

Run evaluations on LLM outputs using Langfuse traces:

```bash
# Interactive mode
make eval ENV=development

# Quick mode (defaults)
make eval-quick ENV=development
```

Customize metrics in `evals/metrics/prompts/` (markdown files).

## Makefile Commands

```bash
make dev              # Run in development mode
make staging          # Run in staging mode
make prod             # Run in production mode
make docker-build-env ENV=development   # Build Docker image
make docker-run-env ENV=development     # Run in Docker
make eval             # Run model evaluation
make lint             # Run linter (ruff)
make test             # Run tests
```

## Troubleshooting

**Database connection refused**
```bash
docker ps | grep postgres
docker compose up -d db
pg_isready -h localhost -p 5432 -U postgres
```

**Langfuse not showing traces**
- Verify `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY`
- Check `LANGFUSE_HOST` (cloud or self-hosted)
- View app logs for initialization errors


## Detailed Documentation

For comprehensive setup instructions, see:
- [Local Development Guide](docs/local_development_guide.md)

## Resources

- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Langfuse Docs](https://langfuse.com/docs)

## License

See [LICENSE](LICENSE) file.

## Possible Next Steps

- Load testing with locust
- Add better pytests
- Connecting Ollama For development workflow