# Training checklist: rolling out context-driven engineering

Use this to train each team in the same order. Tick items per team in a copy of this file, or in your tracker.

## 0. Before any training (facilitator)

- [ ] Repo live, CODEOWNERS handles real, `context-check` required on PRs
- [ ] Four team files filled in (`platforms/*/AGENTS.md`)
- [ ] One worked example feature folder ready to show (copy of `features/_template`, filled in)
- [ ] Pilot feature chosen and a product + tech lead pair named
- [ ] Security rules in `org/security-and-privacy.md` aligned with bank policy
- [ ] Baseline metrics captured (see `ADOPTION-PLAYBOOK.md`)

## 1. Shared session for all teams (60 min)

Audience: iOS, Android, BFF, QA, product.

**Agenda**
1. (10 min) Why: four teams, one requirement, four interpretations. Context is the source of truth; code is derived.
2. (15 min) Tour of the repo: `AGENTS.md`, `org/`, `platforms/`, `features/`, `decisions/`.
3. (15 min) Walk one feature folder: spec, contract, `@AC` tags, analytics, edge cases.
4. (10 min) The flow: spec, contract, parallel build, tests from criteria, learnings back into context.
5. (10 min) Rules of the road: no customer data or secrets, context changes via PR, CI checks.

**Everyone can answer after the session**
- [ ] Where do I find the requirements for a feature?
- [ ] Who must approve a contract change?
- [ ] What is an `@AC` tag and who uses it?
- [ ] What must never go into this repo or a prompt?
- [ ] Where do I record a new edge case?

## 2. Role sessions (45 min each)

### Product and feature owners
- [ ] Write a spec from the template: problem, scope, flows, business rules, open questions
- [ ] Write three acceptance scenarios with unique `@AC-nnn` tags
- [ ] Know the `draft` to `ready` status rule: no build starts on a draft with open questions
- [ ] Practice: turn one real ticket into a feature folder

### Tech leads (all platforms)
- [ ] Own and maintain their team's `AGENTS.md`; keep it short
- [ ] Review contract PRs with BFF, iOS and Android represented
- [ ] Can run `python3 scripts/check_context.py` and read its failures
- [ ] Practice: fill in the `[bracketed]` slots of their team file and have a peer review it

### BFF engineers
- [ ] Contract first: OpenAPI agreed before build
- [ ] Additive-only changes on a live version; breaking changes need a new version
- [ ] Provide examples or mocks so mobile can build in parallel
- [ ] Practice: add an endpoint to a contract, get it approved, then implement

### iOS and Android engineers
- [ ] Load context in this order: root, org, team file, feature folder
- [ ] Use the generated API client; never hand-edit it
- [ ] Reference `@AC` tags in tests
- [ ] Check parity with the other platform before calling a feature done
- [ ] Practice: implement one scenario on both platforms and compare behaviour

### QA engineers
- [ ] Derive tests from `acceptance.feature`, not from the implementation
- [ ] Every `@AC` tag has at least one test; gaps are reported
- [ ] Use synthetic data only
- [ ] Practice: write tests for three scenarios and find one gap in the criteria

### Engineering managers
- [ ] Protect pilot time and enforce "no ticket starts without a ready feature folder"
- [ ] Review the metrics monthly
- [ ] Know the anti-patterns in `ADOPTION-PLAYBOOK.md`

## 3. Working with AI coding agents (30 min, all engineers and QA)

- [ ] Point the agent at the root `AGENTS.md`, your team file and the feature folder
- [ ] Tell the agent to stop and flag when code and context disagree
- [ ] Never paste customer data, tokens or internal hostnames into a prompt
- [ ] Treat generated code as untrusted until reviewed and tested
- [ ] Ask the agent to propose a context update when it finds a new edge case
- [ ] Practice: run one task with the context loaded and one without; compare results

## 4. Hands-on lab (90 min, mixed team of one person per role)

1. Product writes a small spec and three scenarios.
2. BFF drafts the contract; iOS and Android leads review it.
3. iOS, Android and BFF each implement their part with agents using the loaded context.
4. QA writes tests from the tags.
5. Run `python3 scripts/check_context.py` and fix what it reports.
6. Team adds one edge case discovered during the lab to `edge-cases.md`.

**Lab is passed when**
- [ ] The contract was approved before any build
- [ ] iOS and Android behave the same for every tagged scenario
- [ ] Every `@AC` tag has a test
- [ ] CI check passes
- [ ] The edge-case file was updated in the same PR

## 5. Readiness gate before a team works on real features

- [ ] Whole team attended the shared session
- [ ] Role session done for each role on the team
- [ ] Team file reviewed by a peer team's lead
- [ ] Lab passed
- [ ] Team knows who owns the repo and how to request changes

## 6. Reinforce after training

- [ ] Weekly 30-minute retro during the pilot: what was missing or wrong in the context?
- [ ] Buddy pairing: each new squad is paired with a pilot squad for its first feature
- [ ] 30, 60 and 90 day check-ins on the metrics
- [ ] Refresh the worked example whenever the template changes

## Quick reference card

1. Read: root `AGENTS.md`, `org/`, team file, feature folder.
2. Contract first. No breaking changes without BFF, iOS and Android lead review.
3. Every scenario has an `@AC` tag. Every tag has a test.
4. No customer data, secrets, tokens or hostnames. Ever.
5. Learned something? Update the feature folder in the same PR.
6. Run `python3 scripts/check_context.py` before you push.
