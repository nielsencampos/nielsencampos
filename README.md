# Nielsen Campos
Data Platform Engineer & Technical Lead
 
I architect data platforms and lead the teams that build them — from large-scale ingestion pipelines to the backend services and AI agent systems built on top, using Python, Snowflake, AWS, and modern distributed architectures.
 
## 🚀 Featured Projects
 
### Chess Trainer
 
Open-source chess opening trainer that runs on your own machine: a bot plays your repertoire, Stockfish takes over when book theory ends, and every game is saved for review.
 
- Local-first web app: FastAPI backend, DuckDB storage, opening book seeded with the full Lichess openings catalog
- Real clocks, Chess960, PGN, and Chess.com / Lichess game import; no accounts needed
- Distributed as a Docker image (GHCR) and a desktop app preview for Windows, macOS and Linux (amd64 / arm64)
- UI in 27 languages (English, Portuguese and Spanish reviewed by hand); v1.0 released; docs checked in CI with LanguageTool and Vale
- AI-assisted workflow (Claude Code), with every change reviewed through pull requests
- Built with Python 3.13, FastAPI, DuckDB, python-chess, Stockfish, uv
 
🔗 https://github.com/nielsencampos/chess-trainer
 
### Lotofacil Data Pipeline
 
End-to-end data pipeline for a Brazilian lottery, from a public API to a tested medallion model and a public statistics report — rebuilt from scratch in under two minutes.
 
- Raw JSON versioned in git as the source of truth → PostgreSQL (JSONB) → dbt bronze / silver / gold
- Silver star schema with primary, unique and foreign keys enforced in PostgreSQL, and every table and column documented in the database via `persist_docs`
- Deterministic surrogate keys, text normalization and 176 data tests catching dirty source data
- Statistics report published on GitHub Pages (English and Portuguese): fairness tests, odds vs. observed winners, expected value and draw similarity
- CI (GitHub Actions) building and testing the full model against a Postgres service container; validated locally with `act` and Dependabot CLI
- Built with Python, dbt, PostgreSQL, Docker, uv
 
🔗 https://github.com/nielsencampos/lotofacil · 📊 [Statistics report](https://nielsencampos.github.io/lotofacil/)
 
### Dummy User Manager
 
Production-ready user management API showcasing clean layered architecture and conscious design trade-offs.
 
- Clean layered architecture: routes → services → repositories → DuckDB
- OAuth2 password flow with short-lived JWT access tokens, refresh tokens and logout with revocation
- Role-based access: admins manage every user, users manage only their own profile; automatic lockout after failed logins
- 100+ tests plus a Playwright QA suite; docs in English and Portuguese, checked with LanguageTool in CI
- Kubernetes-ready with CI/CD (GitHub Actions) publishing images to GHCR, pre-commit hooks (Ruff, Pyright)
- Built with FastAPI, DuckDB, PyJWT, Python 3.13, Docker
 
🔗 https://github.com/nielsencampos/dummy-user-manager
 
## ⚙️ Tech Stack
- Python • FastAPI • Pydantic
- Snowflake • Databricks • dbt • Airflow
- PostgreSQL • DuckDB • Spark • Kafka
- AWS • Docker • Kubernetes • GitHub Actions
- Claude Code • Snowflake Cortex Code
 
## 🧠 Focus
- Data Platform Architecture & Leadership
- Backend Systems & APIs
- AI Agent Systems
- Data Modeling & Data Quality
 
