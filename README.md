# SkillGraph

**Don't just claim skills. Prove them.**

SkillGraph is an evidence-backed skill intelligence platform. It models capabilities as a graph connected to projects, assessments, experience and other evidence. It is designed for individuals, recruiters, universities and organisations.

## Stack

- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy, Alembic and PostgreSQL
- **Frontend:** React, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query and Recharts
- **AI:** Pluggable OpenAI and Anthropic adapters, with a deterministic fallback labelled as rule-based

## Run with Docker

```bash
cp backend/.env.example .env
docker compose up --build
```

Open `http://localhost:8080`. API health is available at `http://localhost:8000/health`.

## Local development

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements-dev.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000

# In a second terminal
cd frontend
npm install
npm run dev
```

## Tests

```bash
cd backend && pytest
cd frontend && npm run test:e2e
```

## Structure

```text
backend/   FastAPI application, domain services, models, migrations and tests
frontend/  React + TypeScript app, pages, graph and UI components
docs/      Architecture and proficiency methodology
```

## Trust and limitations

Demo content, deterministic estimates and imported GitHub metadata are not human verification. Authentication and persistence routes include starter scaffolding; complete authentication, authorization, tenant isolation and database-backed workflows before handling real user data.
