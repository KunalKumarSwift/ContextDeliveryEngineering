---
owner: ios-leads
last_reviewed: 2026-12-20
---
# iOS team context

Fill the bracketed items with your real values. Keep this file under about 150 lines.

## Stack
- Swift [version], Swift concurrency, SwiftUI / UIKit [state which, and where each is used]
- Dependency management: Swift Package Manager
- Minimum iOS: [version]

## Architecture
- [Describe modules, layering and where features live.]
- Features depend on protocols, not concrete providers.
- No business logic in views. Put it in view models or use cases.

## Conventions
- [Naming, file size limits, access control defaults.]
- Public API of a module is deliberate and small.
- Networking goes through the generated or shared API client built from the OpenAPI contract.

## Security
- Tokens and secrets: Keychain only. Follow `org/security-and-privacy.md`.
- No logging of request or response bodies.

## Commands
- Build: `[command]`
- Unit tests: `[command]`
- Lint: `[command]`
- UI tests: `[command]`

## Never
- Edit generated API client code by hand.
- Add dependencies without approval.
- Skip accessibility labels on interactive elements.

## Done means
See `org/definition-of-done.md`, plus: unit tests for new logic and a UI test for each user-visible `@AC` tag.
