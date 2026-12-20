---
last_reviewed: 2026-12-20
---
# Edge cases and learnings

Add to this file whenever build or QA finds something new. Link each item to the `@AC` tag that covers it.

| ID | Situation | Expected behaviour | Covered by |
|---|---|---|---|
| EC-001 | No network | Show offline state, allow retry | @AC-003 |
| EC-002 | Session expires mid-flow | Re-authenticate and resume | |
| EC-003 | Very slow response | Show loading, time out clearly | |
| EC-004 | Large text / screen reader | Layout and flow still usable | |
