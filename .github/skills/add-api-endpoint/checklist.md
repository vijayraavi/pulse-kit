# Endpoint checklist

- [ ] Route, method and models match the task.
- [ ] Handler is thin; logic is in a function that can be tested on its own.
- [ ] `GET /healthz` still returns 200 and the git SHA.
- [ ] A success test and a client-error test exist and pass with `pytest -q`.
- [ ] No secrets, URLs or keys are hard-coded.
- [ ] `README.md` API section is updated.
- [ ] The pull request asks for a human review. Nothing is merged by the agent.
