# SkillGraph Architecture

## Overview
The product is split into a React client and FastAPI service backed by PostgreSQL. The client calls JSON endpoints under `/api`; routers are grouped by auth, skills, evidence, graph, assessments, organisations, intelligence and platform.

## Backend
- **API:** request validation and HTTP contracts.
- **Services:** evidence quality, proficiency, inference, career matching and organisational summaries.
- **Models:** SQLAlchemy user, skill, user-skill and intelligence records.
- **Data:** starter taxonomy, roles, questions, projects and opportunities.
- **AI adapters:** provider interface for OpenAI and Anthropic with a deterministic fallback.

## Frontend
- **Pages:** dashboard, skills, graph, evidence, gaps, careers and coach.
- **Features:** evidence forms, insight cards, charts and skill selection.
- **Graph:** node presentation and layout helpers.
- **API client:** common fetch wrapper with bearer token support.

## Runtime
Docker Compose runs PostgreSQL, the API and an Nginx-served frontend. Vite proxies API requests during local development.

## Trust boundaries
LLM responses are untrusted and require schema validation. Imported metadata is not verification. Authentication, authorization, rate limiting and tenant isolation must be fully configured before production use.
