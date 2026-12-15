# AI 可視性監査レポート — {{site}}

- **対象サイト:** {{site}}
- **監査日:** {{date}}
- **総合スコア:** {{score}} / 100
- **監査範囲:** {{pages_audited}} ページ（トップページおよび主要ページ）
- **作成:** {{author}}

> このレポートは、従来の検索（SEO）と AI 検索・AI 回答（GEO）の両方で「見つけてもらい、理解され、引用されやすい」状態になっているかを評価したものです。

## エグゼクティブサマリー

{{executive_summary}}

<!-- 書き方の目安（2〜4文）:
     - 現状を一言で（例:「技術的な土台は堅いが、AI クローラーが本文を読めていない」）
     - 最も影響の大きい問題を1〜2点
     - まず着手すべき改善と、期待できる変化（順位や引用の保証は書かない）
-->

**最優先の3点:**

1. {{top_priority_1}}
2. {{top_priority_2}}
3. {{top_priority_3}}

## スコア概要

| カテゴリ | スコア | 評価 | ひとこと |
|---|---:|---|---|
| **総合** | **{{score}} / 100** | {{overall_grade}} | {{overall_comment}} |
| クロール可否・AI アクセス | {{score_crawlability}} / 100 | {{grade_crawlability}} | {{comment_crawlability}} |
| オンページ SEO | {{score_onpage}} / 100 | {{grade_onpage}} | {{comment_onpage}} |
| 構造化データ・エンティティ | {{score_structured_data}} / 100 | {{grade_structured_data}} | {{comment_structured_data}} |
| コンテンツの抜き出しやすさ | {{score_extractability}} / 100 | {{grade_extractability}} | {{comment_extractability}} |
| 技術的な基礎 | {{score_technical}} / 100 | {{grade_technical}} | {{comment_technical}} |

カテゴリの見方:

- **クロール可否・AI アクセス** — robots.txt が AI クローラー（GPTBot、ClaudeBot、PerplexityBot など）をどう扱っているか、llms.txt の有無、サイトマップの状態。
- **オンページ SEO** — title、meta description、見出し構造（h1〜h3）、内部リンク、画像の alt など。
- **構造化データ・エンティティ** — JSON-LD の有無と正確さ。組織・製品・FAQ などが機械可読な形で明示されているか。
- **コンテンツの抜き出しやすさ** — 結論が冒頭にあるか、見出しが質問形になっているか、リスト・表・数値が AI に引用されやすい形か。
- **技術的な基礎** — HTTPS、ステータスコード、リダイレクト、canonical、モバイル表示、ページ速度の基礎項目。

## 指摘事項（重要度別）

### 🔴 重要度：高（放置すると AI・検索から見えない／誤解される）

#### {{finding_high_1_title}}

- **対象:** {{finding_high_1_target}}
- **現状:** {{finding_high_1_current}}
- **影響:** {{finding_high_1_impact}}
- **推奨対応:** {{finding_high_1_fix}}

#### {{finding_high_2_title}}

- **対象:** {{finding_high_2_target}}
- **現状:** {{finding_high_2_current}}
- **影響:** {{finding_high_2_impact}}
- **推奨対応:** {{finding_high_2_fix}}

### 🟡 重要度：中（改善すると理解・引用のされやすさが上がる）

#### {{finding_medium_1_title}}

- **対象:** {{finding_medium_1_target}}
- **現状:** {{finding_medium_1_current}}
- **影響:** {{finding_medium_1_impact}}
- **推奨対応:** {{finding_medium_1_fix}}

#### {{finding_medium_2_title}}

- **対象:** {{finding_medium_2_target}}
- **現状:** {{finding_medium_2_current}}
- **影響:** {{finding_medium_2_impact}}
- **推奨対応:** {{finding_medium_2_fix}}

### 🟢 重要度：低（余裕があるときに）

- {{finding_low_1}}
- {{finding_low_2}}
- {{finding_low_3}}

### ✅ 良好な点（維持してください）

- {{strength_1}}
- {{strength_2}}
- {{strength_3}}

## 優先度付き改善プラン

### すぐできること（クイックウィン：数時間〜1日）

| # | 対応内容 | 対象 | 期待される効果 |
|---|---|---|---|
| 1 | {{quick_win_1}} | {{quick_win_1_target}} | {{quick_win_1_effect}} |
| 2 | {{quick_win_2}} | {{quick_win_2_target}} | {{quick_win_2_effect}} |
| 3 | {{quick_win_3}} | {{quick_win_3_target}} | {{quick_win_3_effect}} |

### 構造的な改善（1〜数週間）

| # | 対応内容 | 対象 | 期待される効果 |
|---|---|---|---|
| 1 | {{structural_1}} | {{structural_1_target}} | {{structural_1_effect}} |
| 2 | {{structural_2}} | {{structural_2_target}} | {{structural_2_effect}} |
| 3 | {{structural_3}} | {{structural_3_target}} | {{structural_3_effect}} |

### コンテンツ改善（継続的に）

| # | 対応内容 | 対象 | 期待される効果 |
|---|---|---|---|
| 1 | {{content_fix_1}} | {{content_fix_1_target}} | {{content_fix_1_effect}} |
| 2 | {{content_fix_2}} | {{content_fix_2_target}} | {{content_fix_2_effect}} |
| 3 | {{content_fix_3}} | {{content_fix_3_target}} | {{content_fix_3_effect}} |

## そのまま貼れるスニペット

以下は、今回の監査結果に基づいて生成した、コピー＆ペーストで使えるコードです。設置前に内容（社名、URL、連絡先など）が正しいか必ず確認してください。

### robots.txt（AI クローラー向けポリシー：{{robots_preset}}）

```text
{{robots_txt_snippet}}
```

### llms.txt

```markdown
{{llms_txt_snippet}}
```

### 構造化データ（JSON-LD）

```html
<script type="application/ld+json">
{{schema_jsonld_snippet}}
</script>
```

### meta タグの修正案

```html
{{meta_tags_snippet}}
```

## 次のステップ

1. {{next_step_1}}
2. {{next_step_2}}
3. 改善の反映後、再監査してスコアの変化を確認する（推奨：{{reaudit_timing}}）。

---

### 監査の前提と限界

- 本レポートは {{date}} 時点で、クローラーから見える状態を計測したものです。JavaScript で描画されるコンテンツは、多くの AI クローラーが JS を実行しない実態に合わせ、サーバーから返る HTML の内容で評価しています。
- スコアは改善の優先順位付けのための目安であり、検索順位の上昇や AI 回答での引用を保証するものではありません。
- llms.txt は発展途上の慣習であり、対応状況や効果は AI サービスごとに異なります。
- 構造化データや meta タグのスニペットは、設置前に貴社の正式な情報と一致しているかご確認ください。実態と異なる構造化データは、かえって評価を下げる場合があります。
