# Courses Checker hardening implementation

## Implemented in this checkpoint

- Replaced the hard-coded administrator credential check with `ADMIN_USERNAME` and a bcrypt `ADMIN_PASSWORD_HASH` environment setting. Successful login rotates the session by clearing its previous contents.
- Restricted diagnostic routes and Gemini test endpoints to authenticated administrators. The payment bypass route now returns 404 outside `FLASK_ENV=development`.
- Removed the Artisan qualification exception that accepted D, D-, or E even when a course record specifies a higher minimum mean grade. The configured requirement now controls the result.
- Removed M-Pesa access-token, request-payload, provider-response-body/header, and phone-number logging from the STK request path.
- Hardened successful M-Pesa callback processing: it requires a transaction reference, a known pending payment, a receipt, a matching amount, an unused receipt, and an atomic not-yet-confirmed update. Duplicate callbacks no longer start processing again.
- Added example administrator environment variable names and bcrypt hash generation guidance to `.env.example`.

## Deployment action required

Before the next deployment, set `ADMIN_USERNAME` and `ADMIN_PASSWORD_HASH` in the hosting environment. Generate a bcrypt hash locally with the command documented in `.env.example`; do not put the plain-text password in a repository file. Without both settings, administrator login intentionally fails closed. Confirm the new credentials in the deployed environment before relying on admin tools.

## Not verified in this environment

- The MongoDB connection is unavailable in the local environment, so callback queries, payment retries, result generation, and database-backed flows were not exercised against a live database.
- No Safaricom sandbox credentials or callback sender were used. Amount and replay checks were reviewed statically; they are not a substitute for a sandbox callback test.
- Callback authenticity is still dependent on Safaricom's callback delivery and the unguessable checkout reference. A shared callback token needs a coordinated deployment change to both the application and the STK callback URL before it can be required safely.
- Background result processing still uses process-local workers. It can be lost during a process restart; moving it to a durable queue requires a separate architecture and deployment change.
- Broader PII logging remains in legacy admin/support/manual-activation code paths. This checkpoint removes sensitive M-Pesa request logging but does not claim a complete logging/privacy audit.
- AI answer accuracy, catalog freshness, PWA installation/offline behaviour, and mobile performance require source/data or real-device verification beyond this checkpoint.

## Checks run

- `python -m py_compile app.py` — passed (syntax check; the Flask app was not imported).
- Isolated Artisan threshold harness — passed four assertions covering below-threshold and meets-threshold grades.
- Isolated M-Pesa callback harness — passed success, repeated-callback, and amount-mismatch scenarios.
- `git diff --check` — passed.
- No project Python test files were found. No database-connected integration tests were run.

## Follow-up work recommended

1. Run M-Pesa sandbox tests for success, rejection, amount mismatch, repeated callback, and callback after timeout.
2. Add a durable queue/outbox for payment-confirmed course processing and email delivery, with retry and idempotency keys.
3. Review every admin and support route for consistent authorization, CSRF protection, and audit trails.
4. Remove or redact personal identifiers from legacy logs and add retention limits.
5. Validate every course requirement against a dated authoritative source and add a review date/source field to the admin data workflow.
6. Add regression tests for each category's minimum-grade and subject rules, payment state transitions, and callback replay handling.
7. Run mobile browser, PWA/offline, accessibility, and performance checks on the deployed staging environment.
