# GEO Toolkit — AI Visibility Bundle（日本語パック）

検索エンジンだけでなく、ChatGPT や Perplexity、Google の AI Overview のような AI 検索・AI 回答でも「見つけてもらい、引用されやすい」サイトにするための、エージェント用スキル5点セットです。

従来の SEO チェックに加えて、AI クローラーのアクセス可否、構造化データ、llms.txt、AI が抜き出して引用しやすいコンテンツの書き方までを一通りカバーします。スクリプトはすべて Python 3 の標準ライブラリのみで動作します。API キーは不要で、`pip install` も要りません。

## CLI — エージェントなしで直接実行

5つのツールは統一CLIからも直接実行できます。インストール不要です。

```bash
python3 geo.py audit https://YOUR-SITE-URL --md report.md
py -3 geo.py audit https://YOUR-SITE-URL --md report.md   # Windows
geo audit https://YOUR-SITE-URL                           # install.sh / install.ps1 実行後
```

`YOUR-SITE-URL` は、チェックしたいサイトのURLに置き換えてください。

コマンド：`geo audit <URL>`、`geo robots --preset search-only`、
`geo llms <URL>`、`geo schema --from-url <URL>`、`geo content <ファイル|URL>`。
`geo --help` で一覧、`geo <コマンド> --help` で各オプションを確認できます。
任意の `install.sh` / `install.ps1` を実行すると `~/.local/bin` に
`geo` シムが作られ、どのフォルダからでも `geo` と打てるようになります。

## 収録スキル（5点）

| スキル | できること | 主な出力 |
|---|---|---|
| `ai-visibility-audit` | SEO + GEO の総合監査。サイトをクロールして0〜100点で採点し、クライアントにそのまま渡せるレポートを作成 | スコア、カテゴリ別評価、優先度付きの改善リスト |
| `ai-robots-manager` | robots.txt の AI クローラー向けポリシーをプリセットで生成・マージ（`open` / `search-only` / `closed`） | robots.txt |
| `llms-txt-generator` | サイトの主要ページを読み取り、AI 向けの案内ファイル llms.txt を生成 | llms.txt |
| `schema-generator` | Organization、FAQ、Article、Product などの JSON-LD 構造化データを生成 | `<script type="application/ld+json">` スニペット |
| `answer-ready-content` | 記事が AI に抜き出されて引用されやすいかを採点（extractability score）し、書き直し案を提示 | スコア、指摘、リライト案 |

## インストール

スキルフォルダ（`skill/` 配下の5フォルダ）を、お使いのエージェントのスキル置き場にコピーするだけです。

- **Claude Code:** `~/.claude/skills/`
- **Codex:** `~/.codex/skills/`
- **Cursor:** Cursor のスキルフォルダ

```bash
# macOS / Linux（Claude Code の例）
cp -r skill/ai-visibility-audit skill/ai-robots-manager skill/llms-txt-generator \
      skill/schema-generator skill/answer-ready-content ~/.claude/skills/
```

```powershell
# Windows（PowerShell、Claude Code の例）
Copy-Item -Recurse skill\ai-visibility-audit, skill\ai-robots-manager, `
  skill\llms-txt-generator, skill\schema-generator, skill\answer-ready-content `
  "$env:USERPROFILE\.claude\skills\"
```

前提条件は Python 3 のみです。外部パッケージも API キーも不要です。

## 推奨ワークフロー

1. **監査** — `ai-visibility-audit` で現状を採点し、弱いカテゴリを把握する
2. **robots ポリシー** — `ai-robots-manager` で AI クローラーをどこまで許可するか決める
3. **llms.txt** — `llms-txt-generator` で AI 向けの案内ファイルを用意する
4. **構造化データ** — `schema-generator` で JSON-LD を追加し、エンティティ情報を明示する
5. **コンテンツ改善** — `answer-ready-content` で主要記事を「引用されやすい」形に整える
6. **再監査** — もう一度監査して、スコアの変化を確認する

## コマンド例

### macOS / Linux

```bash
# 1. 監査（JSON + Markdown レポート）
python3 skill/ai-visibility-audit/scripts/audit.py https://YOUR-SITE-URL --out report.json --md report.md

# 2. robots.txt（AI 検索のみ許可する search-only プリセット）
python3 skill/ai-robots-manager/scripts/manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt

# 3. llms.txt の生成
python3 skill/llms-txt-generator/scripts/generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt

# 4. 構造化データ（既存ページから生成）
python3 skill/schema-generator/scripts/generate_schema.py --from-url https://YOUR-SITE-URL

# 5. コンテンツの抜き出しやすさチェック
python3 skill/answer-ready-content/scripts/check_extractability.py article.md --md extractability.md
```

### Windows

Windows では `python3` が無いことが多いので、`py -3` を使ってください。

```powershell
py -3 skill\ai-visibility-audit\scripts\audit.py https://YOUR-SITE-URL --out report.json --md report.md
py -3 skill\ai-robots-manager\scripts\manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt
py -3 skill\llms-txt-generator\scripts\generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt
py -3 skill\schema-generator\scripts\generate_schema.py --from-url https://YOUR-SITE-URL
py -3 skill\answer-ready-content\scripts\check_extractability.py article.md --md extractability.md
```

普段はコマンドを直接打つ必要はありません。エージェントに「このサイトを監査して」と頼めば、スキルが自動でスクリプトを実行します。言い方の例は [`triggers.md`](triggers.md) を参照してください。

## 正直な限界（できること・できないこと）

- **順位や引用は保証しません。** このツールは「AI や検索エンジンに見つけてもらいやすく、理解されやすくする」ための土台を整えるものです。検索順位の上昇や AI 回答での引用を約束するものではありません。
- **JavaScript で描画されるコンテンツは、クローラーに見える姿で計測します。** 多くの AI クローラーは JS を実行しないため、クライアントサイドレンダリングだけの本文は「無いもの」として評価されます。これは不具合ではなく、クローラーの実態に合わせた計測です。
- **llms.txt はまだ発展途上の慣習です。** 対応する AI サービスは増えていますが、標準仕様として確定したものではなく、効果もサービスごとに異なります。置いて損はないが、過度な期待はしないでください。
- スコアは改善の優先順位を決めるための目安です。点数そのものより、指摘の中身と順番が重要です。

## 言語パックについて

このフォルダは日本語パックです。ドキュメント、レポートテンプレート（[`report-template.md`](report-template.md)）、依頼フレーズ集（[`triggers.md`](triggers.md)）が日本語化されています。

スクリプトの CLI オプションや JSON のキー名は英語のままです（互換性のため）。言語パックがローカライズするのは、ドキュメント・テンプレート・レポートの出力文面だけです。エージェントには日本語で話しかけて構いません。レポートも日本語で作成されます。
