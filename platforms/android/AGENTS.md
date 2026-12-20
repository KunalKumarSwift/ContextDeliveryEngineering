---
owner: android-leads
last_reviewed: 2026-12-20
---
# Android team context

Fill the bracketed items with your real values. Keep this file under about 150 lines.

## Stack
- Kotlin [version], Jetpack Compose [and/or Views, state where each is used]
- DI: [Hilt or other]
- Build: Gradle with version catalog
- minSdk: [value]

## Architecture
- [Describe modules, api/impl split and where features live.]
- Features depend on interfaces, not concrete providers.
- No business logic in composables. Put it in ViewModels or use cases.

## Conventions
- [Naming, file size limits, visibility defaults. Prefer `internal`.]
- Networking goes through the generated or shared API client built from the OpenAPI contract.

## Security
- Tokens and secrets: Android Keystore / encrypted storage only. Follow `org/security-and-privacy.md`.
- No logging of request or response bodies.

## Commands
- Build: `[command]`
- Unit tests: `[command]`
- Lint: `[command]`
- UI tests: `[command]`

## Never
- Edit generated API client code by hand.
- Add dependencies without approval.
- Skip content descriptions on interactive elements.

## Done means
See `org/definition-of-done.md`, plus: unit tests for new logic and a UI test for each user-visible `@AC` tag.
