# AI Visibility Audit — https://blue-noren-sushi.vercel.app

Generated 2026-12-15T11:24:43Z · Pages audited: 1 · Tool v1.0.0

## Overall score: 65/100

| Category | Score | Weight |
|---|---|---|
| Crawlability & AI access | 67/100 | 30% |
| On-page SEO | 58/100 | 25% |
| Structured data & entity | 58/100 | 20% |
| Content extractability | 64/100 | 15% |
| Technical basics | 88/100 | 10% |

## AI crawler access (robots.txt)

| Crawler | Role | Access |
|---|---|---|
| GPTBot | training | unspecified |
| OAI-SearchBot | search | unspecified |
| ChatGPT-User | user | unspecified |
| ClaudeBot | training | unspecified |
| Claude-User | user | unspecified |
| PerplexityBot | search | unspecified |
| Google-Extended | training | unspecified |
| CCBot | training | unspecified |
| Bytespider | training | unspecified |

- robots.txt: missing
- sitemap.xml: missing (0 URLs)
- llms.txt: missing (0 links, 0 sections)

## Findings (most severe first)

### [CRITICAL] No JSON-LD structured data anywhere (-30 pts, Structured data & entity)
- Evidence: No application/ld+json blocks found on audited pages.
- Fix: Add Organization/WebSite schema site-wide and Article, Product or FAQPage schema where relevant.

### [MAJOR] Very little extractable text per page (-20 pts, Content extractability)
- Evidence: Average effective word count: 2.
- Fix: Add substantive, self-contained explanatory text; AI answers quote pages that state facts plainly.

### [MAJOR] Pages with no H1 (-12 pts, On-page SEO)
- Evidence: 1/1 audited pages. Examples: https://blue-noren-sushi.vercel.app/
- Fix: Add exactly one H1 that states the page topic in plain words.

### [MAJOR] Weak internal linking (-12 pts, Technical basics)
- Evidence: Most audited pages link to no other page on the site.
- Fix: Link related pages together with descriptive anchor text so crawlers and AI can map your topic coverage.

### [MAJOR] No sitemap.xml found (-10 pts, Crawlability & AI access)
- Evidence: GET /sitemap.xml did not return a usable sitemap.
- Fix: Publish /sitemap.xml listing canonical URLs and reference it from robots.txt.

### [MAJOR] No llms.txt found (-10 pts, Crawlability & AI access)
- Evidence: GET /llms.txt did not return 200.
- Fix: Add /llms.txt: H1 site name, one-line blockquote summary, then sections linking your most important pages.

### [MAJOR] Titles outside the 15-65 character range (-8 pts, On-page SEO)
- Evidence: 1/1 audited pages. Examples: https://blue-noren-sushi.vercel.app/
- Fix: Rewrite titles to be descriptive but not truncated in results.

### [MAJOR] Pages missing canonical link (-8 pts, On-page SEO)
- Evidence: 1/1 audited pages. Examples: https://blue-noren-sushi.vercel.app/
- Fix: Add <link rel="canonical"> pointing to the preferred URL.

### [MAJOR] Incomplete Open Graph tags (-8 pts, On-page SEO)
- Evidence: 1/1 audited pages. Examples: https://blue-noren-sushi.vercel.app/
- Fix: Add og:title, og:description and og:image for rich previews.

### [MAJOR] Meta descriptions outside the 50-170 character range (-6 pts, On-page SEO)
- Evidence: 1/1 audited pages. Examples: https://blue-noren-sushi.vercel.app/
- Fix: Tighten descriptions to one or two complete sentences.

### [MINOR] Low text-to-HTML ratio (-10 pts, Content extractability)
- Evidence: Average text/HTML ratio: 0.9%.
- Fix: Heavy markup with little text (often JS-rendered shells) is hard for crawlers; server-render main content.

### [MINOR] No author signals (-6 pts, Structured data & entity)
- Evidence: No author meta tags found on audited pages.
- Fix: Add visible bylines plus author schema; named authors support E-E-A-T and AI citation trust.

### [MINOR] No publish/update date signals (-6 pts, Structured data & entity)
- Evidence: No article:published_time meta or <time> elements found.
- Fix: Show and mark up publish/update dates; freshness matters for AI answers.

### [MINOR] No lists or tables found (-6 pts, Content extractability)
- Evidence: Audited pages contain no <ul>/<ol>/<table>.
- Fix: Use lists/tables for steps, specs and comparisons — AI answers preferentially extract structured facts.

### [MINOR] No robots.txt found (-5 pts, Crawlability & AI access)
- Evidence: GET /robots.txt did not return 200.
- Fix: Add a robots.txt that explicitly allows AI search/user bots and points to your sitemap.

### [MINOR] OAI-SearchBot access is unspecified (-2 pts, Crawlability & AI access)
- Evidence: No robots.txt rule mentions OAI-SearchBot or a wildcard group.
- Fix: Add an explicit Allow group for OAI-SearchBot so access does not depend on defaults.

### [MINOR] ChatGPT-User access is unspecified (-2 pts, Crawlability & AI access)
- Evidence: No robots.txt rule mentions ChatGPT-User or a wildcard group.
- Fix: Add an explicit Allow group for ChatGPT-User so access does not depend on defaults.

### [MINOR] Claude-User access is unspecified (-2 pts, Crawlability & AI access)
- Evidence: No robots.txt rule mentions Claude-User or a wildcard group.
- Fix: Add an explicit Allow group for Claude-User so access does not depend on defaults.

### [MINOR] PerplexityBot access is unspecified (-2 pts, Crawlability & AI access)
- Evidence: No robots.txt rule mentions PerplexityBot or a wildcard group.
- Fix: Add an explicit Allow group for PerplexityBot so access does not depend on defaults.

## Audited pages

| URL | Status | Title | Words | JSON-LD types |
|---|---|---|---|---|
| https://blue-noren-sushi.vercel.app/ | 200 | 藍簾壽司 | 2 | - |

## Limits

- Checks public HTML/robots/sitemap/llms.txt only; no ranking, traffic or keyword data is measured or implied.
- JavaScript-rendered content may be under-counted.
- Scores are a transparent heuristic, not a search-engine metric.
