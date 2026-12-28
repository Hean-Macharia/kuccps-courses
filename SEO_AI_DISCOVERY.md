# Search and AI discovery

KUCCPS Courses Checker is an independent eligibility guidance service. It does not
submit KUCCPS applications or guarantee placement. Search engines and AI
products decide independently what to index, rank and cite.

## What is implemented

- Public pages have canonical HTTPS URLs, page descriptions, social metadata
  and structured data. Private workflows are marked noindex.
- The six checker pages include relevant, visible questions and links to their
  corresponding guides. The guides explain requirements, cluster points,
  application preparation and funding with links to primary sources.
- The sitemap index is at `/sitemap-index.xml`. Its children contain public
  pages, guides and published news. News pagination has its own canonical URL.
- `/robots.txt` serves the checked-in `robots.txt` policy. OAI-SearchBot can
  crawl public content; administrative and API paths remain excluded.
  Robots rules are advisory and do not replace authentication.
- The optional IndexNow tool verifies live public URLs and the hosted key before
  notifying participating search engines. It sends nothing by default.

## Search intent map

| Public page | Student intent |
| --- | --- |
| / | KUCCPS courses and grades; course checker |
| /degree | University degree eligibility; KCSE grades and weighted points |
| /diploma | Diploma courses in Kenya; diploma subject requirements |
| /certificate | Certificate courses and KCSE entry grades |
| /artisan | Artisan courses; practical vocational training |
| /kmtc | KMTC courses; health programme requirements |
| /ttc | Teacher training college courses and entry conditions |
| /guides/cluster-points-explained | Cluster points; cluster 1 and 2; what a score means |
| /guides/kcse-admission-requirements | KCSE grades and programme requirements |
| /guides/kuccps-application-process | KUCCPS application and placement steps |
| /guides/scholarships-opportunities | Scholarships and student funding |

The topics reflect the supplied Search Console queries and the linked official
guidance. No search-volume estimates are claimed. Searches such as “my
placement” may be looking for the official portal; clearly identify the
independent service and link to the official instructions.

## Sources and editorial maintenance

Review placement-cycle notices before updating requirements, deadlines or
fees. Sources include [KUCCPS placement guidance](https://kuccps.ac.ke/Placem),
[KUCCPS FAQs](https://kuccps.ac.ke/frequently-asked-questions),
the [student portal](https://students.kuccps.ac.ke/),
[KMTC academic programmes](https://kmtc.ac.ke/study/academic-programmes) and
[Higher Education Financing](https://www.hef.co.ke/).
The examples in `search_guidance.py` are educational guidance. Do not turn
historical cut-offs into guaranteed current thresholds. Update
`educational_guides.py` and `search_guidance.py` when source information changes.

## Search engines and AI search

Keep the public HTML accessible without login, use real visible text and link
related pages. [Google's AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
emphasizes normal SEO and useful content. It does not require an llms.txt file
or special AI markup. [OpenAI's crawler documentation](https://developers.openai.com/api/docs/bots)
explains OAI-SearchBot and GPTBot. The search and training controls are
independent. Review hosting firewall rules if crawlers receive 403 or 429.
Structured data describes visible content and does not guarantee rich results.

After deployment, submit `https://www.studentsplacement.co.ke/sitemap-index.xml`
in Google Search Console and Bing Webmaster Tools. Inspect representative
URLs and compare impressions, clicks, queries and landing pages over comparable
periods. Monitor referrals from ChatGPT and other search tools in analytics.
Verification codes and the GA4 measurement ID can be configured in Render
using the existing environment variables.

## Optional IndexNow notifications

1. Generate a dedicated key locally with
   `python -c "import secrets; print(secrets.token_hex(16))"`.
2. Set `INDEXNOW_KEY` in Render and in the shell used to submit. The app
   serves the ownership file at `https://www.studentsplacement.co.ke/<key>.txt`.
3. After deployment, preview a changed URL with
   `python scripts/submit_indexnow.py https://www.studentsplacement.co.ke/degree`.
4. Add `--submit` to verify the live key and page and notify IndexNow.
   Submit only changed public pages. A successful response confirms receipt,
   not indexing. See [IndexNow documentation](https://www.indexnow.org/documentation).

## Verification

Run `python -m unittest test_search_discovery test_educational_guides test_chat_catalog`.
Tests use a disabled database and do not submit URLs. Live news content,
Search Console, Bing and external crawler access require verification after
deployment. Never commit environment secrets or session data.
