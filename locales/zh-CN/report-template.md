# AI 可见度检查报告 — {{site}}

- **网站：** {{site}}
- **检查日期：** {{date}}
- **抽样页面数：** {{pages_sampled}}
- **报告制作：** {{prepared_by}}
- **总分：** {{score}} / 100

> 模板使用方法：把所有 `{{placeholder}}` 换成检查结果的实际数值，不适用的行或章节直接删除，文末的局限说明请保留。分数范围 0–100，分数越高越好。

## 执行摘要

{{executive_summary}}

用两到四句话说明：这个网站目前在搜索引擎和 AI 助手眼中的可见度如何、最大的障碍是什么、完成下面最优先的修改后预期改善最多的是哪一块。示例写法：“网站可以正常抓取，基础设置大体健全，但目前 AI 爬虫被屏蔽，重点页面也缺少结构化数据，AI 助手几乎没有可靠素材可以引用。开放访问并补上结构化数据，是收益最高的两个起点。”

**最优先的三件事**

1. {{priority_1}}
2. {{priority_2}}
3. {{priority_3}}

## 分数总览

| 类别 | 分数（0–100） | 涵盖范围 |
| --- | ---: | --- |
| **总分** | **{{score}}** | 下面五大类别的加权结果 |
| 可抓取性与 AI 访问 | {{score_crawlability}} | robots.txt 对搜索与 AI 爬虫的规则、网站地图、可索引状态 |
| 页面 SEO | {{score_on_page_seo}} | 标题、meta 描述、标题层级、canonical 标签、站内链接 |
| 结构化数据与实体识别 | {{score_structured_data}} | JSON-LD 结构化数据、公司／产品／文章的身份信息、sameAs 链接 |
| 内容可提取性 | {{score_extractability}} | 直接给出答案、标题清晰、善用列表与表格、事实与定义可直接引用 |
| 技术基础 | {{score_technical}} | HTTPS、状态码、跳转、移动端 viewport、页面体积相关信号 |

分数对照：90–100 优秀、75–89 良好、60–74 一般、40–59 需要改进、40 以下严重。

## 按严重程度列出的问题

### 严重 — 最先处理

会阻挡抓取、索引或 AI 访问，或者让重点页面完全看不到的问题。

- **{{finding_title}}** — {{finding_detail}} 受影响页面：{{affected_pages}}。修改方法：{{finding_fix}}。

### 高

明显降低搜索引擎和 AI 系统理解或引用网站能力的问题。

- **{{finding_title}}** — {{finding_detail}} 受影响页面：{{affected_pages}}。修改方法：{{finding_fix}}。

### 中

值得在日常维护中顺手修好；每一项都有帮助，但都不至于造成阻挡。

- **{{finding_title}}** — {{finding_detail}} 受影响页面：{{affected_pages}}。修改方法：{{finding_fix}}。

### 低／细节优化

小幅改进和一致性整理。

- **{{finding_title}}** — {{finding_detail}} 修改方法：{{finding_fix}}。

### 已经做得不错的地方

- {{strength_1}}
- {{strength_2}}
- {{strength_3}}

## 按优先级排列的修改计划

### 快速见效（一小时内可完成，不需要改版）

| # | 修改项 | 位置 | 预期效果 |
| --- | --- | --- | --- |
| 1 | {{quick_win_1}} | {{quick_win_1_where}} | {{quick_win_1_effect}} |
| 2 | {{quick_win_2}} | {{quick_win_2_where}} | {{quick_win_2_effect}} |
| 3 | {{quick_win_3}} | {{quick_win_3_where}} | {{quick_win_3_effect}} |

### 结构性修改（模板、设置、网站架构）

| # | 修改项 | 位置 | 预期效果 |
| --- | --- | --- | --- |
| 1 | {{structural_1}} | {{structural_1_where}} | {{structural_1_effect}} |
| 2 | {{structural_2}} | {{structural_2_where}} | {{structural_2_effect}} |
| 3 | {{structural_3}} | {{structural_3_where}} | {{structural_3_effect}} |

### 内容修改（改写与新增素材）

| # | 修改项 | 页面 | 预期效果 |
| --- | --- | --- | --- |
| 1 | {{content_1}} | {{content_1_pages}} | {{content_1_effect}} |
| 2 | {{content_2}} | {{content_2_pages}} | {{content_2_effect}} |
| 3 | {{content_3}} | {{content_3_pages}} | {{content_3_effect}} |

建议顺序：先完成快速见效的项目，重新检查一次，再按预期效果安排结构性和内容修改。每完成一批就重新检查一次，这样才能把分数变化归因到具体的修改上。

## 可直接粘贴的代码片段

按说明把下面的片段粘贴到网站即可；粘贴前请先把残留的 `{{placeholder}}` 换掉，并核对名称、网址和事实数据是否正确。点击部署位置的链接之前，也请再次确认指向正确的网站。

### robots.txt（AI 爬虫策略：{{robots_preset}}）

```text
{{robots_txt_snippet}}
```

部署在 `{{site}}/robots.txt`，请与现有规则合并，不要覆盖仍然需要的旧规则。

### llms.txt

```markdown
{{llms_txt_snippet}}
```

部署在 `{{site}}/llms.txt`。

### JSON-LD 结构化数据

```html
<script type="application/ld+json">
{{schema_json_ld}}
</script>
```

粘贴到 {{schema_target_pages}} 的 `<head>` 区域。发布前请对照线上网站核对事实数据（名称、标志、联系方式、价格、日期）。

### 标题／meta 描述改写建议

| 页面 | 当前写法 | 建议写法 |
| --- | --- | --- |
| {{page_1}} | {{page_1_current}} | {{page_1_suggested}} |
| {{page_2}} | {{page_2_current}} | {{page_2_suggested}} |

### 答案友好改写示例

**页面：** {{rewrite_page}}

改写前：{{rewrite_before}}

改写后：{{rewrite_after}}

## 后续步骤

1. {{next_step_1}}
2. {{next_step_2}}
3. 于 {{reaudit_date}} 再次检查，与本次基准（总分 {{score}} / 100）对比。

---

## 本报告如实说明的局限

本报告测量的是搜索引擎和 AI 系统用来找到、理解和引用网站的技术与内容信号。它**不保证**任何搜索排名、流量水平，或 AI 助手一定会引用贵站——这些结果取决于各服务商的系统，以及本检查范围以外的因素。页面是以爬虫抓取的方式获取的，不执行 JavaScript，因此要等浏览器运行脚本才出现的内容，会按爬虫实际看到的样子报告。`llms.txt` 是新兴约定，有些 AI 工具会读取、有些还不会；它是友好的路标，不是冲排名的手段。分数是帮助排定修改优先级的诊断工具，不是任何搜索引擎或 AI 服务商给出的官方评级。
