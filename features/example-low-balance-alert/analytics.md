---
last_reviewed: 2026-12-20
---
# Analytics events (EXAMPLE, synthetic)

Same names and properties on iOS and Android. No PII, no balances, no account numbers in any property.

| Event | Trigger | Properties | Platforms |
|---|---|---|---|
| `low_balance_alert_viewed` | Settings screen shown | `source` (settings, deeplink) | iOS, Android |
| `low_balance_alert_saved` | Save succeeds | `threshold_bucket` (under_100, 100_500, over_500) | iOS, Android |
| `low_balance_alert_save_failed` | Save fails | `reason` (validation, offline, server) | iOS, Android |
| `low_balance_alert_disabled` | Alert turned off | none | iOS, Android |
| `low_balance_notification_opened` | Customer taps the push | none | iOS, Android |

Note: the threshold is bucketed so the exact amount is never sent to analytics.
