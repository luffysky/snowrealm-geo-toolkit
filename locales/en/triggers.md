# Example trigger phrases (English)

You do not need special commands or keywords. Just ask your agent in your own words — phrases like the ones below are enough for it to pick the right skill. The agent should reply, explain findings, and write any report in the language you used, even though the scripts' command-line flags and JSON keys stay in English.

## ai-visibility-audit — SEO + GEO audit

- "Audit https://YOUR-SITE-URL for SEO and AI search visibility, and give me a score."
- "Why doesn't ChatGPT / Perplexity ever mention our website? Can you check what's wrong?"
- "Run an AI visibility audit on our site and write it up as a report I can send to the client."
- "Check whether AI search engines can actually read our pages, and tell me what to fix first."

## ai-robots-manager — robots.txt AI-crawler policy

- "Update our robots.txt so AI search engines can crawl us, but AI training bots can't."
- "Block all AI crawlers from our site in robots.txt."
- "Are we accidentally blocking GPTBot or ClaudeBot? Fix our robots.txt so AI tools can find us."
- "Set our AI crawler policy to search-only and show me the robots.txt before I deploy it."

## llms-txt-generator — llms.txt

- "Generate an llms.txt file for https://YOUR-SITE-URL."
- "Create an llms.txt that points AI assistants to our pricing, docs, and support pages."
- "We don't have an llms.txt yet — make one from our sitemap and show me what's in it."

## schema-generator — JSON-LD structured data

- "Add schema markup for our company so Google and AI tools know who we are."
- "Generate FAQ schema in JSON-LD for this page, ready to paste into the head."
- "Create product structured data for this item, with price and availability."
- "Look at https://YOUR-SITE-URL and generate the JSON-LD it's missing."

## answer-ready-content — extractability score and rewrite

- "Score this article on how easily AI assistants can quote it, and suggest rewrites."
- "Rewrite our pricing page so an AI can pull a clear, direct answer from it."
- "Why would an AI skip over this page? Check its extractability and fix the weak parts."
- "Turn this long blog post into something answer-ready: clear headings, direct answers up top."

## Full workflow

- "Do the whole GEO pass on https://YOUR-SITE-URL: audit it, fix robots.txt, generate llms.txt and schema, improve the key pages, then re-audit and show me the before/after scores."

## Language note

Ask in English and the agent answers and reports in English, using `report-template.md` from this language pack. The underlying scripts are the same in every language; only the documentation, templates, and report output are localized.
