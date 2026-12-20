# ContextDeliveryEngineering

Shared context repo for iOS, Android, Node.js BFF and QA teams. See `docs/ADOPTION-PLAYBOOK.md` for how to drive it and `docs/TRAINING-CHECKLIST.md` for training each team. A worked example lives in `features/example-low-balance-alert/`.


Shared source of truth for the iOS, Android, Node.js BFF and QA teams.
Context is the primary artifact. Code is derived from it.

## Layout

| Path | Purpose | Owner |
|---|---|---|
| `AGENTS.md` | Entry point every AI agent and engineer reads first | Eng Manager |
| `org/` | Rules that apply to every team (security, privacy, DoD) | Architect + Eng Manager |
| `platforms/<team>/AGENTS.md` | Per-team rules. Copy into each code repo, or reference from it | Team tech lead |
| `features/<feature>/` | One folder per feature: spec, contract, acceptance, analytics, edge cases | Product + tech lead pair |
| `decisions/` | ADRs: why we chose what we chose | Whoever makes the decision |
| `scripts/check_context.py` | CI guardrail for completeness and freshness | Architect |

## How a feature flows

1. Copy `features/_template` to `features/<feature-name>`.
2. Product and a tech lead fill in `spec.md` and `acceptance.feature`.
3. BFF, iOS and Android leads agree `contract.openapi.yaml` BEFORE build starts.
4. Teams build in parallel. Agents load: root `AGENTS.md`, `org/`, the team file, and the feature folder.
5. QA writes tests from `acceptance.feature`. Every `@AC-nnn` tag must map to a test.
6. Anything learned during build goes back into the feature folder in the same PR.

## Using it from code repos

Pick one:
- **Submodule or subtree:** add this repo to each code repo under `/context`.
- **Copy-in:** copy `platforms/<team>/AGENTS.md` to the code repo root and link to this repo for the rest.

In each code repo's `AGENTS.md`, point to `context/AGENTS.md`, the team file, and the feature folder for the current work.

## Rules

- Context changes go through PRs. CODEOWNERS enforces reviewers.
- Keep files short. Link out instead of pasting.
- Never put customer data, secrets, tokens or internal hostnames in this repo.
- Review each feature folder at least every 90 days (`last_reviewed`). CI fails on stale files.
