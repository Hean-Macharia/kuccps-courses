# Eligibility Test Report — Courses Checker

**Investigation date:** 12 December 2026  
**Scope:** isolated helper tests; no production data, endpoints, payments or emails.

## Result

[VERIFIED BY CONTROLLED TEST] A Python AST harness extracted the exact pure eligibility helper functions from `app.py` and ran ten synthetic cases per pathway (60 total). It did not import Flask or connect to MongoDB. Cases covered exact/above/below thresholds, missing subjects, either/or subjects, invalid requirement strings and empty requirements.

The harness initially encoded the Artisan `E` scenario as accepted because the implementation contained an allow-list. Review of the synthetic course fixture showed that this was the wrong expected outcome: the fixture required `C-`, so `E` should fail the minimum-grade comparator. A separate controlled probe confirmed the helper returns `True` for that input. Reclassified: **59/60 expected outcomes (98.33%)**, one mismatch in Artisan. This is strictly a synthetic helper-test rate; it is not live catalogue accuracy or a student eligibility accuracy measure.

| Pathway | Cases | Expected fixture match | Mismatch | Test focus |
|---|---:|---:|---:|---|
| Degree | 10 | 10 | 0 | Subject/cluster exact and just-above/below, missing and alternative subjects, no cut-off |
| Diploma | 10 | 10 | 0 | Mean-grade and subject boundaries, missing/alternative subject, invalid requirement |
| Certificate | 10 | 10 | 0 | Shared diploma helper behavior |
| Artisan | 10 | 9 | 1 | Artisan helper including E against configured C- minimum |
| KMTC | 10 | 10 | 0 | Shared diploma helper behavior |
| TTC | 10 | 10 | 0 | Shared diploma helper behavior |
| **Total** | **60** | **59** | **1** | Synthetic, deterministic helper fixtures |

## Reproducible method

1. Parse `app.py` source using Python AST.
2. Select `parse_grade`, `meets_requirement`, `check_course_qualification`, `check_diploma_course_qualification`, `check_certificate_course_qualification`, and `check_artisan_course_qualification` definitions only.
3. Execute these exact function bodies against an in-memory grade-point dictionary matching `app.py:580–583`.
4. Supply synthetic grade maps, cluster values and course requirement documents; compare actual helper return with expected rule result.
5. Do not import app startup, access database, or invoke a live service.

## Findings by pathway

**Degree.** The helper checks all configured subject minima and, only where both `cluster` and `cut_off_points` are truthy, compares the submitted cluster value to cut-off. It does not calculate weighted cluster points.

**Diploma, Certificate, KMTC, TTC.** Diploma helper checks overall grade plus each configured subject requirement. Certificate delegates to the same helper; KMTC and TTC use it in their query flow.

**Artisan.** When the course has a `minimum_grade.mean_grade`, the helper exempts `D`, `D-`, and `E` from comparison to that configured minimum. With a synthetic `C-` course and overall `E`, the helper returns eligible. Source: `app.py:3010–3023`. Whether the configured catalogue encodes Artisan thresholds consistently is unverified; domain review is required.

## Official requirements and independent expected outcomes

[NOT VERIFIED] No live course records were accessed, so no actual programme was selected for 60 official requirement comparisons. The test fixtures are intentionally synthetic and do not invent course names, institutions, or live requirements.

Authoritative research sources discovered:

- [KUCCPS placement requirements overview](https://kuccps.net/placem).
- [KUCCPS FAQs on cluster calculations and programme requirements](https://ftp.kuccps.net/frequently-asked-questions).
- [KUCCPS 2026 placement announcement](https://kuccps.net/kuccps-opens-application-window-2026-placement-universities-and-colleges).
- [Official programme detail example](https://ouk.kuccps.net/programmes/detail/1035/) (one programme only).

KUCCPS states its official requirements and current programme details are published on its portal/catalogue and that meeting minimum criteria does not itself guarantee placement. The app must be compared against an official catalogue version for the same placement cycle, not generalized category minima.

## Real-programme validation protocol (not executed)

- Use an approved isolated staging app/database with live payment/email integrations disabled.
- Select ten actual programme records per category from an official dated cycle catalogue.
- Freeze programme identifiers, official requirement source URLs/download dates, local catalogue export hash and test specification.
- Independently calculate expected eligibility before running the app.
- Include clearly above/below, exact mean and subject boundaries, missing/incomplete records and degree cluster cases.
- Record anonymous case IDs only; never use student records.
- Report overall/category agreement, false inclusions and false exclusions.
- Distinguish minimum eligibility from competitive placement/admission.

## Limits

No endpoint integration, form validation, Mongo query, payment callback, result route, email, PDF, UI or production-data behavior was tested. The database connection failed before queries. The 59/60 rate must not appear as production accuracy in a paper.
