---
owner: qa-leads
last_reviewed: 2026-12-20
---
# QA team context

Fill the bracketed items with your real values. Keep this file under about 150 lines.

## Principle
Tests are derived from `features/<feature>/acceptance.feature`, not from the implementation.

## Traceability
- Every scenario carries a tag like `@AC-001`.
- Every automated test references its tag in its name or metadata.
- A criterion with no test is a gap. CI reports it.

## Stack
- Mobile UI automation: [XCUITest / Espresso / Appium / other]
- API tests: [tool]
- Test data: synthetic only. See `org/security-and-privacy.md`.

## Coverage expectations per feature
- Happy path, every edge case in `edge-cases.md`, error and offline states.
- iOS and Android parity: the same scenario passes on both.
- Accessibility smoke checks.
- Analytics events fire as specified in `analytics.md`.

## Commands
- Run API tests: `[command]`
- Run iOS UI tests: `[command]`
- Run Android UI tests: `[command]`

## Never
- Write a test that only mirrors what the code currently does.
- Use real customer data or production credentials.

## Done means
See `org/definition-of-done.md`, plus: all `@AC` tags for the feature are covered and passing on both platforms.
