---
owner: architects
last_reviewed: 2026-12-20
---
# Engineering principles

1. **Contract first.** BFF, iOS and Android agree the API contract before building.
2. **One behaviour, two platforms.** iOS and Android implement the same acceptance criteria. Platform-specific UI is fine; different business behaviour is not.
3. **Small, verifiable changes.** Prefer changes a reviewer can check in one sitting.
4. **Tests come from criteria.** Every acceptance criterion maps to at least one automated test.
5. **Explicit over implicit.** If a rule matters, it is written down here or in a feature folder.
6. **Fail safe.** On error, show a clear message and never expose internal details to the user.
7. **Feature flags** gate anything that is not ready for all users.
