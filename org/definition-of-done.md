---
owner: eng-managers
last_reviewed: 2026-12-20
---
# Definition of Done

A change is done when all of these are true:

- [ ] Matches the feature folder (spec, contract, acceptance criteria).
- [ ] Every `@AC-nnn` it touches has an automated test that references the tag.
- [ ] Build, unit tests and linters pass locally and in CI.
- [ ] Accessibility checked: labels, dynamic type / font scaling, contrast, screen reader flow.
- [ ] Analytics events match `analytics.md`.
- [ ] Error, empty, loading and offline states handled.
- [ ] No sensitive data in logs, fixtures or analytics.
- [ ] Feature flag in place where required.
- [ ] Context updated if anything new was learned (edge case, constraint, decision).
- [ ] Reviewer confirmed behaviour parity with the other platform (for mobile features).
