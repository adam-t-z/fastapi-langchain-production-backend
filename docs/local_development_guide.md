# Local Development Setup Guide

Welcome to the FastAPI LangGraph Backend! This guide will walk you through setting up a complete local development environment with all the services, integrations, and tools you need to build, test, and run AI agent applications.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Prerequisites](#prerequisites)
3. [Environment Setup](#environment-setup)
4. [Database Configuration](#database-configuration)
5. [Running the Application](#running-the-application)
6. [Observability Stack](#observability-stack)
7. [API Authentication](#api-authentication)
8. [Testing the Setup](#testing-the-setup)
9. [Common Issues & Troubleshooting](#common-issues--troubleshooting)
10. [Next Steps](#next-steps)

---

## Architecture Overview

Before diving into the setup, let's understand the architecture:

```
┌─────────────────────────────────────────────────────────────────┐
│                        Your Machine                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────────┐  │
│  │   FastAPI    │───▶│   LangGraph  │───▶│  OpenAI API      │  │
│  │   Backend    │    │   Agent      │    │  (LLM Provider)  │  │
│  └──────────────┘    └──────────────┘    └──────────────────┘  │
│         │                   │                                     │
│         ▼                   ▼                                     │
│  ┌──────────────┐    ┌──────────────┐                          │
│  │  PostgreSQL  │    │  Langfuse    │                          │
│  │  (pgvector)  │    │  (Tracing)   │                          │
│  └──────────────┘    └──────────────┘                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Component Purposes

| Component | Purpose |
|-----------|---------|
| **FastAPI** | High-performance async web framework for REST APIs |
| **LangGraph** | Stateful AI agent workflow orchestration with checkpointing |
| **PostgreSQL + pgvector** | Persistent storage with vector search for long-term memory |
| **Langfuse** | LLM observability - traces, metrics, and debugging |
| **OpenAI** | LLM provider for text generation (GPT-4o, GPT-5, etc.) |
| **Prometheus** | Metrics collection for monitoring |
| **Grafana** | Visualization dashboards for metrics |
| **mem0ai** | Semantic memory management layer on top of pgvector |

---

## Prerequisites

Ensure you have the following installed on your machine:

### Required Software

| Software | Version | Purpose |
|----------|---------|---------|
| **Python** | 3.13+ | Runtime for the application |
| **Docker** | Latest | Container runtime for database & monitoring |
| **Docker Compose** | Latest | Orchestrating multi-container setups |
| **Make** | Any | Running convenience commands |

### Checking Your Setup

```bash
python --version        # Should show 3.13+
docker --version        # Should show Docker version
docker compose version  # Should show Docker Compose version
make --version          # Should show Make version
```

> **Note for macOS/Windows**: Ensure Docker Desktop is running before executing any Docker commands. Look for the Docker icon in your menu bar - it should show "Docker is running".

---

## Environment Setup

### Step 1: Clone and Navigate

```bash
git clone <your-repo-url>
cd fastapi-langchain-backend
```

### Step 2: Install uv (Fast Python Package Manager)

This project uses `uv` for dependency management - it's significantly faster than pip:

```bash
pip install uv
```

### Step 3: Install Dependencies

```bash
uv sync
```

This will create a virtual environment (`.venv/`) and install all dependencies from `pyproject.toml`.

### Step 4: Create Environment File

Copy the example environment file:

```bash
cp .env.example .env.development
```

### Step 5: Configure Environment Variables

Open `.env.development` and fill in the required values:

```bash
# ===========================================
# APPLICATION SETTINGS
# ===========================================
APP_ENV=development
PROJECT_NAME="My AI Agent"
DEBUG=true

# ===========================================
# DATABASE (PostgreSQL + pgvector)
# ===========================================
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=myapp_dev
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_POOL_SIZE=5
POSTGRES_MAX_OVERFLOW=10

# ===========================================
# LLM CONFIGURATION (OpenAI)
# ===========================================
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
OPENAI_BASE_URL=https://api.openai.com/v1  # For OpenAI-compatible APIs (Ollama, LM Studio, etc.)
DEFAULT_LLM_MODEL=gpt-4o-mini
DEFAULT_LLM_TEMPERATURE=0.2
MAX_TOKENS=4096

# ===========================================
# LANGFUSE (LLM Observability)
# ===========================================
# Get these from https://langfuse.com
LANGFUSE_PUBLIC_KEY=pk-xxxxxxxxxxxxxxxx
LANGFUSE_SECRET_KEY=sk-xxxxxxxxxxxxxxxx
LANGFUSE_HOST=https://cloud.langfuse.com

# ===========================================
# JWT SECURITY
# ===========================================
JWT_SECRET_KEY=dev-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_DAYS=30

# ===========================================
# LONG-TERM MEMORY (mem0ai)
# ===========================================
LONG_TERM_MEMORY_COLLECTION_NAME=agent_memories
LONG_TERM_MEMORY_MODEL=gpt-4o-mini
LONG_TERM_MEMORY_EMBEDDER_MODEL=text-embedding-3-small

# ===========================================
# RATE LIMITING
# ===========================================
RATE_LIMIT_ENABLED=true
RATE_LIMIT_DEFAULT="1000 per day,200 per hour"
RATE_LIMIT_CHAT="100 per minute"
RATE_LIMIT_CHAT_STREAM="100 per minute"

# ===========================================
# LOGGING
# ===========================================
LOG_LEVEL=DEBUG
LOG_FORMAT=console
```

---

## Database Configuration

### Option A: Local PostgreSQL with Docker

The easiest way to get started is using the provided Docker Compose setup for just the database:

```bash
# Start only the database container
docker compose --env-file .env.development up -d db
```

This starts a PostgreSQL 16 container with pgvector extension pre-installed. The container:
- Listens on port `5432`
- Creates a database with the name from `POSTGRES_DB`
- Stores data in a Docker volume for persistence

### Option B: Supabase (Cloud PostgreSQL)

If you prefer a managed solution:

1. Create a free account at [supabase.com](https://supabase.com)
2. Create a new project
3. Go to **Settings > Database** to find your connection details
4. Extract the connection string parts into your `.env`:

```bash
# From: postgres://postgres.myproject:password@aws-0-us-east-1.pooler.supabase.com:6543/postgres
POSTGRES_HOST=aws-0-us-east-1.pooler.supabase.com
POSTGRES_PORT=6543  # Use the pooler port (not 5432)
POSTGRES_DB=postgres
POSTGRES_USER=postgres.myproject
POSTGRES_PASSWORD=your_actual_password
```

> **Note**: Supabase connection pooling uses a different port (typically 6543) that supports session multiplexing.

---

## Running the Application

### Development Mode (Recommended)

Start the application in development mode with hot-reload:

```bash
make dev
```

This command:
1. Sources the environment variables from `.env.development`
2. Runs uvicorn with the `--reload` flag (auto-restarts on code changes)
3. Uses `uvloop` for better async performance
4. Starts on `http://localhost:8000`

### Alternative: Direct Python Run

```bash
source scripts/set_env.sh development
uv run uvicorn app.main:app --reload --port 8000 --loop uvloop
```

### Other Environment Options

```bash
make staging   # Run with staging configuration
make prod      # Run with production configuration
```

---

## Observability Stack

The project includes a complete monitoring stack via Docker Compose:

### Starting the Full Stack

```bash
make docker-compose-up ENV=development
```

This starts:
- **FastAPI** on `http://localhost:8000`
- **PostgreSQL** on `localhost:5432`
- **Prometheus** on `http://localhost:9090`
- **Grafana** on `http://localhost:3000`
- **cAdvisor** on `http://localhost:8080` (container metrics)

### Accessing the Dashboards

| Service | URL | Credentials |
|---------|-----|-------------|
| **API Swagger UI** | http://localhost:8000/docs | - |
| **API ReDoc** | http://localhost:8000/redoc | - |
| **Grafana** | http://localhost:3000 | admin / admin |
| **Prometheus** | http://localhost:9090 | - |
| **cAdvisor** | http://localhost:8080 | - |

### Grafana Dashboards

The project includes pre-configured dashboards for:
- API request rates and latency
- Rate limiting statistics
- Database connection pool usage
- LLM token usage and costs
- LangGraph agent execution metrics

---

## API Authentication

The API uses JWT-based authentication with session management.

### Workflow

```
User Registration → JWT Token → Include in Authorization Header
```

**Step 2: Login (get user token)**

The login response contains a **user token**. This token is used to create sessions, but not for chat:

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=you@example.com&password=your_password"
```

> **Note**: Login uses form data (`application/x-www-form-urlencoded`), not JSON. This is required for OAuth2 password grant flow.

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_at": "2025-01-01T00:00:00Z"
}
```

### Create a Session

The user token is for authentication, but chat endpoints require a **session token**. You need to create a session first:

```bash
# Replace USER_TOKEN with the token from login response
curl -X POST http://localhost:8000/api/v1/auth/session \
  -H "Authorization: Bearer USER_TOKEN"
```

Response:
```json
{
  "session_id": "a1b2c3d4-...",
  "name": "",
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "expires_at": "2025-01-01T00:00:00Z"
}
```

> **Important**: Use the **session token** (from `token` field), not the user token, for all chat endpoints.

### Using the Session Token

Now use the session token for chat:

```bash
# Replace SESSION_TOKEN with the token from the session response
curl -X POST http://localhost:8000/api/v1/chatbot/chat \
  -H "Authorization: Bearer SESSION_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, AI agent!"}'

---

## Testing the Setup

### 1. Health Check

Verify the API is running:

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "ok",
  "database": "connected"
}
```

### 2. Prometheus Metrics

Check that metrics are being exposed:

```bash
curl http://localhost:8000/metrics
```

### 3. Langfuse Tracing

After making some API calls:
1. Log into [Langfuse](https://cloud.langfuse.com)
2. Navigate to your project
3. Check the **Traces** tab to see detailed execution traces
4. Look for:
   - LangGraph node executions
   - LLM prompts and responses
   - Tool invocations
   - Memory operations

### 4. Test the Chat Endpoint

```bash
# First, get your token (from login)
TOKEN="your_access_token"

# Send a chat message
curl -X POST http://localhost:8000/api/v1/chatbot/chat \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "What is the capital of France?"}'
```

### 5. Test Streaming Response

```bash
curl -X POST http://localhost:8000/api/v1/chatbot/chat/stream \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"message": "Count to 5"}'
```

---

## Common Issues & Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'uvloop'`

```bash
# Install uvloop separately
pip install uvloop
```

### Issue: Database Connection Refused

```bash
# Check if PostgreSQL is running
docker ps | grep postgres

# Start the database
docker compose --env-file .env.development up -d db

# Verify connection
pg_isready -h localhost -p 5432 -U postgres
```

### Issue: `permission denied` when running make commands

```bash
# Make scripts executable
chmod +x scripts/*.sh
```

### Issue: Langfuse not showing traces

1. Verify your `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` are correct
2. Check that `LANGFUSE_HOST` matches your Langfuse deployment (cloud or self-hosted)
3. Look at the application logs for Langfuse initialization messages
4. Verify network connectivity to Langfuse

### Issue: OpenAI API Errors

- **Rate Limit**: Check your OpenAI account quotas
- **Invalid Key**: Verify `OPENAI_API_KEY` starts with `sk-`
- **Model Not Found**: Ensure the model name is correct (`gpt-4o`, `gpt-4o-mini`, `gpt-5`, etc.)

### Issue: Memory Errors with Large Embeddings

pgvector requires the `vector` extension. Verify it's enabled:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
```

---

## Environment-Specific Configurations

The project supports three environments:

| Environment | Use Case | Features |
|-------------|----------|----------|
| **development** | Local dev | Debug logging, hot-reload, relaxed rate limits |
| **staging** | Pre-production testing | Production-like, test data |
| **production** | Live deployment | Optimized, strict rate limits, JSON logs |

Each environment has its own `.env.*` file:
- `.env.development`
- `.env.staging`
- `.env.production`

---

## Project Structure Reference

```
fastapi-langchain-backend/
├── app/
│   ├── api/v1/           # API route handlers
│   │   ├── auth.py       # Authentication endpoints
│   │   └── chatbot.py    # Chat endpoints
│   ├── core/
│   │   ├── config.py     # Configuration management
│   │   ├── logging.py    # Structured logging setup
│   │   ├── langgraph/    # LangGraph agent definitions
│   │   └── prompts/      # System prompts
│   ├── models/           # SQLModel database models
│   ├── schemas/          # Pydantic request/response schemas
│   ├── services/         # Business logic (LLM, DB)
│   └── main.py           # FastAPI application entry
├── docker-compose.yml    # Full stack orchestration
├── Makefile              # Convenience commands
├── pyproject.toml        # Python dependencies
└── scripts/              # Utility scripts
```

---

## Next Steps

Now that your environment is running:

1. **Explore the API**: Visit http://localhost:8000/docs for interactive API documentation
2. **Set up evaluation**: Run `make eval` to evaluate model outputs
3. **Customize the agent**: Edit `app/core/langgraph/graph.py` to add custom nodes and tools
4. **Add system prompts**: Modify `app/core/prompts/system.md` to change agent behavior
5. **Configure memory**: Adjust `LONG_TERM_MEMORY_*` settings for your use case

---

## Additional Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/docs/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Langfuse Documentation](https://langfuse.com/docs)
- [Supabase PostgreSQL Guide](https://supabase.com/docs/guides/database)

---

**Happy Building!** 🚀