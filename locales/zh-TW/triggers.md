# 觸發說法範例（繁體中文・台灣）

不需要特殊指令或關鍵字，用你平常說話的方式請 agent 處理即可——像下面這樣的說法，就足以讓它選對技能。agent 應以你使用的語言回覆、說明發現並撰寫報告；腳本的指令參數與 JSON 欄位名稱維持英文，不影響中文溝通。

## ai-visibility-audit — SEO + GEO 健檢

- 「幫我健檢 https://YOUR-SITE-URL 的 SEO 和 AI 搜尋曝光，給我一個分數。」
- 「為什麼 ChatGPT／Perplexity 從來不提我們公司？幫我看看問題出在哪。」
- 「幫客戶網站做一次 AI 曝光健檢，寫成可以寄給客戶的報告。」
- 「確認一下 AI 搜尋引擎到底讀不讀得到我們的頁面，並告訴我先修什麼。」

## ai-robots-manager — robots.txt 的 AI 爬蟲政策

- 「調整我們的 robots.txt，讓 AI 搜尋引擎可以爬，但不要讓 AI 訓練爬蟲進來。」
- 「在 robots.txt 裡把所有 AI 爬蟲都封鎖掉。」
- 「我們是不是不小心擋到 GPTBot 或 ClaudeBot 了？修好 robots.txt，讓 AI 工具找得到我們。」
- 「把 AI 爬蟲政策設定成 search-only，部署前先把 robots.txt 給我看。」

## llms-txt-generator — llms.txt

- 「幫 https://YOUR-SITE-URL 產生一份 llms.txt。」
- 「做一份 llms.txt，把 AI 助理導向我們的價格頁、使用說明和客服頁面；有影片教學的頁面也一起列進去。」
- 「我們還沒有 llms.txt，依網站地圖幫我做一份，並讓我看看裡面寫了什麼。」

## schema-generator — JSON-LD 結構化資料

- 「幫我們公司加上結構化資料，讓 Google 和 AI 工具知道我們是誰。」
- 「幫這個頁面產生 FAQ 的 JSON-LD，要可以直接貼上 head 的版本。」
- 「幫這個產品做結構化資料，要包含價格和庫存狀態。」
- 「看看 https://YOUR-SITE-URL 缺了哪些結構化資料，幫我補齊產出來。」

## answer-ready-content — 擷取度評分與改寫

- 「評估這篇文章被 AI 助理引用的難易度，並給我改寫建議。」
- 「把我們的價格頁改寫成 AI 能直接擷取到清楚答案的版本。」
- 「AI 為什麼會跳過這個頁面？健檢一下它的擷取度，把弱的地方修好。」
- 「把這篇長文整理成答案友善的格式：標題清楚、答案放前面。」

## 完整流程

- 「幫 https://YOUR-SITE-URL 跑完整套 GEO 流程：先健檢、修 robots.txt、產生 llms.txt 和結構化資料、改善重點頁面品質，最後再健檢一次，把前後分數對照給我看。」

## 語言說明

用繁體中文提問，agent 就應以繁體中文（台灣用詞）回覆並撰寫報告，套用這個語言包的 `report-template.md`。底層腳本在所有語言都相同，在地化的只有說明、範本與報告輸出；各個曝光通路的實際成效，仍以再次健檢的分數變化為準。
