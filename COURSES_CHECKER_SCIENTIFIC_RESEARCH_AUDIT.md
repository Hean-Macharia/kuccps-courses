# Courses Checker: Complete Scientific Research and Technical Investigation

**Investigation date:** 12 December 2026  
**Project:** `C:\Users\ADMIN\Documents\kuccps-courses-main`  
**Branch / revision:** `frontend-midnight-blue` / `d25b28b` (working tree clean at inspection)  
**Public website:** [studentsplacement.co.ke](https://www.studentsplacement.co.ke/)  
**Research framing:** *A Descriptive Case Study of a Web-Based KCSE Programme Eligibility Support System in Kenya: Courses Checker.*

> **Scope and safety.** This was an investigation, not a redevelopment. No application, deployment, environment, session, or database records were modified. No payment, email, or student submission was initiated. Secret values and student-record values are intentionally omitted. Production database access failed before any query; accordingly, this report does not claim database-derived counts or data-quality findings.

## Executive summary

[VERIFIED BY SOURCE CODE] The inspected checkout is a Python/Flask application with Jinja templates, browser JavaScript/CSS, MongoDB access through PyMongo, and third-party integrations. Six programme pathways are implemented: degree, diploma, certificate, artisan, KMTC, and TTC. Degree input includes subject grades and submitted cluster values; the other five paths collect an overall grade and subject grades. Backend helpers compare grades with course requirements read from MongoDB. The degree helper compares user-submitted values with stored programme cut-offs; it does not derive weighted cluster points from KCSE grades.

[VERIFIED BY CONTROLLED TEST] Sixty in-memory synthetic helper cases were run (ten per pathway) against exact eligibility function bodies extracted from `app.py`, without importing the application or connecting to MongoDB. A separate boundary probe uncovered an Artisan rule defect: a synthetic course with minimum mean grade `C-` still accepts overall `E` because the helper unconditionally permits `D`, `D-`, and `E`. Reclassified against the synthetic course's stated minimum, the fixture result is 59/60 expected outcomes. This is a code-helper test, **not** an estimate of accuracy against the live catalogue or official placement decisions.

[OBSERVED ON PUBLIC WEBSITE] The homepage describes independent eligibility guidance and disclaims guaranteed placement. Indexed `/degree` and `/news` pages contain extensive repeated SEO text with specific course names, grades, and cut-off claims not independently validated here. The indexed `/chat` page includes instructions to use the official portal, conflicting with source prompt instructions that prohibit portal referrals; indexed snapshots may be stale and should be rechecked in a live browser.

[NOT VERIFIED] The local `.env` contains a MongoDB URI, but the read-only PyMongo handshake failed during client setup with `ConfigurationError`, before `ping` or any query. Database names and collections below are therefore source-derived, not runtime-verified. Counts, schemas, indexes, payment statuses, programme totals, delivery metrics, and the reported 5,434-document discrepancy could not be independently established.

[OWNER-PROVIDED INFORMATION] The owner previously stated 5,400 payment attempts and 3,264 successful payments with results; a separate MongoDB Compass screenshot was described as showing about 5,434 documents. Arithmetic on the first two figures gives 60.44% and 39.56%; neither input has been verified. Payment documents are not necessarily unique students.

[VERIFIED BY SOURCE CODE] Safaricom Daraja STK Push code exists, but local Daraja credential values were absent, so no payment integration test was possible. Local config-presence checks showed Gemini, OpenRouter and SerpAPI configured; Brevo and Cloudinary values absent. Configuration presence does not prove provider health.

[VERIFIED BY SOURCE CODE] Main security findings include a hard-coded administrator credential comparison, publicly routed diagnostic/debug handlers with potential data disclosure, a payment callback with no visible request-signature validation, logs containing credential/token prefixes and personal/payment payload fields, and tracked generated artifacts/uploads that may contain personal information. No exploit was attempted.

## Method and evidence labels

Inspected Git metadata, source modules, Jinja templates, static assets, dependency and deployment manifests. Read public pages without submitting forms. Checked local environment configuration presence without printing values. Attempted a bounded, read-only MongoDB connection; it failed before any query. Exercised only pure grade functions with synthetic fixtures via AST extraction.

- **[VERIFIED BY SOURCE CODE]** Found in source/configuration; not proof of successful runtime execution.
- **[VERIFIED BY DATABASE]** Supported by a successful read-only query. None obtained.
- **[VERIFIED BY CONTROLLED TEST]** Executed in isolated, non-production fixtures.
- **[OBSERVED ON PUBLIC WEBSITE]** Found in a public index snapshot; may be stale.
- **[OWNER-PROVIDED INFORMATION]** Supplied by owner, not independently validated.
- **[NOT VERIFIED]** Adequate evidence unavailable.
- **[REQUIRES FURTHER INVESTIGATION]** Evidence/access required to resolve.

## System overview and architecture

[VERIFIED BY SOURCE CODE] This is a server-rendered Flask/Jinja site. `app.py` is the primary module and contains routes, session management, Mongo access, eligibility checks, payment, result, chatbot, admin, PWA and SEO logic. `templates/` contains public, category, payment, result, guide and admin pages. `static/` contains CSS, JavaScript, icons, image/video assets, manifest and service worker. No separate React/Vite app or tracked `package.json` was found. PyMongo access is implemented in both `app.py` and `courses.py`; importing either initializes database connections and may create indexes.

[VERIFIED BY SOURCE CODE] The checkout had 188 tracked files and deployment artifacts for Docker, Procfile, Render, Fly.io, Koyeb and Gunicorn. The currently active production provider/domain mapping was not established.

```mermaid
flowchart LR
  Browser[Student browser / Jinja UI] --> Flask[Flask app.py]
  Browser <--> PWA[Service worker + browser cache]
  Flask <--> Session[Flask server-side session]
  Flask <--> Mongo[(MongoDB via PyMongo)]
  Flask -->|OAuth + STK push| Daraja[Safaricom Daraja]
  Daraja -->|callback POST| Flask
  Flask --> Pool[ThreadPoolExecutor / daemon threads]
  Pool --> Mongo
  Pool --> PDF[ReportLab PDF buffer]
  Pool --> Brevo[Brevo transactional email]
  Flask --> Gemini[Google Gemini]
  Flask --> OpenRouter[OpenRouter]
  Flask --> SerpAPI[SerpAPI search]
  Flask --> Cloudinary[Payment screenshot storage]
```

Provider lines indicate source integrations only. Mongo did not connect during this investigation; no provider API was called.

## Student workflow and six pathways

[VERIFIED BY SOURCE CODE] Category pages render Jinja forms. Submission handlers map known subjects to codes, store grade/flow data in session, then redirect to `/enter-details/<flow>`. Details validation checks email and KCSE index number format, checks prior paid category, stores grades before payment when DB is available, upserts a pending payment record, and routes to `/payment/<flow>`. The payment form calls `initiate_stk_push`; on successful initiation it supplies a payment-wait URL. `/mpesa/callback` acknowledges and starts a daemon worker; a success callback updates payment state and schedules course matching. The payment-wait page polls readiness/status endpoints; result access is checked at `/results/<flow>`.

| Pathway | Submitted fields | Rule/data path | Source references |
|---|---|---|---|
| Degree | Subject grades; `cl1`–`cl20` parsed as floats; no overall grade persisted by submit handler | Subject requirements plus submitted cluster vs stored `cut_off_points`; engine enumerates `cluster_1`–`cluster_18` | `app.py:538–604`, `5760–5786`, `2964–2984`, `3600–3640` |
| Diploma | `overall` plus recognized subject grades | Mean grade + subject requirements | `app.py:5838–5860`, `2986–3004`, `3644–3665` |
| Certificate | `overall` plus subject grades | Delegates to diploma eligibility helper | `app.py:5865–5887`, `3006–3008`, `3709–3747` |
| Artisan | `overall` plus subject grades | Artisan-specific mean/subject helper; boundary issue below | `app.py:5892–5945`, `3010–3032`, `3752–3800` |
| KMTC | `overall` plus subject grades | Diploma helper applied to `kmtc_courses` | `app.py:5951–5973`, `3670–3704` |
| TTC | `overall` plus subject grades | Diploma helper applied to `Teachers.ttc` | `app.py:5791–5819`, `2769–2792` |

[VERIFIED BY SOURCE CODE] Subject codes include Mathematics, English, Kiswahili, Kenya Sign Language, sciences, humanities, technical/applied subjects and languages. The grade scale is `A=12`, `A-=11`, `B+=10`, `B=9`, `B-=8`, `C+=7`, `C=6`, `C-=5`, `D+=4`, `D=3`, `D-=2`, `E=1` (`app.py:538–583`).

### Cluster points

[VERIFIED BY SOURCE CODE] The degree form submits cluster values; backend code parses those fields then compares a supplied value for the course’s cluster against a stored cut-off. It does not calculate a weighted cluster score. The form handler accepts 20 possible `clN` values while the degree engine defines/queries 18 cluster identifiers. The public home includes approximate-calculation wording, but that does not establish that weighted cluster calculation exists. Official [KUCCPS FAQs](https://ftp.kuccps.net/frequently-asked-questions) distinguish weighted cluster points from programme cut-off points.

### Student workflow diagram

```mermaid
flowchart TD
 A[Visit website] --> B[Choose one of six pathways]
 B --> C[Enter grades; Degree also enters cluster values]
 C --> D[POST category grade endpoint]
 D --> E[Session stores academic input]
 E --> F[Enter email and KCSE index]
 F --> G[Validate and check prior paid category]
 G --> H[Persist grades and pending payment if DB is connected]
 H --> I[Payment page and STK Push]
 I --> J[Payment-wait page polls status]
 J --> K[Daraja callback updates payment]
 K --> L[Background matching]
 L --> M[Results route verifies access and renders courses]
 L --> N[PDF/email path, where configured]
```

[NOT VERIFIED] Complete workflow, redirection timing, recovery after worker restart and email delivery were not exercised. Background results status is held in process-local maps and thread/executor work (`app.py:1078–1184`, `1206–1238`, `11431–11459`), not a demonstrated durable distributed queue.

## Database summary

[VERIFIED BY SOURCE CODE] `app.py` maps Mongo databases `Degree`, `user_data`, `diploma`, `kmtc`, `certificate`, `artisan`, `Teachers` (`app.py:663–700`). It references `user_courses`, `user_payments`, `user_baskets`, `admin_activations`, `payment_issues`, `news_articles`, `user_grades`, and conditionally `user_notifications`. `config.py` lists another set of database names that do not match this mapping and should be reconciled.

[NOT VERIFIED] No live database names, collection list, document counts, indexes, schemas or duplicate stats were obtained. `app.py` and `courses.py` initialize connections and manage indexes on import; importing them was avoided. Full source map and aggregate query plan are in `research_audit/DATABASE_ANALYSIS.md`.

## Eligibility engine and controlled testing

[VERIFIED BY SOURCE CODE] `parse_grade` accepts mapped grades (including a slash grade, taking the first recognized grade). `meets_requirement` checks required subject fields and treats slash-separated subject keys as alternatives. Degree requires all configured subject rules and compares submitted points when course cluster and cut-off are truthy. Diploma/certificate/KMTC/TTC check overall grade and subject requirements. Missing required subjects fail; missing/zero cluster metadata skips that cluster comparison.

[VERIFIED BY CONTROLLED TEST] Sixty synthetic tests cover exact boundaries, above/below values, missing subjects, subject alternatives, invalid requirements and empty requirement behavior. A synthetic Artisan record requiring `C-` and candidate `E` returns qualified because the special Artisan allow-list bypasses the configured minimum (`app.py:3010–3023`). See `ELIGIBILITY_TEST_REPORT.md`; this is an isolated code test, not real-course accuracy.

[NOT VERIFIED] Current requirements, catalogue freshness, source/provenance, missing data and agreement with 2026/27 official programme values could not be assessed. The local official-source knowledge corpus has 69 lines, but the expected `knowledge/course_catalog.jsonl` is absent and neither file proves the operational Mongo catalogue.

## Payments, results and email

[VERIFIED BY SOURCE CODE] `initiate_stk_push` normalizes common Kenyan phone formats, obtains Daraja OAuth and posts STK Push through a production Safaricom API host (`app.py:4815–4855`, `4945–5050`). Successful initiation is not payment confirmation. The callback returns an acknowledgement then processes callback JSON in a daemon thread; on success, it updates payment by transaction reference and schedules matching (`app.py:7203–7295`). No visible callback request signature/authentication check or robust idempotency guard is present in this path. The transaction-reference index is not defined as unique in source.

[VERIFIED BY SOURCE CODE] `_run_course_job` stores course arrays in a process-local status map; the comment/path says results are not saved to Mongo there. `show_results` uses memory first and otherwise regenerates from saved grades/session. Worker restarts may lose in-memory result state. Other paths call `save_user_courses`, so persistence behavior is path-dependent (`app.py:7388–7596`; `courses.py`).

[VERIFIED BY SOURCE CODE] `pdf_generator.py` uses ReportLab to create PDF buffers; `email_service.py` uses Brevo transactional email code and defines queue/worker helpers. Code presence does not establish successful PDF creation, provider acceptance, delivery or open. Local Brevo credential presence was false; no email was sent.

[OWNER-PROVIDED INFORMATION] 5,400 attempts / 3,264 successful payments with results were supplied previously. Arithmetic: 60.44% / 39.56%; counts not verified and not unique-student counts. Approximately 5,434 Compass records is a separate owner-described count, 34 above the stated 5,400; filters/date/collection definition are unknown. No actual status distribution, receipt counts, amount/date/category rollups, PDF/email telemetry or repeat retrieval count was obtained.

## Result retrieval, basket, support and admin

[VERIFIED BY SOURCE CODE] `/verify-payment` checks M-Pesa receipt + KCSE index against confirmed payment records, restores session and redirects to results if grades exist; otherwise it routes back to grade entry without charging again (`app.py:7654–7750`). This is not a conventional password-protected student account. Result routes also accept session payment flags and manual activation.

[VERIFIED BY SOURCE CODE] `basket.py` keeps per-level course selections in session and syncs `user_baskets` when DB is available; add/remove/get/clear operations use email, index and level. `courses.py` exposes course save/retrieve/delete functions. Cross-device retrieval was not tested.

[VERIFIED BY SOURCE CODE] Payment issue reports store email/index/receipt/status and optional Cloudinary screenshot metadata (`app.py:1384–1444`, `cloudinary_config.py`). Cloudinary configuration was absent locally. Admin routes cover payments, users, activations, issues, news, AI stats/cache, missing-course support and system status. Session authorization was not functionally tested.

## AI assistant

[VERIFIED BY SOURCE CODE] `/api/chat` accepts JSON messages up to 2,000 characters. Helpers combine local lexical retrieval (`kuccps_knowledge.py`), OpenRouter, Gemini, SerpAPI for time-sensitive questions and curated fallback responses (`app.py:120–205`, `3071–3440`, `6681–6716`). The local retriever ranks token overlap with a BM25-like formula; there is no evidence of fine-tuning/training. It expects a course catalogue snapshot file that is missing locally. Gemini/OpenRouter/SerpAPI key presence flags were true but no user content was sent; quality, freshness, factuality and latency were not tested.

[OBSERVED ON PUBLIC WEBSITE] Indexed `/chat` content makes claims about grades, fees and course thresholds and directs users to the official portal. Source system prompts prohibit such portal directions and unsupported claims. Public copy, model prompt and actual response behavior need a controlled comparison; a prompt instruction alone is not proof of accuracy.

## Website, PWA, SEO and deployment

[OBSERVED ON PUBLIC WEBSITE] The homepage exposes category entry points, guidance language and a placement disclaimer. Indexed `/degree` and `/news` snapshots contain keyword-dense repeated text with specific admission assertions lacking visible source/version context. Public `/guides`, `/robots.txt` and `/sitemap.xml` could not be read with the inspection tool, so live response content and status are unverified.

[VERIFIED BY SOURCE CODE] Manifest, service worker, PWA JS, offline storage and offline template exist. The worker caches a public shell and selected assets, uses network-first caching for visited public HTML, stale-while-revalidate for static files and excludes non-GET and private/transactional patterns. `/api/offline/courses/<flow>` returns a prompt/empty list rather than a full catalogue (`app.py:9423–9505`). Offline application shell code exists; install/offline device behavior is not verified.

[VERIFIED BY SOURCE CODE] Robots and sitemap handlers exist (`app.py:2835–2849`, `3902–4047`) and after-request code assigns crawler/no-store headers to various private paths (`9998–10065`). Route duplication across modules exists; exact registered-rule precedence was not runtime-inspected. Session config in `app.py` sets filesystem sessions, 30-minute lifetime and `SESSION_COOKIE_SECURE=False`; `config.py` sets secure cookies in separate classes, so active deployment settings need confirmation.

## Security and privacy summary

See `research_audit/SECURITY_AUDIT.md` for detailed severity and evidence. Critical/high priority static findings:

- Hard-coded administrator credential comparison (`app.py:8713–8728`; literal withheld).
- Public diagnostic routes, including session/debug or key/provider diagnostics; `/debug/user-courses` appears to return student record content without a visible handler auth check (verify precise route mapping before deployment decision).
- Callback trusts JSON fields without visible request signature/authentication validation.
- Logs print credential/token prefixes, payment payload, phone/index and receipt details.
- Tracked generated PDF and payment-upload artifacts may contain PII; contents were not opened.
- CSRF protection is not visibly enabled globally; state-changing admin routes rely on session checks. Verify individual templates and middleware.
- `SESSION_COOKIE_SECURE=False` in app startup configuration may allow insecure cookie transport if not overridden.
- Receipt/index retrieval and unsigned/public screenshot behavior need access, rate-limit and retention review.

## Operational performance

[NOT VERIFIED] No production LCP/INP, request latency, callback duration, matching duration, PDF time, provider delivery, error rate, uptime or DB availability metrics were obtained. No load test was done. Existing log strings and in-memory counters are not sufficient historical telemetry.

[VERIFIED BY SOURCE CODE] Background jobs and their status use threads, executor and process-local dictionaries. This creates recovery, retry, idempotency and multi-worker consistency concerns; their real-world failure rate is unknown.

## Research questions

| Research question | Evidence and method | Finding | Limitation |
|---|---|---|---|
| RQ1: How does the app support eligible-course identification? | Source trace and isolated synthetic helper cases | Checks grade/subject requirements and user-submitted cluster points against catalogue cut-offs | Catalogue and official agreement unverified; degree weighted cluster points are not calculated by helper |
| RQ2: What do records reveal about use/payments? | Read-only DB attempt; owner figures | No database-backed findings; owner’s 5,400/3,264 are provisional | URI configuration rejected before query; no records inspected |
| RQ3: What processes support submission/payment/results/retrieval? | Static route/function trace | Flask sessions, Daraja code, callback, background job, PDF/email modules, receipt/index retrieval | Runtime integrations and result delivery untested |
| RQ4: What technical/operational limitations exist? | Static review, public snapshots, isolated tests | Artisan threshold defect, non-durable process state, security issues, data/source-content discrepancies, DB access blocker | Static review cannot measure incidents, exploitability or impact |

## Research methodology recommendation

Use a descriptive case study with source inspection, anonymized read-only database aggregation, controlled test cases against an isolated staging snapshot, and public interface observation. Do not call software development methods the scientific research design. Do not claim interviews, surveys, experiments, improved student outcomes, admission success or placement impact without evidence.

For reproducibility, record Git revision, observation date, database snapshot/cycle, query definitions, source provenance, test harness and exclusions. Avoid exporting identifiers; aggregate before export and suppress small cells. Obtain institutional ethics approval and data-controller authorization before student-record research, especially for minors. Apply data minimization, access control, retention limits and applicable Kenyan privacy requirements.

## Further evidence required

1. Fix Mongo URI privately and use a read-only account; obtain aggregate-only collection, payment, grade, catalogue, basket and delivery counts.
2. Identify whether the permitted database is staging or production and freeze a dated snapshot.
3. Obtain official programme requirements/cycle versions and compare catalog records.
4. Run 60 real-programme comparisons in isolated staging, independently deriving expected outcomes.
5. Obtain Daraja and Brevo event logs to distinguish initiated, confirmed, accepted, delivered and opened states.
6. Test actual session flags, registered route map, PWA, responsive behavior, accessibility and deployment health in approved staging.
7. Privately review generated PDF/upload artifacts and repository history before sharing the repository.

## Supporting files

- [Database analysis](research_audit/DATABASE_ANALYSIS.md)
- [System architecture](research_audit/SYSTEM_ARCHITECTURE.md)
- [Eligibility test report](research_audit/ELIGIBILITY_TEST_REPORT.md)
- [Security audit](research_audit/SECURITY_AUDIT.md)
- [Research evidence matrix](research_audit/RESEARCH_EVIDENCE_MATRIX.md)
- [Paper-ready results](research_audit/PAPER_READY_RESULTS.md)
- [Research audit summary](research_audit/RESEARCH_AUDIT_SUMMARY.md)

