# AI Customer Expert

A multi-tenant AI customer-support SaaS that helps software and service businesses answer customer questions using their own help content, operating instructions, skills, and past support emails. Each business has an isolated workspace, its own connections and configuration, and auditable AI usage.

> **Project status:** Planning and database-design stage. Features described below are the intended scope; they should not be presented as completed until implemented and tested.

## The six main features

1. **Workspace & Settings** — Businesses sign up and manage an isolated workspace. Owners configure provider connections, encrypted API keys, Gmail, local Ollama models, agent roles, prompts and prompt versions. Model calls are traced with token usage, cost and latency. Personal information is masked before model calls and logs.

2. **Knowledge Brain** — The system builds a business-specific knowledge base from five sources: sitemaps, individual page URLs, written instructions, reusable skills, and past Gmail threads. It crawls politely in background jobs, understands useful page screenshots, tracks changes and URL health, and keeps archived or quarantined content out of answers. Hybrid keyword and vector search returns relevant passages and their sources through a dedicated API.

3. **Ask & Teach Chat** — A team member pastes a real customer question and chooses an agent role: Support Engineer, Support Executive or AI Consultant. The assistant answers from the Knowledge Brain and shows its sources and execution trace. A human can correct an answer; the correction can become a proposed lesson or skill change that requires approval. Risky refund, legal and angry-customer cases are routed to a human.

4. **Eval Lab** — Teams run a repeatable benchmark against the configured Claude, Gemini, OpenRouter and local Ollama models. Results compare answer quality, correctness, latency and estimated cost. The lab supports model routing, fallback choices, judge-versus-human checks and prompt-cache cost comparisons.

5. **Self-Improve Loop** — The system reviews failed evaluations and approved feedback, asks Claude Opus 5.5 to propose a prompt or skill improvement on a separate Git branch, reruns evaluations, and creates a report. A human must approve a change before it becomes active; approved changes can be rolled back.

6. **Go Live in 15 Minutes** — A guided onboarding flow helps a business add provider keys, import its help center or documents, connect Gmail, choose roles and tone, generate a starter test set, and run readiness evaluations. The customer chat is enabled only after the business reaches its chosen readiness threshold.

## Architecture principles

- One application and one PostgreSQL database, with strict business-level data isolation.
- The Knowledge Brain is a separate service/API boundary. Chat and Eval Lab call that API instead of duplicating retrieval logic.
- PostgreSQL 18 with `pgvector` (0.8.7 or newer) and PostgreSQL full-text search.
- Python 3.14, async type hints, FastAPI, SQLAlchemy 2.0, Alembic, Jinja and HTMX.
- PostgreSQL-backed background jobs using Procrastinate; Docker Compose starts the application.
- Claude is the primary provider. The evaluation layer also supports the specified Gemini, OpenRouter and two local Ollama models (`gemma4:e4b`, `qwen3.5:4b`).
- Provider credentials are encrypted at rest. Secrets, raw personal data and unmasked sensitive content must never be written to logs.

## Run locally

The project is under development. Once the application and Docker Compose configuration are implemented, the intended startup command is:

```bash
docker compose up --build
```

Create a local `.env` from `.env.example` and supply the required database and encryption settings. Never commit `.env`, API keys, OAuth secrets or passwords.

### Local-model-only mode

Install Ollama and pull the two required models:

```bash
ollama pull gemma4:e4b
ollama pull qwen3.5:4b
ollama list
```

Set the local model endpoint to `http://localhost:11434`. In local-only mode, disable cloud-provider connections and route supported model tasks to the two local models. Quality, latency and capability may differ from cloud models; those differences must be measured and documented in `EVALS.md`.

## Repository map

```text
app/
  workspace/       # Feature 1: accounts, businesses and settings
  knowledge/       # Feature 2: ingestion, indexing and retrieval API
  chat/            # Feature 3: Ask and Teach
  evaluations/     # Feature 4: benchmarks and model routing
  improvement/     # Feature 5: proposed improvements and approvals
  onboarding/      # Feature 6: guided Go Live setup
docs/
  UX.md
  DATABASE.md
  STACK.md
features/
  *.md
```

## Security and tenancy

Every tenant-owned record is associated with a `business_id`. API authorization and PostgreSQL row-level security must both enforce tenant boundaries. Tests must prove that one business cannot read, update, or delete another business's records. Business deletion must remove its dependent database records, embeddings, stored files and provider tokens. Use least-privilege Gmail scopes and mask phone numbers, payment-card numbers and addresses before sending content to a model or storing traces.

## Evaluation targets

The capstone benchmark requires a 180-test suite. The Knowledge Brain target is at least 98% correct with correct citations and no use of quarantined or archived pages. Ask & Teach also targets at least 98% correct, blocks prompt-injection attempts, routes required sensitive cases to a human, and improves at least 8 of 10 approved teaching tests. Report measured results; do not claim targets have been achieved before running the tests.

## Current documentation

- [`DATABASE.md`](DATABASE.md) — proposed PostgreSQL tables, keys, indexes, tenancy and ER diagram.
- [`features/`](features/) — four planned product extensions. These are plans only, not part of the six required features.
- [`ROADMAP.md`](ROADMAP.md) — proposed order and dependencies for those extensions.
