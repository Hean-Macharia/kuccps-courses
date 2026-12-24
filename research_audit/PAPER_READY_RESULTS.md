# Paper-Ready Results: Courses Checker Case Study

**Drafting status:** concise, source-based findings for a descriptive case study. Do not treat as final empirical evaluation. Investigation date: 12 December 2026.

## Findings supported by evidence

Source inspection identified Courses Checker as a Flask and Jinja web application using MongoDB through PyMongo. It implements six Kenyan KCSE programme pathways: degree, diploma, certificate, artisan, KMTC, and TTC. The category submission routes collect pathway-specific academic fields and pass students through details and payment pages. Degree submissions include user-provided cluster values; the inspected degree eligibility helper compares these values with programme cut-offs and does not itself calculate weighted cluster points.

The source implements grade, subject and programme-threshold comparisons. Diploma, certificate, KMTC and TTC use a common mean-grade/subject eligibility helper; Artisan has a separate helper. In isolated synthetic testing of the exact helper functions, 60 designed cases resulted in one mismatch after an Artisan boundary case was evaluated against its synthetic course minimum. A course fixture requiring C- was marked eligible for a candidate with E because the Artisan helper’s D/D-/E allowance bypasses the configured minimum. This finding is limited to source behavior and synthetic data; it is not a measure of operational accuracy.

Source tracing found Safaricom Daraja STK Push code, an asynchronous callback path, background course matching, a result-retrieval route using an M-Pesa receipt and KCSE index number, ReportLab PDF generation, and Brevo transactional email code. These are implemented modules, not independently verified live integrations. The local database connection failed before any query; local Daraja and Brevo configuration was absent. No production payment, email, or student record was accessed.

The public site presents the service as independent eligibility guidance and disclaims guaranteed placement. Publicly indexed category/news text includes specific requirement and cluster assertions without verified catalogue provenance, and indexed chatbot text directs users to an official portal despite current source prompt instructions to avoid that referral. Search snapshots can be stale, so the discrepancy requires live verification.

Static security review identified a hard-coded administrator credential check, unprotected diagnostic routes (including a handler returning student course records), no visible callback signature validation, sensitive fields in logs, and tracked generated artifacts that may contain personal data. This review did not attempt exploitation or confirm production exposure.

## Evidence not available

A MongoDB client could not be initialized due to a `ConfigurationError`, before the first query. Therefore, this investigation cannot report database document counts, payment statuses, category programme totals, unique student counts, data completeness, email delivery counts, or a reconciliation of reported payment totals. No production performance, uptime, callback latency, report generation or user outcome measurements were obtained.

The owner-provided figures of 5,400 payment attempts and 3,264 successful payments with results imply 60.44% and 39.56% by arithmetic. They are not independently verified, may not represent unique students, and must not be presented as study results. The separately described ~5,434-document screenshot remains unreconciled.

## Academic interpretation

These findings support a descriptive technical case study of an existing educational support system. They do not demonstrate improved academic performance, official admission, increased placement probability, or equivalence with KUCCPS decision outcomes. Any accuracy claim requires a dated official catalogue, independent case expectations and safe staging validation. Any usage/payment claim requires anonymized read-only aggregation and explicit definitions.

## Suggested citation of external context

Use official primary sources for cycle-specific requirements, including [KUCCPS placement information](https://kuccps.net/placem) and [KUCCPS FAQ on cluster points](https://ftp.kuccps.net/frequently-asked-questions). The app’s local catalogue should be described as its own stored catalogue unless provenance is established.
