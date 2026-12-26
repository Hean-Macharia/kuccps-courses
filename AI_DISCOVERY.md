# AI and search discovery

Courses Checker can make its public information easier for search engines and AI retrieval systems to find. These settings improve crawl access and page understanding; they cannot guarantee indexing, rich results, citations, or recommendations by any provider.

## Implemented in this project

- `robots.txt` allows public pages to search and retrieval crawlers, while disallowing private/admin/API/payment paths.
- `robots.txt` expresses `search=yes`, `ai-input=yes`, `ai-train=no`, and `use=reference` Content Signals. Content Signals are not a universal standard, so crawler support and interpretation vary.
- Search/retrieval agents explicitly allowed include Googlebot, Bingbot, OAI-SearchBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Meta-WebIndexer, and Applebot. The wildcard group also allows other crawlers unless a specific training-agent rule blocks them.
- Restricted agents include training-oriented crawlers such as GPTBot and ClaudeBot, plus Google-Extended (which also governs some non-Search Gemini grounding), Applebot-Extended, Meta-ExternalAgent, CCBot, Bytespider, and Amazonbot.
- `/llms.txt` gives compatible tools a concise map of the public site, its categories, guides, official references, and the distinction between Courses Checker guidance and official placement decisions. `llms.txt` is an emerging convention, not a search-engine or AI ranking standard.
- Public templates expose canonical metadata and relevant Organization, WebSite, WebPage, FAQPage, Article/NewsArticle, and visible breadcrumb structured data where appropriate. Structured data describes visible, genuine information; private student results are not made public for SEO.
- `robots.txt` points to the existing sitemap index. Keep sitemap entries limited to canonical public pages.

## Important crawler trade-off

Googlebot remains allowed, so ordinary Google Search crawling and eligibility for Search features such as AI Overviews are not blocked by this policy. `Google-Extended` is disallowed to preserve the project's no-training preference; Google says this also controls use for grounding in some Gemini-app experiences. If the owner later wants to permit that use, remove only the `Google-Extended` disallow after reviewing Google's current controls. This is a policy choice, not a prerequisite for Google Search indexing.

Providers choose which crawlers to run and whether to cite or recommend a page. No website setting can force an AI assistant to suggest Courses Checker. Clear, accurate, useful public content and reputable independent references remain important.

## Rich-result limits

Structured data must match page content and does not guarantee a rich result. Course-list markup is appropriate only for a public page that visibly presents a genuine list of courses with the required details. Grade-entry forms and personalized result pages are not substitutes for a public catalogue. Do not expose student grades, identity, results, payments, or private APIs to create richer markup. FAQ markup may be valid when the questions and answers are visible, but Google limits FAQ rich-result display and may choose not to show it.

## Release and monitoring

1. Deploy the code and confirm `/robots.txt`, `/llms.txt`, `/sitemap-index.xml`, and public canonical pages return the expected content over HTTPS.
2. In Bing Webmaster Tools, inspect the URLs and sitemap after deployment. URL submission requests a crawl; it does not guarantee indexing or ranking.
3. In Google Search Console, inspect the canonical public URLs and monitor indexing, enhancements, and the Search generative AI controls for the relevant property.
4. Review Bing AI Performance and provider crawler guidance periodically because crawler names and policies can change.
5. Keep private pages protected by authentication and authorization. `robots.txt` is a crawler instruction, not an access-control mechanism.

