---
name: add-api-endpoint
description: Playbook for adding or changing a Pulse Kit FastAPI endpoint together with its test and docs. Use this when asked to add, rename or change an API route in Pulse Kit.
---

# Add or change a Pulse Kit API endpoint

Follow these steps in order. Use `checklist.md` in this skill folder as the final check.

1. Confirm the route, method, request body and response body from the task. If any are missing, ask in the pull request instead of guessing.
2. Add or update Pydantic models for the request and response.
3. Add the handler to the `APIRouter` for that resource in `src/`. Keep the handler thin; put logic in a small function.
4. Add a pytest test in `tests/` with `fastapi.testclient.TestClient` covering one success case and one client-error case.
5. Run `pytest -q` and fix failures before you continue.
6. Update the API section of `README.md` with the new or changed route.
7. Open a pull request with the What, Why, How validated, Risk and Rollback headings, and request a human review. Do not merge.
