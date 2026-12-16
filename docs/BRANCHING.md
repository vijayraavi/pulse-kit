# Branching and merge rules for Pulse Kit

Pulse Kit uses **GitHub flow**: `main` is always releasable, and every change (from a person or an agent)
lives on its own short-lived branch and reaches `main` through a pull request.

## What protects `main`

Two repository rulesets target the default branch. Rulesets layer, and the strictest version of each rule applies.

| Ruleset | Rules | Bypass |
|---|---|---|
| `main-guardrails` | Pull request required (squash only, conversations resolved), required checks `lint`, `test`, `build-image` (branch up to date), Copilot code review requested automatically, no force push, no deletion | Nobody |
| `main-human-review` | 1 approving review, code owner review, the last push approved by someone else, stale approvals dismissed, one extra approval for Copilot pull requests that aren't attributed to a person | The repository owner, **for pull requests only** (every bypass is logged in Rule Insights) |

## Rules for agents

- Agents (Copilot cloud agent, agent mode, Agentic Workflows) open pull requests. They never push to `main`.
- Copilot code review comments are advice. Copilot approvals are off in this repository and must stay off.
- A human reads the diff, resolves every conversation and merges. Agent pull requests are never auto-merged.
- Changes to `.github/workflows/` and `infra/` get an extra careful human read (see `.github/CODEOWNERS`).

## When a second maintainer joins

Remove the owner bypass from `main-human-review`, so every pull request needs an approval from someone who did not push the last change.
