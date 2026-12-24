# Database Analysis — Courses Checker

**Investigation date:** 12 December 2026. **Status:** production database evidence unavailable.

## Connection outcome and safeguards

[VERIFIED BY SOURCE CODE] The local `.env` contains a non-empty MongoDB URI; the value is not reproduced. PyMongo clients are constructed in `app.py` and `courses.py`. Importing these modules was avoided because initialization connects and creates or drops indexes.

[NOT VERIFIED] A separate bounded PyMongo connection failed during client setup with `ConfigurationError`, before `ping` completed. No database listing or document query ran. The driver rejected the configured URI/client configuration; the secret-bearing URI and detailed exception text are withheld. Fix the URI privately or provide an approved read-only staging URI. Do not paste credentials into the audit.

| Item | Outcome | Evidence |
|---|---|---|
| Mongo URI configured | Present, value withheld | Local environment presence check |
| Client handshake | Failed with `ConfigurationError` | Direct bounded read-only attempt |
| Database names | Source-derived only | `app.py:663–700` |
| Collections/schema/counts/indexes | Not queried | Not verified |
| Any data write | None | Script invoked only connection/ping; failed before query |

## Source-derived database/collection map

The `app.py` mapping differs from database names listed separately in `config.py` (`courses_2`, `dp_courses`, `cert_courses`, `art_courses`). Confirm which configuration is active in deployment.

| Database | Source-referenced collection(s) | Purpose inferred from code | Verified live? |
|---|---|---|---|
| `Degree` | `cluster_1`–`cluster_18` | Degree course data by cluster | No |
| `diploma` | Subject-area collection list `DIPLOMA_COLLECTIONS` | Diploma catalogue | No |
| `certificate` | `CERTIFICATE_COLLECTIONS` | Certificate catalogue | No |
| `artisan` | `ARTISAN_COLLECTIONS` | Artisan catalogue | No |
| `kmtc` | `kmtc_courses` | KMTC catalogue | No |
| `Teachers` | `ttc` | TTC catalogue | No |
| `user_data` | `user_courses` | Stored courses / course results | No |
| `user_data` | `user_payments` | Pending/confirmed payments | No |
| `user_data` | `user_baskets` | Saved course selections | No |
| `user_data` | `user_grades` | Pre-payment/recovery grade data | No |
| `user_data` | `admin_activations` | Manual activation | No |
| `user_data` | `payment_issues` | Support/payment issue submissions | No |
| `user_data` | `news_articles` | News publishing | No |
| `user_data` | `user_notifications` (conditional) | Notifications | No |

Evidence: category mappings in `app.py:606–630`; app databases and collections in `663–1000`; news at `2690–2727`; grade persistence at `3035–3070`; notification references around `10259–10292`; `courses.py:24–60`. Preliminary names supplied in the request such as `cached_answers` and `user_activations_tracking` were not independently confirmed as active collections by this source trace.

## Application-level relationships and indexes

Source code joins records using combinations of `email`, `index_number`, `level`, transaction reference and course/basket fields. MongoDB does not enforce relational foreign keys. Payment/grade/course/basket associations are application-level joins.

Source initializer attempts indexes on `(email,index_number,level)` for payments/courses, transaction reference, confirmation status, basket index/email/created date, activation fields and payment issue status/index/date/email. The `courses.py` initializer separately creates a differently named unique index for `user_courses`. These are source declarations only; deployed index definitions are unknown.

Programme query projections include `_id`, programme/course name/code, institution, minimum grade, minimum subject requirements, cut-off points, cluster and duration (`app.py:1230–1240`). No ODM schema or consistent server-side document validator was identified.

## Requested statistics not available

No document counts, payment status distribution, duplicate references, unique-student count, receipt completeness, amount/date/category trends, category programme totals, incomplete requirements, basket usage, course/result link counts, PDF counts, Brevo acceptance/delivery, or repeat retrieval count could be computed.

### Owner-provided figures (not verified)

[OWNER-PROVIDED INFORMATION] Previously supplied: 5,400 payment attempts and 3,264 successful payments that received results. Arithmetic only:

- 3,264 ÷ 5,400 = **60.44%**.
- 5,400 − 3,264 = **2,136** residual attempts, or **39.56%**.

These counts and their definition/window are not database-backed. They are not necessarily unique students. A separate screenshot was described as showing approximately 5,434 documents; this is 34 more than 5,400, but collection/filter/date/duplication explanations remain unknown.

## Safe aggregation plan after access is repaired

Use a least-privilege read-only account and a dated approved snapshot. Return only aggregate numbers:

1. Collection document counts and metadata.
2. Payment groups by status fields, callback flag, presence/absence of receipt/reference, level, amount; preserve missing/unknown buckets.
3. Duplicate transaction-reference counts using group/count, without returning reference values.
4. Month/year and min/max dates after checking BSON type/timezone variation.
5. Unique index/student totals computed inside Mongo, returning counts only.
6. Catalogue document counts by database/category and missing-field rates for requirement fields.
7. Grade/course/payment linkage counts, without exporting identifiers or sample documents.
8. Index metadata only; never create/drop indexes during the audit.

Record query text, date window, snapshot ID, definitions, and execution date. Suppress small group counts that might re-identify students. Never export raw personal records.

## Open data-quality questions

- Which database map is active: `app.py` or `config.py`?
- Does `save_user_payment` upsert by email/index/level, overwriting attempts, while callbacks update by transaction reference? If so, a document may represent latest state rather than an individual attempt.
- Is the transaction-reference index unique in the actual cluster?
- Does callback repetition cause safe idempotent behavior?
- Are course requirements complete and versioned by placement cycle?
- Does the runtime results path persist matching records? `_run_course_job` stores matches in process memory, while other code paths save via `courses.py`.
- What retention/access controls apply to screenshots, PDFs, payment/grade records?

No conclusion about live document volume, field completeness, uniqueness or course coverage is supportable until read-only database evidence is obtained.
