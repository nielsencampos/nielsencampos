# Nielsen Campos
Data Platform Engineer & Technical Lead
 
I architect data platforms and lead the teams that build them — from large-scale ingestion pipelines to the backend services and AI agent systems built on top, using Python, Snowflake, AWS, and modern distributed architectures.
 
## 🚀 Featured Projects
 
### Chess Trainer
 
Open-source chess opening trainer that runs on your own machine: a bot plays your repertoire, Stockfish takes over when book theory ends, and every game is saved for review.
 
- Local-first web app: FastAPI backend, DuckDB storage, opening book seeded with the full Lichess openings catalog
- Real clocks, Chess960, PGN, and Chess.com / Lichess game import; no accounts needed
- Distributed as a Docker image (GHCR) and a desktop app preview for Windows, macOS and Linux (amd64 / arm64)
- UI in 27 languages (English, Portuguese and Spanish reviewed by hand); docs checked in CI with Vale
- AI-assisted workflow (Claude Code), with every change reviewed through pull requests
- Built with Python 3.13, FastAPI, DuckDB, python-chess, Stockfish, uv
 
🔗 https://github.com/nielsencampos/chess-trainer
 
### Lotofacil Data Pipeline
 
End-to-end data pipeline for a Brazilian lottery, from a public API to a tested medallion model — rebuilt from scratch in under two minutes.
 
- Raw JSON versioned in git as the source of truth → PostgreSQL (JSONB) → dbt bronze / silver / gold
- Silver star schema with primary, unique and foreign keys enforced in PostgreSQL, and every table and column documented in the database via `persist_docs`
- Deterministic surrogate keys, text normalization and 176 data tests catching dirty source data
- CI (GitHub Actions) building and testing the full model against a Postgres service container; validated locally with `act` and Dependabot CLI
- Built with Python, dbt, PostgreSQL, Docker, uv
 
🔗 https://github.com/nielsencampos/lotofacil
 
### Dummy User Manager
 
Production-ready CRUD API showcasing clean layered architecture and conscious design trade-offs.
 
- Clean layered architecture: routes → services → repositories → DuckDB
- Full CRUD lifecycle with authentication, automatic lockout, and Pydantic validation
- Kubernetes-ready with CI/CD (GitHub Actions), pre-commit hooks (Ruff, Pyright)
- Built with FastAPI, DuckDB, Python 3.13, Docker
 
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
 
