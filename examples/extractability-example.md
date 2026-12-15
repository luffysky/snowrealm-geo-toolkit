# Extractability report: llms.txt 是什麼？你的網站需要放嗎？

- Input: `examples/answer-ready-sample-article.md` (markdown file)
- **Score: 94/100 (grade A)**
- Word count (CJK-aware): 666

## Metrics

| Metric | Value |
|---|---|
| word_count_cjk_aware | 666 |
| headings | 5 |
| question_headings | 4 |
| question_heading_ratio | 0.8 |
| heading_hierarchy_skips | 0 |
| paragraphs | 9 |
| avg_paragraph_units | 53.4 |
| paragraphs_over_150_ratio | 0.0 |
| list_items | 4 |
| tables | 1 |
| links | 2 |
| definition_signals | 7 |
| statistic_signals | 0 |
| faq_heading | True |
| qa_pairs | 3 |
| author_signal | True |
| date_signal | True |
| first_paragraph_units | 29 |

## Findings

### [MINOR] Statistics & citations (9/15)

- Evidence: 0 number(s) with units/%; source mentions: 根據, 資料來源; 2 link(s)
- Fix: Add real, checkable numbers with their source named and linked. Never invent statistics — leave a marked placeholder instead.

### [INFO] Direct-answer opening (20/20)

- Evidence: First paragraph: 29 words/chars; definition-like sentence in first 2 paragraphs: yes (llms.txt是)
- Fix: Open with the answer itself in 1-3 sentences (what it is / the bottom line) before background or storytelling; AI answers quote the opening chunk most.

### [INFO] Heading structure & question headings (20.0/20)

- Evidence: 5 headings, 4 phrased as questions (80%), 0 hierarchy skip(s)
- Fix: Use H2/H3 headings phrased the way people ask (How…? / 如何…？), one topic per section, no skipped levels.

### [INFO] Scannable chunks (lists, tables, short paragraphs) (15.0/15)

- Evidence: 4 list items, 1 table(s); avg paragraph 53 words/chars, 0% over 150
- Fix: Break walls of text into short paragraphs; put comparisons in a table and steps/options in a list — these extract cleanly.

### [INFO] FAQ block (10/10)

- Evidence: FAQ heading: yes; Q/A pairs found: 3
- Fix: Add a short FAQ answering the real follow-up questions, each answer self-contained in 1-3 sentences.

### [INFO] Entity definitions (10/10)

- Evidence: 7 definition-like sentence(s), e.g. “llms.txt是”
- Fix: Define key terms explicitly (“X is …” / 「X 是…」) the first time they appear so an answer engine can lift the definition.

### [INFO] Author & date signals (10/10)

- Evidence: Author signal: yes; date signal: yes
- Fix: Show who wrote it and when it was published/updated (byline + date, plus meta/schema where possible) — a trust signal for both readers and answer engines.
