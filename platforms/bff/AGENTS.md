---
owner: bff-leads
last_reviewed: 2026-12-20
---
# Node.js BFF team context

Fill the bracketed items with your real values. Keep this file under about 150 lines.

## Stack
- Node [version], TypeScript strict, [Fastify / Express]
- Tests: [Jest / Vitest], contract tests: [tool]

## Architecture
- The BFF shapes data for mobile. It does not own business rules that belong in downstream services.
- Routes validate input against the OpenAPI contract. Reject unknown fields.
- Downstream calls are wrapped in provider modules with timeouts, retries and circuit breaking.

## Contract rules
- `features/<feature>/contract.openapi.yaml` is the source of truth.
- No breaking change without a contract PR approved by BFF, iOS and Android leads.
- Additive changes only on a live version. Breaking changes need a new version and a deprecation plan.
- Provide a mock or example response for every endpoint so the mobile teams can build in parallel.

## Security
- Authenticate and authorize every route. Follow `org/security-and-privacy.md`.
- No PII or tokens in logs. Use correlation IDs.
- Return stable error codes. Never leak stack traces or downstream messages.

## Commands
- Build: `[command]`
- Unit tests: `[command]`
- Contract tests: `[command]`
- Lint: `[command]`

## Never
- Change response shapes without updating the contract.
- Add endpoints that are not in a feature folder.

## Done means
See `org/definition-of-done.md`, plus: contract tests pass against both mobile consumers.
