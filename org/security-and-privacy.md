---
owner: architects
last_reviewed: 2026-12-20
---
# Security and privacy (applies to humans and AI agents)

Align this file with your bank's actual policies. Link to them instead of copying.

## Never
- Put customer data, PII, account numbers, tokens, keys or internal hostnames into code, tests, fixtures, logs, prompts or this repo.
- Log request or response bodies that may contain personal or financial data.
- Store secrets or tokens in UserDefaults, SharedPreferences, plain files or source.
- Disable TLS validation or certificate pinning, even for debugging.
- Add a third-party dependency without the approved review process.

## Always
- Use synthetic test data. Mark fixtures clearly as synthetic.
- Use the platform secure store: Keychain / Secure Enclave on iOS, Keystore on Android.
- Validate input on the BFF. Never trust the client.
- Mask sensitive values in UI, logs and analytics.
- Treat AI-generated code as untrusted until reviewed and tested.

## Escalate to security review
Authentication or session changes, cryptography, new data collection, new third-party SDKs, anything touching payments or account access.
