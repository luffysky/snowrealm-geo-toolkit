# Maintenance guide / 維護流程 / 维护流程

How this toolkit is maintained, and how buyer reports are handled.
Updates may be released from time to time; **no update frequency,
feature, or support period is promised.** If an update is released,
re-download it from the store where you bought it and check
`CHANGELOG.md`.

## The five steps

1. **Retro （復盤 / 复盘）** — After each release or buyer report,
   write down what happened: symptom, edition, version
   (`geo.py --version`), OS/agent, exact command, full error text.
   Never ask buyers for passwords, API keys, or license keys beyond
   the Studio key subject line used for priority support.
2. **Layer triage （分層判斷 / 分层判断）** — Decide which layer is
   wrong before editing anything:
   - *Description layer*: skill not triggering, or triggering for the
     wrong task → fix the SKILL.md `description` (single-line YAML,
     ≤1024 chars, keep the "Not for … use X instead" disambiguation).
   - *Workflow layer*: right skill, wrong steps/order → fix the
     SKILL.md body; keep it short, move detail into `references/`.
   - *Script layer*: wrong numbers, crashes, bad output → fix the
     Python script and add a regression test; scores must stay
     computed by code, never estimated by the agent.
   - *Docs layer*: correct behavior, confusing words → fix README /
     tier docs; Traditional Chinese = Taiwan wording, Simplified
     Chinese = mainland wording, written separately.
3. **Rewrite （改寫 / 改写）** — Smallest change that fixes the layer.
   Do not add promises (update cadence, rankings, citations, SLAs)
   while fixing bugs.
4. **Test （測試 / 测试）** — Run the offline test suites, re-run the
   failing case, and smoke-test every package (unzip,
   `geo.py --help`, `geo.py verify-package`). A fix that breaks
   another edition is not done.
5. **Archive （歸檔 / 归档）** — Bump the version, add a CHANGELOG
   entry describing the change honestly, rebuild all packages,
   recompute MANIFEST.sha256 and the release SHA256SUMS, keep the
   previous version's zips. Never ship private keys, buyer keys, or
   test keys inside a package.

## Buyer reports

Reply through the store where the buyer purchased (Gumroad message /
SkillPay / Taobao order). Ask for edition, version, OS/agent, exact
command and error text. Confirm whether the issue reproduces before
promising a fix or a date; if it is a known honest limit (JS render
needs local Chrome, PDF font substitution, local-only scheduling),
say so plainly instead of implying a coming fix.

## Version numbers

`MAJOR.MINOR.PATCH`: PATCH = bug fixes and doc/trigger wording,
MINOR = new commands or skills, MAJOR = breaking changes to commands
or output formats. The version printed by `geo.py --version`, the
README header, the zip filename and the CHANGELOG entry must always
agree.

## 繁體中文摘要（台灣用詞）

維護五步：復盤（記錄症狀、版本、指令、錯誤訊息）→ 分層判斷
（description／流程／腳本／文件哪一層出問題）→ 改寫（最小修改，
不順手加承諾）→ 測試（離線測試全跑＋每包解壓煙霧測試）→ 歸檔
（升版號、寫 CHANGELOG、重打包、重算校驗碼、保留舊版）。
買家回報走購買通路回覆，先確認能否重現再談修復，不承諾日期。
更新可能不定期發布，不保證頻率、功能或支援期間。

## 简体中文摘要（大陆用词）

维护五步：复盘（记录症状、版本、命令、错误信息）→ 分层判断
（description／流程／脚本／文档哪一层出问题）→ 改写（最小修改，
不顺手加承诺）→ 测试（离线测试全跑＋每包解压冒烟测试）→ 归档
（升版本号、写 CHANGELOG、重新打包、重算校验码、保留旧版）。
买家反馈走购买渠道回复，先确认能否复现再谈修复，不承诺日期。
更新可能不定期发布，不保证频率、功能或支持期限。
