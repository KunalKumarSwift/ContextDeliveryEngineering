# AGENTS.md (root)

Read this first, then load only what the task needs.

## Load order

1. `org/engineering-principles.md`
2. `org/security-and-privacy.md`
3. `org/definition-of-done.md`
4. Your team file: `platforms/<ios|android|bff|qa>/AGENTS.md`
5. The feature folder: `features/<feature>/` (spec, contract, acceptance, analytics, edge cases)
6. Relevant ADRs in `decisions/`

## Working rules

- The feature folder is the source of truth. If code and context disagree, stop and flag it. Do not guess.
- The OpenAPI contract is law for BFF and both mobile apps. Never change it without a contract PR and BFF + iOS + Android lead review.
- Ask when a requirement is ambiguous. Do not invent behaviour.
- Never include customer data, secrets, tokens or internal hostnames in code, tests, logs or prompts.
- Verify before finishing: run the build, tests and linters named in your team file, and report the results.
- If you learn something durable (edge case, constraint, decision), propose a context update in the same PR.
