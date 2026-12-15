# GEO Toolkit — AI 可见度工具包

这是一套包含五个 agent 技能（skill）的工具包，帮助你检查并提升网站的可见度：一是传统搜索（SEO），二是 AI 回答中的可见度（GEO，即生成式引擎优化——让 AI 搜索引擎和 AI 助手能找到、读懂并愿意引用你的网站）。

所有工具都在本地运行，脚本只使用 Python 3 标准库：**不需要 API 密钥、不需要 `pip install`、不需要注册账号。** 你的 agent（Claude Code、Codex、Cursor 等）负责运行脚本、解读结果，并为你写好报告。

## CLI — 不用 agent，直接在终端运行

五个工具也可以用同一个 CLI 直接跑，零安装：

```bash
python3 geo.py audit https://YOUR-SITE-URL --md report.md
py -3 geo.py audit https://YOUR-SITE-URL --md report.md   # Windows
geo audit https://YOUR-SITE-URL                           # 运行 install.ps1 / install.sh 后
```

把 `YOUR-SITE-URL` 换成你要检查的网站地址。

命令：`geo audit <网址>`、`geo robots --preset search-only`、
`geo llms <网址>`、`geo schema --from-url <网址>`、`geo content <文件|网址>`。
`geo --help` 查看命令列表，`geo <命令> --help` 查看各命令选项。
可选的 `install.ps1` / `install.sh` 会在 `~/.local/bin` 创建 `geo`
启动器，之后在任何文件夹都能直接输入 `geo`。

## 五个技能一览

| 技能 | 用途 | 主要产出 |
| --- | --- | --- |
| `ai-visibility-audit` | 网站 SEO + GEO 检查，按五大类别给出 0–100 分 | JSON 数据 + 可直接交付客户的 Markdown 报告 |
| `ai-robots-manager` | 用默认预置方案（`open`、`search-only`、`closed`）生成或合并 `robots.txt` 中的 AI 爬虫规则 | 可直接部署的 `robots.txt` |
| `llms-txt-generator` | 生成 `llms.txt`，引导 AI 工具快速找到你最重要的页面 | 可直接部署的 `llms.txt` |
| `schema-generator` | 根据配置文件或现有页面生成 Schema.org 结构化数据（JSON-LD） | 可直接粘贴的 `<script type="application/ld+json">` 代码块 |
| `answer-ready-content` | 评估页面或文章被 AI 系统提取、引用的难易程度，并给出改写建议 | 可提取性分数 + 具体的改写建议 |

## 安装方法

把五个技能文件夹复制到你的 agent 的技能目录：

| Agent | 复制目标位置 |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| Cursor | 你的 Cursor 技能文件夹 |

每个技能文件夹请完整保留（包括 `SKILL.md`、`scripts/`，以及 `references/`、`examples/` 等子文件夹）。你的电脑需要有 Python 3，其他什么都不用另外安装。安装完成后点击 agent 的技能列表，确认五个技能都已出现。

## 推荐流程

1. **检查** — 先运行 `ai-visibility-audit`，拿到基准分数和按优先级排序的问题清单。
2. **爬虫策略** — 决定 AI 爬虫可以如何访问网站，再用 `ai-robots-manager` 设置规则（`open` = 允许 AI 爬虫；`search-only` = 只允许 AI 搜索／索引爬虫，不允许训练爬虫；`closed` = 屏蔽 AI 爬虫）。
3. **llms.txt** — 用 `llms-txt-generator` 生成 `llms.txt`，让 AI 工具能快速找到你的重点页面。
4. **结构化数据** — 用 `schema-generator` 加上 JSON-LD，让机器能识别你的公司、产品、文章和常见问题。
5. **内容调整** — 对重要页面运行 `answer-ready-content`，按建议改写，让答案容易被提取和引用；如果页面以视频为主，也要补上文字说明，否则 AI 几乎读不到内容。
6. **再次检查** — 重新运行检查并对比分数，确认修改确实生效。

## 命令示例

平时你只要用自然语言让 agent 处理即可（示例说法见 `triggers.md`），agent 会替你运行这些命令。如果想自己运行，请在工具包根目录下操作：

### macOS / Linux

```bash
# 1. 网站检查（JSON 数据 + Markdown 报告）
python3 skill/ai-visibility-audit/scripts/audit.py https://YOUR-SITE-URL --out report.json --md report.md

# 2. 用 search-only 方案生成 robots.txt，并与线上现有文件合并
python3 skill/ai-robots-manager/scripts/manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt

# 3. 生成 llms.txt
python3 skill/llms-txt-generator/scripts/generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt

# 4. 根据现有页面生成 JSON-LD 结构化数据（也可以改用 --config schema.json）
python3 skill/schema-generator/scripts/generate_schema.py --from-url https://YOUR-SITE-URL --out schema.html

# 5. 评估页面或文章的答案可提取性
python3 skill/answer-ready-content/scripts/check_extractability.py article.md --md extractability.md
```

### Windows

把 `python3` 换成 `py -3` 即可：

```bat
py -3 skill\ai-visibility-audit\scripts\audit.py https://YOUR-SITE-URL --out report.json --md report.md
py -3 skill\ai-robots-manager\scripts\manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt
py -3 skill\llms-txt-generator\scripts\generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt
py -3 skill\schema-generator\scripts\generate_schema.py --from-url https://YOUR-SITE-URL --out schema.html
py -3 skill\answer-ready-content\scripts\check_extractability.py article.md --md extractability.md
```

把 `https://YOUR-SITE-URL` 换成你要检查的网站地址。任何脚本加上 `--help` 都能查看全部选项（例如检查工具和 llms.txt 生成器的 `--max-pages`）。点击报告或配置文件中的链接之前，请先确认网址无误。

## 如实说明的局限

- **不保证排名，也不保证被引用。** 这套工具测量并改善的是搜索引擎和 AI 系统所依据的技术与内容信号；没有人能承诺具体排名，或保证 AI 助手一定会引用你。曝光渠道再多，内容质量和网站本身的权威性依然是关键。
- **用 JavaScript 渲染的内容，会按爬虫实际看到的样子测量。** 脚本会像爬虫一样抓取页面，不会执行网站的 JavaScript。如果重要内容要等浏览器运行脚本后才出现，检查结果会如实报告“爬虫看不到”——这正是爬虫的实际视角。
- **`llms.txt` 是新兴约定，还不是正式标准。** 有些 AI 工具会读取它，很多还不会。加上它成本低、没有副作用，但请把它当成友好的路标，而不是冲排名的手段。
- 分数是帮助你排定修改优先级的诊断工具，不是任何搜索引擎或 AI 服务商给出的官方评级。

## 语言包说明

这个文件夹是简体中文（中国大陆）语言包，只本地化文档、客户报告模板（`report-template.md`）和触发说法示例（`triggers.md`）。脚本本身是所有语言共用的：命令行参数和 JSON 字段名保持英文，因此无论使用哪个语言包，测量结果都一致。用中文向 agent 提问时，agent 应当用中文回复并撰写报告，套用这个语言包的模板。
