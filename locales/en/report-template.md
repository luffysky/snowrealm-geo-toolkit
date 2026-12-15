# AI Visibility Audit Report — {{site}}

- **Site:** {{site}}
- **Audit date:** {{date}}
- **Pages sampled:** {{pages_sampled}}
- **Prepared by:** {{prepared_by}}
- **Overall score:** {{score}} / 100

> How to use this template: replace every `{{placeholder}}` with the values from the audit output, delete rows or sections that do not apply, and keep the honest-limits note at the end. Scores are 0–100; higher is better.

## Executive summary

{{executive_summary}}

In two to four sentences: how visible is this site to search engines and AI assistants today, what is the single biggest blocker, and what will improve most if the top fixes below are applied? Example framing: "The site is crawlable and has solid basics, but AI crawlers are currently blocked and key pages lack structured data, so AI assistants have little reliable material to quote. Fixing access and adding schema are the highest-leverage first steps."

**Top three priorities**

1. {{priority_1}}
2. {{priority_2}}
3. {{priority_3}}

## Scores

| Category | Score (0–100) | What it covers |
| --- | ---: | --- |
| **Overall** | **{{score}}** | Weighted result across the five categories below |
| Crawlability & AI access | {{score_crawlability}} | robots.txt rules for search and AI crawlers, sitemap, indexability |
| On-page SEO | {{score_on_page_seo}} | Titles, meta descriptions, headings, canonical tags, internal linking |
| Structured data & entity | {{score_structured_data}} | JSON-LD schema, organization/product/article identity, sameAs links |
| Content extractability | {{score_extractability}} | Direct answers, clear headings, lists/tables, quotable facts and definitions |
| Technical basics | {{score_technical}} | HTTPS, status codes, redirects, mobile viewport, page weight signals |

Score guide: 90–100 excellent, 75–89 good, 60–74 fair, 40–59 needs work, below 40 critical.

## Findings by severity

### Critical — fix first

Issues that block crawling, indexing, or AI access, or that make key pages invisible.

- **{{finding_title}}** — {{finding_detail}} Affected: {{affected_pages}}. Fix: {{finding_fix}}.

### High

Issues that significantly reduce how well search engines and AI systems understand or quote the site.

- **{{finding_title}}** — {{finding_detail}} Affected: {{affected_pages}}. Fix: {{finding_fix}}.

### Medium

Worth fixing in the normal course of work; each one helps, none is blocking.

- **{{finding_title}}** — {{finding_detail}} Affected: {{affected_pages}}. Fix: {{finding_fix}}.

### Low / polish

Small improvements and consistency clean-ups.

- **{{finding_title}}** — {{finding_detail}} Fix: {{finding_fix}}.

### What is already working

- {{strength_1}}
- {{strength_2}}
- {{strength_3}}

## Prioritized fix plan

### Quick wins (under an hour, no redesign)

| # | Fix | Where | Expected effect |
| --- | --- | --- | --- |
| 1 | {{quick_win_1}} | {{quick_win_1_where}} | {{quick_win_1_effect}} |
| 2 | {{quick_win_2}} | {{quick_win_2_where}} | {{quick_win_2_effect}} |
| 3 | {{quick_win_3}} | {{quick_win_3_where}} | {{quick_win_3_effect}} |

### Structural fixes (templates, configuration, site architecture)

| # | Fix | Where | Expected effect |
| --- | --- | --- | --- |
| 1 | {{structural_1}} | {{structural_1_where}} | {{structural_1_effect}} |
| 2 | {{structural_2}} | {{structural_2_where}} | {{structural_2_effect}} |
| 3 | {{structural_3}} | {{structural_3_where}} | {{structural_3_effect}} |

### Content fixes (rewrites and new material)

| # | Fix | Page(s) | Expected effect |
| --- | --- | --- | --- |
| 1 | {{content_1}} | {{content_1_pages}} | {{content_1_effect}} |
| 2 | {{content_2}} | {{content_2_pages}} | {{content_2_effect}} |
| 3 | {{content_3}} | {{content_3_pages}} | {{content_3_effect}} |

Suggested order: apply the quick wins, re-audit, then schedule structural and content work by expected effect. Re-run the audit after each batch so score changes can be attributed to specific fixes.

## Ready-to-paste snippets

Paste these into the site as directed; replace any remaining `{{placeholder}}` values first and verify names, URLs, and facts before publishing.

### robots.txt (AI-crawler policy: {{robots_preset}})

```text
{{robots_txt_snippet}}
```

Deploy at `{{site}}/robots.txt`, merging with existing rules rather than overwriting rules you still need.

### llms.txt

```markdown
{{llms_txt_snippet}}
```

Deploy at `{{site}}/llms.txt`.

### JSON-LD structured data

```html
<script type="application/ld+json">
{{schema_json_ld}}
</script>
```

Paste into the `<head>` of {{schema_target_pages}}. Validate the facts (name, logo, contact details, prices, dates) against the live site before publishing.

### Suggested title / meta description rewrites

| Page | Current | Suggested |
| --- | --- | --- |
| {{page_1}} | {{page_1_current}} | {{page_1_suggested}} |
| {{page_2}} | {{page_2_current}} | {{page_2_suggested}} |

### Suggested answer-ready rewrite

**Page:** {{rewrite_page}}

Before: {{rewrite_before}}

After: {{rewrite_after}}

## Next steps

1. {{next_step_1}}
2. {{next_step_2}}
3. Re-audit on {{reaudit_date}} and compare against this baseline (overall {{score}} / 100).

---

## Honest limits of this audit

This report measures technical and content signals that search engines and AI systems use to find, understand, and quote a website. It does **not** guarantee any search ranking, traffic level, or citation by an AI assistant — those outcomes depend on each provider's systems and on factors outside this audit. Pages were fetched the way crawlers fetch them, without executing JavaScript, so content that only appears after scripts run in a browser is reported as crawlers see it. `llms.txt` is an emerging convention that some AI tools read and others do not yet; it is a helpful signpost, not a ranking lever. Scores are a diagnostic aid for prioritizing work, not an official grade from any search engine or AI provider.
