# Pulse Kit

Personal learning project from "15 Days of Agentic DevOps on Azure + GitHub".
A small FastAPI checklist API plus a static UI, served from one container and later hosted on Azure Container Apps.

Agent and contributor rules: see `AGENTS.md` and `.github/copilot-instructions.md`.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
pytest -q
uvicorn main:app --app-dir src --reload
```

## API

- `GET /healthz` returns `200` with `{"status":"ok","sha":"<git-sha>"}`.
- `GET /api/items` returns `200` with a JSON list of items.
- `POST /api/items` accepts `{"title":"<1-200 chars>"}` and returns `201` with `{"id":<int>,"title":"<title>","done":false}`.
- `PATCH /api/items/{id}` accepts `{"done":true}` and returns `200` with the updated item; unknown ids return `404` and invalid payloads return `422`.

Example curl commands (bash/zsh):

PowerShell equivalent (example): `Invoke-RestMethod http://localhost:8000/healthz`

```bash
curl http://localhost:8000/healthz
curl http://localhost:8000/api/items
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn FastAPI"}'
```
