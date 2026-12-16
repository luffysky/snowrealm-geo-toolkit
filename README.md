# SnowRealm GEO Toolkit — Community Edition (Free)

Five agent skills that take a website from "invisible to AI answers" to
fixed: audit it, set its AI-crawler policy, publish an llms.txt, add
structured data, and rewrite content so AI engines can quote it.

**SEO + GEO + AEO in one workflow**

- **SEO** — rank in search engines so people click through.
- **GEO** (Generative Engine Optimization) — get cited as a source in
  AI-generated answers (ChatGPT, Claude, Perplexity).
- **AEO** (Answer Engine Optimization) — make your content the answer
  itself: FAQ blocks, answer-first paragraphs, structured data, and
  extractable text AI can quote without rewriting.

Marketing is the action layer after the audit — it starts in the paid
Plus tier (content topic map, title/meta copy, social repurposing) and
Pro+ (client content calendar, white-label marketing reports, ad copy).
This free Community edition is the complete audit → fix → re-audit
workflow. No API key, no pip installs: every script is pure Python 3
standard library, and every score deduction is listed with evidence.

## The five skills

| Skill | What it does |
|---|---|
| `ai-visibility-audit` | SEO + GEO + AEO audit, 0–100 score, findings with evidence, client-ready report |
| `ai-robots-manager` | robots.txt AI-crawler policy: open / search-only / closed presets, 9 AI bots |
| `llms-txt-generator` | Standards-format llms.txt from your sitemap |
| `schema-generator` | Validated JSON-LD structured data (never invents ratings or prices) |
| `answer-ready-content` | AI-answer extractability score + answer-first rewrite workflow (AEO core) |

## Install

### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -r ai-visibility-audit ai-robots-manager llms-txt-generator schema-generator answer-ready-content ~/.claude/skills/
```

Then ask naturally, or invoke explicitly: `/ai-visibility-audit`

### Codex

```bash
mkdir -p ~/.agents/skills
cp -r ai-visibility-audit ai-robots-manager llms-txt-generator schema-generator answer-ready-content ~/.agents/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force .\ai-visibility-audit, .\ai-robots-manager, .\llms-txt-generator, .\schema-generator, .\answer-ready-content "$HOME\.agents\skills\"
```

Then invoke explicitly, e.g. `$ai-visibility-audit audit https://YOUR-SITE-URL`
(replace `YOUR-SITE-URL` with the site you want to check), or just ask in
plain language and let the skills auto-trigger. You can also drop the
release zip into Codex and ask it to install the skills.

### Cursor

Copy the five skill folders into your project's `.cursor/skills/`
directory (or your user skills directory), restart Cursor, and ask it to
audit a site.

### CLI — no agent required

```bash
python3 geo.py audit https://YOUR-SITE-URL --md report.md
py -3 geo.py audit https://YOUR-SITE-URL --md report.md   # Windows
python3 geo.py robots --preset search-only --out robots.txt
python3 geo.py llms https://YOUR-SITE-URL --out llms.txt
python3 geo.py schema --from-url https://YOUR-SITE-URL --out schema.html
python3 geo.py content article.md --md extractability.md
```

Optional: run `install.sh` (macOS/Linux) or `install.ps1` (Windows) once
to get a bare `geo` command usable from any folder.

Five language packs are included in `locales/` (en, zh-TW, zh-CN, ja,
ko); reports and rewrites follow the user's language. CLI and JSON keys
stay in English.

## Verified case: 65 → 87

Tested in a real Codex install on 2026-12-15 against
https://blue-noren-sushi.vercel.app:

- Explicit call `$ai-visibility-audit` scored the site **65/100** with
  19 findings (empty SPA shell HTML, no JSON-LD, robots.txt / sitemap.xml
  / llms.txt all 404).
- A new conversation in plain language auto-triggered multiple skills,
  asked for the crawler policy first (search-only chosen: allow search
  and query bots, block training bots), applied fixes, deployed, and
  re-audited: **87/100** (+22; crawlability 67→95, on-page SEO 58→92,
  content extractability 64→90). Independently re-verified.

Scores are technical heuristics from public signals. They do not
guarantee search rankings, traffic, or citation by any AI product.

## Tiers

Each tier includes everything below it; upgrades pay only the
difference.

| Tier | Price | Adds |
|---|---|---|
| **Community** | Free | This repo: 5 skills, CLI, 5 language packs, full audit → fix → re-audit |
| Plus | [US$4.9 on Gumroad](https://snowrealm.gumroad.com/l/geo-toolkit-plus) | One-click installers, ~20 schema types, vertical recipes, report themes, marketing starter (topic map, title/meta copy, social repurposing, FAQ/answer blocks) |
| Pro | [US$9.9 on Gumroad](https://snowrealm.gumroad.com/l/geo-toolkit-pro) | Full-site crawl 100+ pages, JS-render diff, competitor comparison, history diff, CI mode, citation checks |
| Pro+ | [US$19.9 on Gumroad](https://snowrealm.gumroad.com/l/geo-toolkit-pro-plus) | White-label PDF reports, client management, scheduled re-audits, marketing delivery (content calendar, white-label marketing report, ad copy), AEO report section |
| Studio | [US$39.9 on Gumroad](https://snowrealm.gumroad.com/l/geo-toolkit-studio) | All Pro+ features plus 10-seat same-company license, priority support, custom-pack template, onboarding document, per-buyer signed license key |

Mainland China: the Community edition is the same free zip. Paid
features are sold as modules under the SkillPay ¥50 cap (Plus as one
item; Pro and Pro+ split into modules; buying all modules of a tier
includes everything below it).

## License

Copyright (c) 2026 SnowRealm. Community edition: free to use
commercially (including client reports — outputs are yours), free to
redistribute unmodified and free of charge with the license included.
You may not sell or charge for this package itself. See `LICENSE`.
