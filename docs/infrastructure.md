# Infrastructure and Observability

This document provides a detailed explanation of the core infrastructure, observability, and developer tools used in this project.

## 🔍 Langfuse (LLM Observability)

**Langfuse** is an open-source observability and analytics platform designed specifically for LLM applications. In this project, it serves several critical roles:

-   **Tracing**: Every interaction with an LLM is traced. You can see the full prompt, the model's response, token usage, and latency in the Langfuse dashboard.
-   **Debugging**: When an agent fails or produces an unexpected output, Langfuse allows you to inspect the exact sequence of events (traces) to identify where it went wrong.
-   **Evaluation**: The project's evaluation framework (`evals/`) integrates with Langfuse to fetch traces and run automated metrics-based evaluations.
-   **Monitoring**: It provides high-level metrics on costs, latency, and success rates across different models.

**Configuration**:
-   `LANGFUSE_PUBLIC_KEY`
-   `LANGFUSE_SECRET_KEY`
-   `LANGFUSE_HOST` (default: `https://cloud.langfuse.com`)

---

## 📝 Structured Logging

The application uses **structlog** for modern, structured, and contextual logging.

### Key Features
-   **Environment-Specific Formatting**:
    -   **Development**: Logs are rendered as pretty, colored text in the console for easy reading.
    -   **Production/Staging**: Logs are rendered as **JSON** objects. This is critical for centralized log aggregation systems (like ELK or CloudWatch) to easily parse and query logs.
-   **Request Context**: Every log entry automatically includes a `request_id`, `session_id`, and `user_id` (if available) thanks to a custom `ContextVar`-based middleware (`app/core/logging.py`).
-   **No F-Strings**: Variables are passed as keyword arguments (e.g., `logger.info("event_name", user_id=123)`), ensuring that the data remains structured and searchable.
-   **Automatic Exception Tracking**: Full stack traces are captured with context preservation when using `logger.exception()`.

---

## 📊 Prometheus & Grafana (Monitoring)

The project includes a full monitoring stack based on **Prometheus** for metrics collection and **Grafana** for visualization.

### Prometheus
Prometheus scrapes the `/metrics` endpoint (exposed via `starlette_prometheus`) to collect time-series data:
-   **HTTP Metrics**: Request counts (`http_requests_total`), durations (`http_request_duration_seconds`), and status codes.
-   **Database Metrics**: Active connections (`db_connections`).
-   **LLM Metrics**: Custom counters and histograms for LLM inference duration (`llm_inference_duration_seconds`) and custom business metrics like `orders_processed_total`.

### Grafana
Grafana provides pre-configured dashboards to visualize these metrics. You can access it at `http://localhost:3000` (default credentials: `admin`/`admin`).
-   **API Performance**: Monitor latency and throughput in real-time.
-   **Rate Limiting**: Track how many requests are being throttled.
-   **System Health**: Overview of database and system resource usage.

---

## ⚙️ Pylance (Python Language Server)

You might have noticed `"python.languageServer": "Pylance"` in the `.vscode/settings.json` file.

**Pylance** is Microsoft's official Python language server for VS Code. It is built on top of **Pyright** and provides:
-   **High-performance Type Checking**: Real-time feedback on type errors without running the code.
-   **IntelliSense**: Fast and accurate code completion and suggestions.
-   **Auto-imports**: Automatically suggests and adds missing import statements.
-   **Indexing**: Efficient cross-file navigation and symbol searching.

This configuration ensures a superior developer experience by making the editor fast, smart, and helpful.
