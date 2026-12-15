# GEO Toolkit — AI Visibility Bundle

A bundle of five agent skills that help you audit and improve how a website shows up in classic search (SEO) and in AI answers (GEO — Generative Engine Optimization, i.e. being findable, readable, and citable by AI search engines and assistants).

Everything runs locally with Python 3 standard-library scripts: **no API key, no `pip install`, no account required.** Your agent (Claude Code, Codex, Cursor, or similar) runs the scripts, interprets the results, and writes the report for you.

## CLI — run it directly, no agent needed

All five tools also run from one unified CLI, zero install:

```bash
python3 geo.py audit https://YOUR-SITE-URL --md report.md
py -3 geo.py audit https://YOUR-SITE-URL --md report.md   # Windows
geo audit https://YOUR-SITE-URL                           # after install.sh / install.ps1
```

Replace `YOUR-SITE-URL` with the site you want to check.

Commands: `geo audit <url>`, `geo robots --preset search-only`,
`geo llms <url>`, `geo schema --from-url <url>`, `geo content <file|url>`.
Run `geo --help` for the list, `geo <command> --help` for options.
Optional `install.sh` / `install.ps1` creates a `geo` shim in
`~/.local/bin` so the command works from any folder.

## The five skills

| Skill | What it does | Main output |
| --- | --- | --- |
| `ai-visibility-audit` | SEO + GEO audit of a site, scored 0–100 across five categories | JSON data + a client-ready Markdown report |
| `ai-robots-manager` | Builds or merges AI-crawler rules in `robots.txt` using presets: `open`, `search-only`, or `closed` | A ready-to-deploy `robots.txt` |
| `llms-txt-generator` | Generates an `llms.txt` file that points AI tools to your most important pages | A ready-to-deploy `llms.txt` |
| `schema-generator` | Generates Schema.org structured data as JSON-LD, from a config file or an existing page | A paste-ready `<script type="application/ld+json">` block |
| `answer-ready-content` | Scores how easily AI systems can extract and quote a page or article, and suggests rewrites | Extractability score + concrete rewrite suggestions |

## Install

Copy the five skill folders into your agent's skills directory:

| Agent | Copy the skill folders to |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Cursor | Your Cursor skills folder |

Keep each skill folder intact (its `SKILL.md`, `scripts/`, and any `references/` or `examples/`). You need Python 3 available on your machine; nothing else needs to be installed.

## Recommended workflow

1. **Audit** — run `ai-visibility-audit` to get a baseline score and a prioritized list of findings.
2. **Robots policy** — decide how AI crawlers may access the site and apply it with `ai-robots-manager` (`open` = allow AI crawlers, `search-only` = allow AI search/indexing crawlers but not training crawlers, `closed` = block AI crawlers).
3. **llms.txt** — generate an `llms.txt` with `llms-txt-generator` so AI tools can find your key pages quickly.
4. **Schema** — add JSON-LD structured data with `schema-generator` so machines can identify your organization, products, articles, and FAQs.
5. **Content** — run `answer-ready-content` on your important pages and apply the rewrite suggestions so answers are easy to extract and quote.
6. **Re-audit** — run the audit again and compare scores to confirm the fixes landed.

## Example commands

You normally just ask your agent in plain language (see `triggers.md`); the agent runs these for you. If you want to run the scripts yourself, from the bundle root:

### macOS / Linux

```bash
# 1. Audit a site (JSON + Markdown report)
python3 skill/ai-visibility-audit/scripts/audit.py https://YOUR-SITE-URL --out report.json --md report.md

# 2. robots.txt with the search-only AI-crawler preset, merged with the live file
python3 skill/ai-robots-manager/scripts/manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt

# 3. Generate llms.txt
python3 skill/llms-txt-generator/scripts/generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt

# 4. Generate JSON-LD schema from an existing page (or use --config schema.json)
python3 skill/schema-generator/scripts/generate_schema.py --from-url https://YOUR-SITE-URL --out schema.html

# 5. Score a page or article for answer extractability
python3 skill/answer-ready-content/scripts/check_extractability.py article.md --md extractability.md
```

### Windows

Use `py -3` instead of `python3`:

```bat
py -3 skill\ai-visibility-audit\scripts\audit.py https://YOUR-SITE-URL --out report.json --md report.md
py -3 skill\ai-robots-manager\scripts\manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt
py -3 skill\llms-txt-generator\scripts\generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt
py -3 skill\schema-generator\scripts\generate_schema.py --from-url https://YOUR-SITE-URL --out schema.html
py -3 skill\answer-ready-content\scripts\check_extractability.py article.md --md extractability.md
```

Replace `https://YOUR-SITE-URL` with the site you want to check. Run any script with `--help` to see all options (for example `--max-pages` on the audit and llms.txt generator).

## Honest limits

- **No ranking or citation guarantees.** These tools measure and improve the technical and content signals that search engines and AI systems use; nobody can promise a specific ranking or that an AI assistant will cite you.
- **JavaScript-rendered content is measured as crawlers see it.** The scripts fetch pages the way a crawler would, without executing your site's JavaScript. If key content only appears after scripts run in a browser, the audit will (correctly, from a crawler's point of view) report it as missing.
- **`llms.txt` is an emerging convention, not a standard.** Some AI tools read it, many do not yet. It is cheap to add and harmless, but treat it as a helpful signpost, not a ranking lever.
- Scores are a diagnostic aid for prioritizing fixes, not an official grade from any search engine or AI provider.

## Language pack note

This folder is the English language pack. It localizes the documentation, the client report template (`report-template.md`), and example trigger phrases (`triggers.md`) only. The scripts themselves are shared across all languages: their command-line flags and JSON keys stay in English, so results are identical no matter which language pack you use. Ask your agent in your own language and it should reply and write reports in that language, using this pack's template.
