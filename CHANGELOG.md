# GEO Toolkit Changelog

Version is also printed by `geo.py --version`. Updates may be
released from time to time; none are guaranteed. If an update is
released, re-download it from your Gumroad library (paid) or the
GitHub release (Community free) while available, unzip into a fresh
folder and re-run the installer if you use one (Studio buyers:
keep your LICENSE-KEY.txt with your issued key next to geo.py). Mainland module buyers re-download from
the store where they bought (SkillPay / Taobao).

## 1.0.2 — 2026-12-16

- Skill triggering: every SKILL.md description now ends with a
  disambiguation sentence ("Not for … — use <other-skill> instead")
  so overlapping skills (schema vs schema-plus, marketing starter vs
  delivery, audit vs competitor/crawl, white-label vs monthly
  marketing report) trigger the right one. Descriptions stay
  single-line YAML under 1024 characters. Removed a duplicated
  trigger phrase in geo-site-crawl.
- Pre-delivery QA: `references/qa-checklist.md` (English /
  Traditional Chinese Taiwan wording / Simplified Chinese mainland
  wording) added to ai-visibility-audit and geo-white-label-report,
  with a SKILL.md instruction to run an independent checklist pass
  (scores match source JSON, no invented data, limits disclosed,
  client name correct, license/watermark note present) before
  delivering any client report.
- Maintenance: `MAINTENANCE.md` added to every package — five-step
  retro → layer triage → rewrite → test → archive process, buyer
  report handling, and version-number rules. Updates remain
  unguaranteed and irregular; no cadence is promised.

## 1.0.1 — 2026-12-16

- Chinese PDF: stdlib PDF now renders Chinese with the non-embedded
  STSong-Light CID font and UTF-16BE text/metadata (readers without
  that font substitute another CJK font; appearance may vary).
  `--browser-pdf` uses local Chrome/Chromium/Edge for portable
  embedded fonts and logos, with an honest HTML fallback on failure.
- White-label HTML is responsive at phone widths (viewport, fixed
  table layout, long-string wrapping).
- `render-diff --rendered-file` compares saved raw HTML with a saved
  rendered DOM offline (no browser launched); browser runs use a
  temporary profile, UTF-8 output, and background networking disabled.
- Schedule templates: per-site snapshot directories, UTF-16 Windows
  Task Scheduler XML with working directory, cron/batch working
  directory and `%` escaping, GitHub Actions cache with private-repo
  and UTC warnings, URL/threshold validation. Static example
  templates removed; generate them on the deployment machine.
- Installer: `Install-Codex.cmd` one-click Windows Codex install
  (Community included via `install_skills.py`); installed SKILL.md
  commands are rewritten to the bundle's absolute `geo.py` path
  (re-run the installer after moving the bundle). Mainland split
  modules use `geo-audit-monitor` / `geo-brand-entity` so modules
  coexist without overwriting `geo-site-crawl` / `geo-client-manager`.
- `geo.py --help` lists only commands included in the edition.
  Error messages no longer echo license keys or webhook URLs.
  Community Chinese doc filenames fixed; no `__pycache__` shipped.
- Flowcharts and full support/updates-not-guaranteed/refund/privacy/
  honest-limits/license/watermark disclosures retained in every
  package, mainland included. Examples use `https://YOUR-SITE-URL`;
  Windows examples use `py -3`.

## 1.0.0 — 2026-12-15

- Community (free): 5 skills (ai-visibility-audit, ai-robots-manager,
  llms-txt-generator, schema-generator, answer-ready-content),
  unified `geo.py` CLI, 5 language packs.
- Plus: installer for Claude Code/Codex/Cursor/Windsurf, 20 schema
  types, 4 vertical recipes, 3 report themes, marketing starter
  (topic map / title-meta / social / FAQ-AEO). 7 skills total.
- Pro: full-site crawl, JS-render diff, competitor comparison,
  history diff, batch, CI gate, AEO answer-gap. 9 skills total.
- Pro+: white-label HTML/PDF reports, client folders, local schedule
  templates + change alerts, brand entity check, marketing delivery
  (calendar / monthly report / ad copy). 12 skills total.
- Studio outputs may contain a license identifier for traceability
  (visible License ID, PDF/JSON metadata, invisible zero-width
  serial watermark in text reports; serial only, no personal data,
  no phone-home). Lower tiers carry no watermark.
- Studio: Pro+ plus 10-seat/internal license, priority support
  document, custom-pack template, onboarding guide, per-buyer signed license key (seller-issued after purchase; only Studio commands check it, offline) + seat registry. 13 skills total. No consultation session or
  done-for-you custom pack is included.
- Paid-tier features are discoverable as `geo-*` SKILL.md wrapper
  skills next to the Community five, so agents list and trigger them.
- Fixes before first paid release: installer finds `skill/` in the
  shipped layout; schedule templates generate a valid
  audit → history → alert command chain; info-level policy findings
  no longer become marketing tasks; zh-TW/zh-CN marketing output is
  localized in the body; score-scope notes explain audit vs content
  vs entity vs batch scores; empty FAQ JSON-LD is omitted until real
  answers exist; entity/adcopy/alert write files only when asked.
