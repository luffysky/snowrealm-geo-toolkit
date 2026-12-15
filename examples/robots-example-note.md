# Example note

`robots-search-only-example.txt` was generated on 2026-12-15 with:

```bash
python3 scripts/manage_ai_robots.py --preset search-only \
  --url https://blue-noren-sushi.vercel.app \
  --out examples/robots-search-only-example.txt
```

Source check: `https://blue-noren-sushi.vercel.app/robots.txt` returned
HTTP 404 at generation time — the site had no robots.txt — so the script
started from empty (as its stderr summary reported) and all 9 AI-bot
groups were "added". The example is a generated file for that site, not
a file currently deployed there. On a site that already has a
robots.txt, the same command merges into the existing rules instead.
