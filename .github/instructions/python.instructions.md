---
applyTo: "src/**/*.py,tests/**/*.py"
---

# Python rules for Pulse Kit

- Use type hints on every public function and Pydantic models for request and response bodies.
- Keep route handlers thin. Put one `APIRouter` per resource in `src/`.
- Return JSON. Raise `HTTPException` with a clear `detail` for client errors.
- Every new or changed endpoint gets a pytest test in `tests/` that uses `fastapi.testclient.TestClient`.
- Keep the in-memory item store behind one small module so persistence can be added later without touching routes.
- Read configuration from environment variables. Never hard-code URLs, keys or the git SHA.
- Follow PEP 8 and keep functions short.
