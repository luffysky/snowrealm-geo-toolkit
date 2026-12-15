# GEO Toolkit Community — How to Use

- Price：Free
- Built and ready. Free worldwide including mainland China, same single zip.

## Cumulative inclusion

This tier is the full core workflow. Every paid tier includes everything here (cumulative).

## What's in the zip

- README.md
- LICENSE.txt (holder: SnowRealm)
- geo.py (unified CLI)
- `install.ps1 / install.sh`
- `skill/ai-visibility-audit/ (SKILL.md, scripts/audit.py, references/)`
- `skill/ai-robots-manager/ (SKILL.md, scripts/manage_ai_robots.py, references/)`
- `skill/llms-txt-generator/ (SKILL.md, scripts/generate_llms_txt.py, references/)`
- `skill/schema-generator/ (SKILL.md, scripts/generate_schema.py, references/)`
- `skill/answer-ready-content/ (SKILL.md, scripts/check_extractability.py, references/)`
- `locales/ (en, zh-TW, zh-CN, ja, ko)`
- `examples/ (real sample outputs)`
- docs/ (this doc pack: guides in 3 languages, flowcharts, examples)

## SEO, GEO and AEO — how they relate

- **SEO (Search Engine Optimization)**: rank higher on Google/Bing result pages — titles, internal links, sitemap, speed, content quality.
- **GEO (Generative Engine Optimization)**: be seen and cited in generative AI answers (ChatGPT, Claude, Perplexity) — AI-crawler policy (robots.txt), llms.txt, structured data, readable static content.
- **AEO (Answer Engine Optimization)**: become the source an AI quotes when answering directly — FAQs, answer-first paragraphs, structured data, extractability (quotable paragraphs, clear numbers and definitions, question/answer pairs).

All three share one foundation: crawlable, understandable, quotable. Mapping in this toolkit: `ai-visibility-audit` checks SEO + GEO; `ai-robots-manager` and `llms-txt-generator` handle GEO crawler/index entry points; `schema-generator` and `answer-ready-content` already cover AEO basics (FAQPage schema, answer-first rewrites, extractability scoring). Paid tiers deepen AEO (see features). Honest limit: this raises citation odds; it never guarantees citation or ranking on any platform.

## Features

- AI visibility audit: SEO + GEO score 0–100 with itemized findings and evidence (up to 10 pages per run)
- AI crawler manager: generate/merge robots.txt by open / search-only / closed policy (9 AI bots)
- llms.txt generator from your sitemap
- Structured data generator: 8 JSON-LD types incl. FAQPage (AEO basics)
- Content extractability scoring + answer-first rewrite (AEO basics)
- Unified geo.py CLI, 5 language packs, client-report ready

## How to use

1. Unzip and put the 5 folders under skill/ into your agent's skills directory (Claude Code: ~/.claude/skills/; Codex: ~/.codex/skills/), or use the CLI with no agent.
2. Audit: `py -3 geo.py audit https://YOUR-SITE-URL --md report.md` (replace YOUR-SITE-URL with your site; use `python3` on macOS/Linux). Or ask your agent: "Audit the AI search visibility of https://YOUR-SITE-URL".
3. Fix per report: `py -3 geo.py robots --preset search-only --out robots.txt`, `py -3 geo.py llms https://YOUR-SITE-URL --out llms.txt`, `py -3 geo.py schema --from-url https://YOUR-SITE-URL`.
4. Content: `py -3 geo.py content article.md` for the extractability score; rewrite answer-first.
5. Deploy fixes, re-audit, compare scores, ship the client report.

## Example

Real case (verified 2026-12-15): blue-noren-sushi.vercel.app first audit 65/100, 19 findings (near-empty raw HTML shell, no JSON-LD, robots/sitemap/llms.txt all 404). After search-only policy + robots.txt, llms.txt, sitemap, JSON-LD and static intro, re-audit scored 87/100 (+22), independently re-verified. See examples/sample-report.md.

## Limits & honest boundaries

Up to 10 pages per audit; scripts read raw HTML without JS execution (what most AI crawlers see); no ranking/traffic/citation guarantees; community support.

## Upgrade path

Upgrade to Plus US$4.9 (convenience + marketing starter + AEO FAQ generation); later tiers are difference-only upgrades.

## Mainland China

Free on mainland China too, same zip, no per-skill charges. Paid starts at Plus modules.
