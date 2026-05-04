# AI Agent Development Guide (Simplified)

## Overview

This project is an AI agent system using:

* LangGraph (agent workflows)
* FastAPI (API)
* Langfuse (LLM tracing)
* PostgreSQL + pgvector (memory)
* JWT auth
* Prometheus + Grafana (monitoring)

---

## Core Rules (Must Follow)

### Imports

* Always put imports at the top of the file
* Never import inside functions or classes

### Logging

* Use `structlog` only
* Event names must be `lowercase_with_underscores`
* Do NOT use f-strings in logs
* Pass variables as keyword arguments
* Use `logger.exception()` for errors

Example:

```python
logger.info("chat_request_received", session_id=session.id)
```

---

### Retries

* Always use `tenacity`
* Use exponential backoff

---

### Output

* Use `rich` for all console output

---

### Caching

* Cache only successful results
* Never cache errors

---

### FastAPI

* All routes must have rate limiting
* Use dependency injection
* All DB operations must be async

---

## Coding Style

* Use `async def` for async work
* Always include type hints
* Use Pydantic models (not raw dicts)
* Prefer simple functions over classes
* File names: `lowercase_with_underscores`
* Follow RORO (Receive Object → Return Object)

---

## Error Handling

* Check errors early (guard clauses)
* Return early on failure
* Keep happy path last
* Use `HTTPException` for expected errors

---

## LangGraph Rules

* Use `StateGraph` for workflows
* Define state with Pydantic models
* Use `CompiledStateGraph` in production
* Use `AsyncPostgresSaver` for persistence
* Use `Command` to control flow

---

## LLM + Tracing

* All LLM calls must use Langfuse tracing
* Use Langfuse CallbackHandler

---

## Memory (mem0ai)

* Use `AsyncMemory`
* Store per `user_id`
* Use async methods: `add`, `get`, `search`, `delete`

---

## Auth & Security

* Use JWT authentication
* Use session-based auth
* Validate inputs with Pydantic
* Store secrets in environment variables

---

## Database

* Use SQLModel
* Use async DB operations
* Store models in `app/models/`

---

## Performance

* Avoid blocking operations
* Use async everywhere
* Cache frequently used data
* Use connection pooling
* Stream LLM responses when possible

---

## Observability

* Trace all LLM calls with Langfuse
* Use Prometheus for metrics
* Log with context (request_id, user_id, session_id)

---

## Testing

* Use evaluation metrics (in `evals/`)
* Store metrics as markdown
* Output results as JSON

---

## Configuration

* Use `.env` files per environment
* Use Pydantic Settings
* Never hardcode secrets

---

## 10 Key Rules

1. Rate limit all routes
2. Trace all LLM calls
3. Handle errors properly
4. Use structured logging
5. Use tenacity for retries
6. Use rich for output
7. Cache only success
8. Keep imports at top
9. Use async DB operations
10. Use type hints + Pydantic

---

## Common Mistakes (Avoid These)

* Using f-strings in logs
* Importing inside functions
* Missing rate limits
* Missing Langfuse tracing
* Caching errors
* Using `logger.error()` instead of `exception()`
* Blocking async code
* Hardcoding secrets
* Missing type hints

---

## When Changing Code

1. Read existing code first
2. Follow current patterns
3. Keep style consistent
4. Add structured logs
5. Handle errors early
6. Add type hints + Pydantic
7. Ensure LLM tracing is enabled
