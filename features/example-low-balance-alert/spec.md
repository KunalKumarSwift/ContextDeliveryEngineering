---
feature: example-low-balance-alert
status: ready
owner_product: Example Product Owner
owner_tech: Example Tech Lead
last_reviewed: 2026-12-20
---
# Low balance alert (EXAMPLE, fully synthetic)

This folder is a training example. All names, numbers and rules are invented. Copy `features/_template` for real work.

## Problem and goal
Customers are surprised by low balances and overdraft fees. Let a customer set a threshold on a chequing account and get a push notification when the available balance falls below it.

Success: fewer overdraft fees for customers who enable alerts, and at least 20% of active users enabling an alert within 90 days of launch (target to confirm with product).

## Scope
In scope:
- Set, change and remove one threshold per chequing account
- Push notification when available balance drops below the threshold
- Settings screen in the mobile app, same behaviour on iOS and Android

Out of scope:
- Email or SMS alerts
- Alerts for credit cards or savings accounts
- Automatic transfers to cover a low balance

## User flows
1. Customer opens Account settings, then Low balance alert.
2. Customer turns the alert on and enters a threshold in dollars.
3. App saves the setting through the BFF and shows a confirmation.
4. When the available balance falls below the threshold, the customer receives one push notification.
5. Customer can change the threshold or turn the alert off at any time.

## Business rules
- BR-001: Threshold must be between 1.00 and 100000.00 dollars, in whole cents.
- BR-002: One alert per chequing account. Setting a new threshold replaces the old one.
- BR-003: A notification is sent once when the balance crosses below the threshold. It is not sent again until the balance has risen back to or above the threshold and then crosses below it again.
- BR-004: The notification never shows the balance or account number. It says only that the balance is below the customer's chosen threshold, with the account nickname.
- BR-005: If push permission is off at the device level, the app explains how to enable it and still saves the setting.

## Platform notes
- iOS: Use the system notification permission flow. Currency input follows the device locale but sends cents as an integer.
- Android: Same behaviour. Handle the notification permission prompt on Android 13 and above.
- BFF: Validates the threshold, stores the setting, and exposes it through the contract. The downstream balance service triggers the notification event. The BFF never returns the balance in the alert endpoints.

## Dependencies and flags
- Feature flag: `low_balance_alert_enabled`
- Downstream services: accounts service (balances), notification service (push)

## Open questions
- None remaining. All questions were closed before status moved to ready.
