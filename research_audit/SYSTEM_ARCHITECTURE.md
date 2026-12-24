# System Architecture — Courses Checker

**Investigation date:** 12 December 2026. Evidence is source/config inspection; no production database/provider test was performed.

## Components

| Component | Implementation | Evidence |
|---|---|---|
| Server | Python Flask; routes and business helpers concentrated in `app.py` | `app.py`, `requirements.txt` |
| UI | Server-rendered Jinja templates; no separate SPA/package manifest | `templates/`, `render_template` calls |
| Client assets | CSS, JS, icons, images, video, manifest and service worker | `static/` |
| Persistence | MongoDB through PyMongo in `app.py` and `courses.py` | `app.py:663–1020`, `courses.py` |
| Session | Flask/Flask-Session, filesystem type configured in primary module | `app.py:35–54` |
| Matching | Python grade/subject/cluster helper functions | `app.py:2933–3032`, `3600–3800` |
| Payments | Safaricom Daraja OAuth + STK Push + callback | `app.py:4815–5050`, `7203–7295` |
| Email/PDF | Brevo SDK and ReportLab buffer generation | `email_service.py`, `pdf_generator.py` |
| AI | OpenRouter, Google Gemini, SerpAPI, local lexical retrieval, curated fallback | `app.py:120–205`, `3071–3440`; `kuccps_knowledge.py` |
| Screenshot uploads | Cloudinary upload/delete helpers | `cloudinary_config.py` |
| PWA | Web manifest, service worker, install JS, offline-storage JS and offline page | `static/`, `/offline` route |
| Deployment | Dockerfile, Procfile, Render, Fly.io, Koyeb, Gunicorn configurations | repository root |

## Architecture diagram

```mermaid
flowchart LR
  Browser[Student mobile/desktop browser] --> Flask[Flask routes + Jinja]
  Browser <--> PWA[Service worker and local cache]
  Flask <--> Session[Flask session]
  Flask <--> DB[(MongoDB via PyMongo)]
  Flask -->|OAuth + STK request| Daraja[Safaricom Daraja]
  Daraja -->|callback POST| Flask
  Flask --> Pool[ThreadPoolExecutor and daemon threads]
  Pool --> DB
  Pool --> PDF[ReportLab PDF buffer]
  Pool --> Brevo[Brevo transactional email API]
  Flask --> Gemini[Google Gemini]
  Flask --> OR[OpenRouter]
  Flask --> Search[SerpAPI]
  Flask --> Cloud[Cloudinary]
```

External nodes represent code integrations; no live provider behavior was validated.

## Data flow: submission to results

```mermaid
sequenceDiagram
  actor Student
  participant Browser
  participant Flask
  participant Session
  participant DB as MongoDB
  participant MPesa as Daraja
  participant Worker as Background worker
  Student->>Browser: Select pathway and submit grades
  Browser->>Flask: POST grade endpoint
  Flask->>Session: Save grades and pathway state
  Flask-->>Browser: Redirect to enter-details
  Student->>Browser: Enter email + KCSE index number
  Browser->>Flask: POST details
  Flask->>Flask: Validate format and check existing payment
  Flask->>DB: Save grades/payment when DB available
  Flask-->>Browser: Redirect to payment page
  Browser->>Flask: POST phone number
  Flask->>MPesa: OAuth then STK Push
  MPesa-->>Student: Payment prompt (not tested)
  MPesa->>Flask: Callback
  Flask-->>MPesa: Acknowledge callback
  Flask->>DB: Update payment state from callback body
  Flask->>Worker: Submit course matching
  Worker->>DB: Read grades + course records
  Worker->>Worker: Compare grades/subjects and cluster threshold
  Browser->>Flask: Poll status/readiness
  Flask-->>Browser: Return result redirect when status permits
  Browser->>Flask: GET results route
  Flask-->>Browser: Render matched courses
  Worker->>PDF: Build PDF when email path executes
  Worker->>Brevo: Send report where configured
```

## Routes and user roles

Public routes include six pathway pages, category grade submissions, `/enter-details/<flow>`, `/payment/<flow>`, `/payment-wait/<flow>`, payment/readiness polling, `/results/<flow>`, `/verify-payment`, verified results, basket, guides, news, `/chat` and `/api/chat`. Administrator routes cover payment/support management, manual activations, users, news, AI stats/cache, recovery for missing courses and system status. Most admin handlers gate on `session['admin_logged_in']`; the login implementation uses a hard-coded credential comparison (details withheld in security report).

No conventional student password account flow was established. Students primarily use transient/server-side session and receipt plus index number to recover payment/results.

## Persistence model inferred from source

No ODM/schema layer was found. PyMongo operations create loose documents with fields including `email`, `index_number`, `level`, `grades`, `mean_grade`, `cluster_points`, `courses`, `payment_confirmed`, `transaction_ref`, `mpesa_receipt`, `callback_received`, dates, issue `status`, and Cloudinary metadata. These are source literals, not a verified runtime schema. See `DATABASE_ANALYSIS.md`.

## Background processing and reliability

`app.py` starts a daemon queue-consumer thread on module import and separately declares a `ThreadPoolExecutor` used by `process_courses_after_payment`. Matching status/course arrays are stored in in-process dictionaries. `_run_course_job` comments and implementation indicate no database save on that path; `show_results` uses process memory, then regenerates from stored grades/session. Such state is not durable or shared across workers by itself. `email_service.py` separately implements queue/worker functions. Deployment-specific worker startup and recovery were not tested.

## Local integration-configuration status

| Service | Source code | Local config presence | Live verification |
|---|---|---|---|
| MongoDB | PyMongo | URI present | Failed with `ConfigurationError` before query |
| Daraja | OAuth/STK/callback | Required values absent | Not tested; no payment made |
| Gemini | GenAI client | Key presence true | Not tested |
| OpenRouter | HTTP helper | Key presence true | Not tested |
| SerpAPI | GoogleSearch helper | Key presence true | Not tested |
| Brevo | SDK transactional email | Key absent | Not tested; no email sent |
| Cloudinary | Upload/delete | Credentials absent | Not tested; no upload |
| Redis | Optional cache | URL absent | Source fallback is simple cache |

Presence checks returned booleans only. No secret values were copied into this report.

## Offline/PWA boundary

Service worker caches selected static assets and public visited HTML, while avoiding non-GET and private/transactional routes. Offline course endpoint returns an empty/unavailable response rather than a complete catalog. Thus source establishes an install/offline shell, not full offline eligibility or transaction processing. Device installation and offline behavior remain unverified.

## Risks to validate

- App import has database initialization/index-management side effects; ordinary test-client import can alter index metadata.
- `courses.py` independently initializes Mongo and indexes.
- Thread and executor status is process-local and not a durable queue.
- Several deployment configurations coexist; production source of truth is unknown.
- Database names in `config.py` differ from `app.py` map.
- Duplicate routes and public diagnostics need route-map review.
- Current production session flags, proxy TLS, headers, PWA behavior and provider event handling were not tested.
