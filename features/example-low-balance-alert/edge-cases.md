---
last_reviewed: 2026-12-20
---
# Edge cases and learnings (EXAMPLE, synthetic)

Add to this file whenever build or QA finds something new. Link each item to the `@AC` tag that covers it.

| ID | Situation | Expected behaviour | Covered by |
|---|---|---|---|
| EC-001 | No network when saving | Offline message, keep the entered value, allow retry | @AC-010 |
| EC-002 | Device notifications off | Save the setting and explain how to enable notifications | @AC-009 |
| EC-003 | Balance exactly equals the threshold | Not below, so no notification | |
| EC-004 | Balance drops below, recovers, drops again quickly | Re-arm only after the balance reaches or exceeds the threshold | @AC-007 |
| EC-005 | Two debits in a short window both cross the threshold | Only one notification | @AC-006 |
| EC-006 | Threshold entered with more than two decimals | Reject or round per contract: contract uses integer cents, so the app converts and rejects extra precision | |
| EC-007 | Large text and screen reader | Threshold field, toggle and confirmation are labelled and usable | |
| EC-008 | Locale uses comma as decimal separator | App parses by locale and always sends integer cents | |
| EC-009 | Account closed after the alert was set | Alert is removed; GET returns 404 | |
| EC-010 | Session expires on the settings screen | Re-authenticate, then return to the screen with the value kept | |

## Learnings log

- 2026-12-20: Example only. In a real feature, record discoveries here, for instance "QA found duplicate notifications when two debits post together; fixed in BFF, now EC-005 with @AC-006".

## Gaps to close (for the training lab)

EC-003, EC-006, EC-007, EC-008, EC-009 and EC-010 have no `@AC` scenario yet. In training, ask participants to add scenarios for them. This is what the traceability check is for.
