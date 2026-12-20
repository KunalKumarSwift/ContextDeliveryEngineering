# Adoption playbook: how we drive this across iOS, Android, BFF and QA

## Roles

| Role | Responsibility |
|---|---|
| Sponsor (Eng Manager) | Sets expectations, protects pilot time, reviews metrics |
| Context architect | Owns `org/`, CI checks and ADRs |
| Platform tech leads (iOS, Android, BFF, QA) | Own their `platforms/<team>/AGENTS.md` and review contracts |
| Feature pair (Product + tech lead) | Owns each feature folder from spec to ship |

## Phases

### Phase 0: Prepare (week 1)
- Create the repo, set real CODEOWNERS handles, turn on branch protection and required checks.
- Align `org/security-and-privacy.md` with the bank's policies. Link, don't copy.
- Pick one pilot feature that touches BFF, iOS, Android and QA.

### Phase 1: Foundations (weeks 1-2)
- Each tech lead fills in their team file and keeps it under about 150 lines.
- Each team adds a root `AGENTS.md` to its code repo that points here.
- Run a 60-minute kickoff: the flow, the tags, the contract-first rule.

### Phase 2: Pilot (weeks 3-6)
- Pilot feature goes through the full flow in `README.md`.
- Contract is agreed before any build starts.
- QA derives tests from `@AC` tags. CI reports tagged criteria with no test.
- Weekly 30-minute retro: what was missing or wrong in the context?
- Record baseline and pilot numbers (see Metrics).

### Phase 3: Harden (weeks 7-8)
- Fix the context gaps found in the pilot.
- Turn on `--tests-dir` checks in each code repo's CI.
- Add contract tests between each mobile app and the BFF.
- Write ADRs for decisions made during the pilot.

### Phase 4: Expand (weeks 9-12)
- Roll out squad by squad. Each new squad gets a buddy from a pilot squad.
- Add a "context review" step to sprint planning: no ticket starts without a ready feature folder.
- Review metrics with the sponsor at the end of week 12. Decide: expand, adjust or stop.

## Cadence

- **Every PR:** update the feature folder if behaviour or edge cases changed.
- **Every sprint:** tech leads skim stale or growing files.
- **Every 90 days:** `last_reviewed` refresh. CI fails on stale specs.
- **Quarterly:** sponsor reviews metrics and prunes the context set.

## Metrics

| Metric | Why |
|---|---|
| iOS/Android behaviour differences found in QA | Shows parity improving |
| Contract-related defects | Shows contract-first working |
| PR review cycles and rework | Shows clearer requirements |
| Acceptance criteria with no test | Shows traceability |
| Time to first merged change for a new engineer | Shows onboarding value |
| Context files past their review date | Shows context health |

Capture a baseline before the pilot, even a rough one.

## Anti-patterns

- Treating context as documentation nobody reads. Fix: agents and CI consume it.
- One giant file. Fix: layers, short files, links.
- Context updated "later". Fix: same PR, enforced by the PR template.
- Putting customer data or secrets in context. Fix: security rules, review, scanning.
- Skipping the contract step because "we're in a hurry". Fix: it is the step that saves the time.

## Pilot checklist

- [ ] Repo, CODEOWNERS and required checks live
- [ ] Four team files filled in
- [ ] Pilot feature chosen and feature folder created from `_template`
- [ ] Contract reviewed by BFF, iOS and Android leads
- [ ] Baseline metrics captured
- [ ] Retro scheduled weekly
