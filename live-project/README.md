# Live Project — "PrepBoard" (AI Interview-Prep SaaS)

## What it is
A web app that helps people track job applications and prepare for
interviews. Paste a job description → get a tailored prep plan generated
from a real question bank (my interview-prep/ folder = seed content).
Sellable later: multi-user, auth, subscriptions-ready.

## What I learn by building it (the whole point)
- React + TypeScript — every screen, typed props/state
- Python + type annotations — pydantic schemas, typed functions
- FastAPI — routers, auth, dependency injection
- SQL — postgres tables, joins, migrations
- NoSQL — mongo for chat/prep history; learn WHEN to pick which DB
- AI — RAG: JD + question bank → tailored plan
- DSA applied to features — search, streaks, tag filters
- System design — per-milestone design notes: why this shape

## Structure
backend/app/ — FastAPI app
  routers/   front door: URL → function
  schemas/   bouncer: pydantic validates request shape
  models/    table blueprints (SQLAlchemy)
  db/        database connections (postgres + mongo)
  core/      config, auth, security
  ai/        RAG/agent logic
frontend/src/ — React + TS app (pages, components, api, types)
milestones/   — ordered build plan, one feature at a time
docs/         — design notes + LEARNING-PLAN.md

## Milestones
00 skeleton → 01 auth → 02 CRUD → 03 postgres → 04 nosql
→ 05 ai → 06 polish → 07 ship