#!/usr/bin/env python3
"""GEO Toolkit — unified CLI.

One entry point for all five GEO Toolkit skills. Zero install: this file
only dispatches to the skill scripts that ship in this bundle, using the
same Python interpreter you ran it with. Standard library only.

Usage:
    python3 geo.py audit https://YOUR-SITE-URL
    py -3 geo.py audit https://YOUR-SITE-URL      (Windows)
    geo audit https://YOUR-SITE-URL               (after install.sh / install.ps1)

Replace YOUR-SITE-URL with the site you want to check.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

VERSION = "1.0.2"
BUNDLE_ROOT = Path(__file__).resolve().parent

# command -> (script path relative to bundle root, one-line description)
COMMANDS = {
    "install-plus": ("install_skills.py", "Install the five Community skills into Claude Code/Codex/Cursor/Windsurf"),
    "audit": (
        "skill/ai-visibility-audit/scripts/audit.py",
        "Audit a site's SEO + GEO (AI-search) visibility, scored 0-100",
    ),
    "robots": (
        "skill/ai-robots-manager/scripts/manage_ai_robots.py",
        "Generate/merge robots.txt AI-crawler rules (open/search-only/closed)",
    ),
    "llms": (
        "skill/llms-txt-generator/scripts/generate_llms_txt.py",
        "Generate a standards-format llms.txt from a site's sitemap",
    ),
    "schema": (
        "skill/schema-generator/scripts/generate_schema.py",
        "Generate validated JSON-LD structured data (never invents ratings/prices)",
    ),
    "content": (
        "skill/answer-ready-content/scripts/check_extractability.py",
        "Score a page/article for AI-answer extractability, 0-100",
    ),
}

HELP = """\
GEO Toolkit {version} — AI Visibility Bundle CLI

Usage:
  geo <command> [arguments...]
  geo --help | geo help        show this help
  geo --version                show version
  geo verify-package           check files against MANIFEST.sha256
  geo <command> --help         show that command's own options

Commands:
{commands}

Examples:
  geo audit https://YOUR-SITE-URL --md report.md
  geo robots --preset search-only --url https://YOUR-SITE-URL --out robots.txt
  geo llms https://YOUR-SITE-URL --out llms.txt
  geo schema --from-url https://YOUR-SITE-URL --out schema.html
  geo content article.md --md extractability.md

Replace YOUR-SITE-URL with the site you want to check.
No API key, no pip installs — Python 3 standard library only.
Without installing, run it as:  python3 geo.py <command> ...
                               py -3 geo.py <command> ...   (Windows)
""".format(
    version=VERSION,
    commands="\n".join(
        "  {:<8} {}".format(name, desc) for name, (_, desc) in COMMANDS.items()
    ),
)


def main(argv):
    import os
    os.environ.setdefault("PYTHONUTF8", "1")
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    if not argv or argv[0] in ("--help", "-h", "help"):
        print(HELP)
        return 0
    if argv[0] in ("--version", "-V", "version"):
        print("geo (GEO Toolkit) {}".format(VERSION))
        return 0

    if argv[0] == "verify-package":
        manifest = BUNDLE_ROOT / "MANIFEST.sha256"
        if not manifest.is_file():
            print("geo: MANIFEST.sha256 not found", file=sys.stderr); return 1
        bad, checked = [], 0
        for line in manifest.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"): continue
            digest, _, rel = line.partition("  ")
            target = BUNDLE_ROOT / rel; checked += 1
            if not target.is_file(): bad.append("missing: " + rel)
            elif hashlib.sha256(target.read_bytes()).hexdigest() != digest:
                bad.append("modified: " + rel)
        if bad:
            print("Package integrity FAILED ({} problem(s) of {} files):".format(len(bad), checked))
            for b in bad: print("  " + b)
            return 1
        print("Package integrity OK: {} files match MANIFEST.sha256.".format(checked))
        return 0
    command, args = argv[0], argv[1:]
    if command not in COMMANDS:
        print("geo: unknown command '{}'".format(command), file=sys.stderr)
        print("Run 'geo --help' to see available commands: {}".format(
            ", ".join(COMMANDS)), file=sys.stderr)
        return 2

    script = BUNDLE_ROOT / COMMANDS[command][0]
    if not script.is_file():
        print("geo: script not found: {}".format(script), file=sys.stderr)
        print("Keep geo.py in the bundle root, next to the skill/ folder.",
              file=sys.stderr)
        return 2

    # Inherit stdin/stdout/stderr so output, prompts and exit code pass
    # through exactly as if the script was run directly.
    try:
        completed = subprocess.run([sys.executable, str(script)] + args)
    except KeyboardInterrupt:
        return 130
    return completed.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
