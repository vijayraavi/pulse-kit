# Pulse Kit

Personal learning project from "15 Days of Agentic DevOps on Azure + GitHub".
A small FastAPI checklist API plus a static UI, served from one container and later hosted on Azure Container Apps.

Agent and contributor rules: see `AGENTS.md` and `.github/copilot-instructions.md`.

## API

- `GET /healthz` returns `200` with `{"status":"ok","sha":"<git-sha>"}`.
- `GET /api/items` returns `200` with a JSON list of items.
- `POST /api/items` accepts `{"title":"<1-200 chars>"}` and returns `201` with `{"id":<int>,"title":"<title>","done":false}`.
