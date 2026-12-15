# AI 曝光健檢報告 — {{site}}

- **網站：** {{site}}
- **健檢日期：** {{date}}
- **抽樣頁面數：** {{pages_sampled}}
- **報告製作：** {{prepared_by}}
- **總分：** {{score}} / 100

> 範本使用方式：把所有 `{{placeholder}}` 換成健檢結果的實際數值，不適用的列或段落直接刪除，文末的誠實限制說明請保留。分數範圍 0–100，分數越高越好。

## 執行摘要

{{executive_summary}}

用二到四句話說明：這個網站目前在搜尋引擎與 AI 助理眼中的曝光狀況如何、最大的阻礙是什麼、完成下方最優先的修正後預期改善最多的是哪一塊。範例寫法：「網站可正常被爬取，基礎設定大致健全，但目前 AI 爬蟲被封鎖，重點頁面也缺少結構化資料，AI 助理幾乎沒有可靠素材可以引用。開放存取並補上結構化資料，是效益最高的兩個起點。」

**最優先的三件事**

1. {{priority_1}}
2. {{priority_2}}
3. {{priority_3}}

## 分數總覽

| 類別 | 分數（0–100） | 涵蓋範圍 |
| --- | ---: | --- |
| **總分** | **{{score}}** | 下列五大類別的加權結果 |
| 可爬取性與 AI 存取 | {{score_crawlability}} | robots.txt 對搜尋與 AI 爬蟲的規則、網站地圖、可索引狀態 |
| 頁面 SEO | {{score_on_page_seo}} | 標題、meta 描述、標題層級、canonical 標籤、站內連結 |
| 結構化資料與實體辨識 | {{score_structured_data}} | JSON-LD 結構化資料、公司／產品／文章的身分資訊、sameAs 連結 |
| 內容擷取度 | {{score_extractability}} | 直接給答案、標題清楚、善用清單與表格、事實與定義可直接引用 |
| 技術基礎 | {{score_technical}} | HTTPS、狀態碼、轉址、行動版 viewport、頁面重量相關訊號 |

分數對照：90–100 優秀、75–89 良好、60–74 普通、40–59 需要改善、40 以下嚴重。

## 依嚴重程度列出的發現

### 嚴重 — 最先處理

會阻擋爬取、索引或 AI 存取，或讓重點頁面完全看不到的問題。

- **{{finding_title}}** — {{finding_detail}} 受影響頁面：{{affected_pages}}。修正方式：{{finding_fix}}。

### 高

明顯降低搜尋引擎與 AI 系統理解或引用網站能力的問題。

- **{{finding_title}}** — {{finding_detail}} 受影響頁面：{{affected_pages}}。修正方式：{{finding_fix}}。

### 中

值得在日常維護中順手修好；每一項都有幫助，但都不至於造成阻擋。

- **{{finding_title}}** — {{finding_detail}} 受影響頁面：{{affected_pages}}。修正方式：{{finding_fix}}。

### 低／細節優化

小幅改善與一致性整理。

- **{{finding_title}}** — {{finding_detail}} 修正方式：{{finding_fix}}。

### 已經做得不錯的地方

- {{strength_1}}
- {{strength_2}}
- {{strength_3}}

## 依優先順序排列的修正計畫

### 快速見效（一小時內可完成，不需改版）

| # | 修正項目 | 位置 | 預期效果 |
| --- | --- | --- | --- |
| 1 | {{quick_win_1}} | {{quick_win_1_where}} | {{quick_win_1_effect}} |
| 2 | {{quick_win_2}} | {{quick_win_2_where}} | {{quick_win_2_effect}} |
| 3 | {{quick_win_3}} | {{quick_win_3_where}} | {{quick_win_3_effect}} |

### 結構性修正（版型、設定、網站架構）

| # | 修正項目 | 位置 | 預期效果 |
| --- | --- | --- | --- |
| 1 | {{structural_1}} | {{structural_1_where}} | {{structural_1_effect}} |
| 2 | {{structural_2}} | {{structural_2_where}} | {{structural_2_effect}} |
| 3 | {{structural_3}} | {{structural_3_where}} | {{structural_3_effect}} |

### 內容修正（改寫與新增素材）

| # | 修正項目 | 頁面 | 預期效果 |
| --- | --- | --- | --- |
| 1 | {{content_1}} | {{content_1_pages}} | {{content_1_effect}} |
| 2 | {{content_2}} | {{content_2_pages}} | {{content_2_effect}} |
| 3 | {{content_3}} | {{content_3_pages}} | {{content_3_effect}} |

建議順序：先完成快速見效的項目，重新健檢一次，再依預期效果安排結構性與內容修正。每完成一批就重新健檢，才能把分數變化歸因到具體的修正。

## 可直接貼上的片段

依指示把下列片段貼上網站即可；貼上前請先把殘留的 `{{placeholder}}` 換掉，並核對名稱、網址與事實資料是否正確。點選部署位置的連結前，也請再次確認指向正確的網站。

### robots.txt（AI 爬蟲政策：{{robots_preset}}）

```text
{{robots_txt_snippet}}
```

部署在 `{{site}}/robots.txt`，請與現有規則合併，不要覆蓋仍需要的舊規則。

### llms.txt

```markdown
{{llms_txt_snippet}}
```

部署在 `{{site}}/llms.txt`。

### JSON-LD 結構化資料

```html
<script type="application/ld+json">
{{schema_json_ld}}
</script>
```

貼到 {{schema_target_pages}} 的 `<head>` 區塊。發布前請對照線上網站核對事實資料（名稱、標誌、聯絡方式、價格、日期）。

### 標題／meta 描述改寫建議

| 頁面 | 目前寫法 | 建議寫法 |
| --- | --- | --- |
| {{page_1}} | {{page_1_current}} | {{page_1_suggested}} |
| {{page_2}} | {{page_2_current}} | {{page_2_suggested}} |

### 答案友善改寫範例

**頁面：** {{rewrite_page}}

改寫前：{{rewrite_before}}

改寫後：{{rewrite_after}}

## 後續步驟

1. {{next_step_1}}
2. {{next_step_2}}
3. 於 {{reaudit_date}} 再次健檢，與本次基準（總分 {{score}} / 100）比較。

---

## 本報告的誠實限制說明

本報告量測的是搜尋引擎與 AI 系統用來找到、理解與引用網站的技術與內容訊號。它**不保證**任何搜尋排名、流量水準，或 AI 助理一定會引用貴站——這些結果取決於各服務商的系統，以及本健檢範圍以外的因素。頁面是以爬蟲抓取的方式取得，不執行 JavaScript，因此要等瀏覽器執行腳本才出現的內容，會以爬蟲實際看到的樣子回報。`llms.txt` 是新興慣例，有些 AI 工具會讀取、有些還不會；它是友善的路標，不是衝排名的手段。分數是協助排序修正優先順序的診斷工具，不是任何搜尋引擎或 AI 服務商給的官方評等。
