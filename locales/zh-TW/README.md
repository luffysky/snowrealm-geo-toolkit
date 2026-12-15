# GEO Toolkit — AI 曝光工具包

這是一組五個 agent 技能（skill）的工具包，協助你健檢並改善網站的曝光表現：一方面是傳統搜尋（SEO），另一方面是 AI 回答中的曝光（GEO，也就是生成式引擎最佳化——讓 AI 搜尋引擎與 AI 助理找得到、讀得懂，也願意引用你的網站）。

所有工具都在本機執行，腳本只使用 Python 3 標準函式庫：**不需要 API 金鑰、不需要 `pip install`、不需要註冊帳號。** 你的 agent（Claude Code、Codex、Cursor 等）會負責執行腳本、判讀結果，並替你寫好報告。

## CLI — 不用 agent，直接在終端機執行

五個工具也可以用同一個 CLI 直接跑，零安裝：

```bash
python3 geo.py audit https://YOUR-SITE-URL --md report.md
py -3 geo.py audit https://YOUR-SITE-URL --md report.md   # Windows
geo audit https://YOUR-SITE-URL                           # 執行 install.ps1 / install.sh 後
```

把 `YOUR-SITE-URL` 換成你要檢查的網站網址。

指令：`geo audit <網址>`、`geo robots --preset search-only`、
`geo llms <網址>`、`geo schema --from-url <網址>`、`geo content <檔案|網址>`。
`geo --help` 看指令清單，`geo <指令> --help` 看各指令選項。
選用的 `install.ps1` / `install.sh` 會在 `~/.local/bin` 建立 `geo`
啟動器，之後在任何資料夾都能直接打 `geo`。

## 五個技能一覽

| 技能 | 用途 | 主要產出 |
| --- | --- | --- |
| `ai-visibility-audit` | 網站 SEO + GEO 健檢，依五大類別給出 0–100 分 | JSON 資料 + 可直接交付客戶的 Markdown 報告 |
| `ai-robots-manager` | 用預設方案（`open`、`search-only`、`closed`）建立或合併 `robots.txt` 中的 AI 爬蟲規則 | 可直接部署的 `robots.txt` |
| `llms-txt-generator` | 產生 `llms.txt`，引導 AI 工具快速找到你最重要的頁面 | 可直接部署的 `llms.txt` |
| `schema-generator` | 依設定檔或既有頁面產生 Schema.org 結構化資料（JSON-LD） | 可直接貼上的 `<script type="application/ld+json">` 區塊 |
| `answer-ready-content` | 評估頁面或文章被 AI 系統擷取、引用的難易度，並提出改寫建議 | 擷取度分數 + 具體的改寫建議 |

## 安裝方式

把五個技能資料夾複製到你的 agent 的技能目錄：

| Agent | 複製目的地 |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Cursor | 你的 Cursor 技能資料夾 |

每個技能資料夾請完整保留（包含 `SKILL.md`、`scripts/`，以及 `references/`、`examples/` 等子資料夾）。你的電腦需要有 Python 3，其他什麼都不必另外安裝。

## 建議流程

1. **健檢** — 先執行 `ai-visibility-audit`，取得基準分數與依優先順序排列的問題清單。
2. **爬蟲政策** — 決定 AI 爬蟲可以如何存取網站，再用 `ai-robots-manager` 套用設定（`open` = 允許 AI 爬蟲；`search-only` = 只允許 AI 搜尋／索引爬蟲，不允許訓練爬蟲；`closed` = 封鎖 AI 爬蟲）。
3. **llms.txt** — 用 `llms-txt-generator` 產生 `llms.txt`，讓 AI 工具能快速找到你的重點頁面。
4. **結構化資料** — 用 `schema-generator` 加上 JSON-LD，讓機器能辨識你的公司、產品、文章與常見問題。
5. **內容調整** — 對重要頁面執行 `answer-ready-content`，依建議改寫，讓答案容易被擷取與引用；若頁面以影片為主，也要補上文字說明，否則 AI 幾乎讀不到內容。
6. **再次健檢** — 重新執行健檢並比較分數，確認修正確實生效。

## 指令範例

平常你只要用自然語言請 agent 處理即可（範例說法見 `triggers.md`），agent 會替你執行這些指令。若想自己執行，請在工具包根目錄下操作：

### macOS / Linux

```bash
# 1. 網站健檢（JSON 資料 + Markdown 報告）
python3 skill/ai-visibility-audit/scripts/audit.py https://YOUR-SITE-URL --out report.json --md report.md

# 2. 用 search-only 預設方案產生 robots.txt，並與線上現有檔案合併
python3 skill/ai-robots-manager/scripts/manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt

# 3. 產生 llms.txt
python3 skill/llms-txt-generator/scripts/generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt

# 4. 依既有頁面產生 JSON-LD 結構化資料（也可以改用 --config schema.json）
python3 skill/schema-generator/scripts/generate_schema.py --from-url https://YOUR-SITE-URL --out schema.html

# 5. 評估頁面或文章的答案擷取度
python3 skill/answer-ready-content/scripts/check_extractability.py article.md --md extractability.md
```

### Windows

把 `python3` 換成 `py -3` 即可：

```bat
py -3 skill\ai-visibility-audit\scripts\audit.py https://YOUR-SITE-URL --out report.json --md report.md
py -3 skill\ai-robots-manager\scripts\manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt
py -3 skill\llms-txt-generator\scripts\generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt
py -3 skill\schema-generator\scripts\generate_schema.py --from-url https://YOUR-SITE-URL --out schema.html
py -3 skill\answer-ready-content\scripts\check_extractability.py article.md --md extractability.md
```

把 `https://YOUR-SITE-URL` 換成你要檢查的網站網址。任何腳本加上 `--help` 都能看到完整選項（例如健檢與 llms.txt 產生器的 `--max-pages`）。在報告或設定檔裡點選連結前，請先確認網址無誤。

## 誠實的限制說明

- **不保證排名，也不保證被引用。** 這套工具量測並改善的是搜尋引擎與 AI 系統所依據的技術與內容訊號；沒有人能承諾特定排名，或保證 AI 助理一定會引用你。曝光通路再多，內容品質與網站本身的權威性仍然是關鍵。
- **以 JavaScript 呈現的內容，會以爬蟲實際看到的樣子量測。** 腳本會像爬蟲一樣抓取頁面，不會執行網站的 JavaScript。若重要內容要等瀏覽器執行腳本後才出現，健檢會如實回報「爬蟲看不到」——這正是爬蟲的實際視角。
- **`llms.txt` 是新興慣例，還不是正式標準。** 有些 AI 工具會讀取它，許多還不會。加上它成本低、無副作用，但請把它當成友善的路標，而不是衝排名的手段。
- 分數是協助排序修正優先順序的診斷工具，不是任何搜尋引擎或 AI 服務商給的官方評等。

## 語言包說明

這個資料夾是繁體中文（台灣）語言包，只在地化說明、客戶報告範本（`report-template.md`）與觸發說法範例（`triggers.md`）。腳本本身是所有語言共用的：指令參數與 JSON 欄位名稱維持英文，因此不論使用哪個語言包，量測結果都一致。用中文向 agent 提問時，agent 應以中文回覆並撰寫報告，套用這個語言包的範本。
