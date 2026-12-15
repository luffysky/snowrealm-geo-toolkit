# AI 가시성 감사 리포트 — {{site}}

- **대상 사이트:** {{site}}
- **감사일:** {{date}}
- **종합 점수:** {{score}} / 100
- **감사 범위:** {{pages_audited}}개 페이지（메인 페이지 및 주요 페이지）
- **작성:** {{author}}

> 이 리포트는 기존 검색（SEO）과 AI 검색·AI 답변（GEO）양쪽에서 "발견되고, 이해되고, 인용되기 쉬운" 상태인지를 평가한 것입니다.

## 핵심 요약

{{executive_summary}}

<!-- 작성 요령（2~4문장）:
     - 현재 상태를 한마디로（예: "기술적 기반은 탄탄하지만 AI 크롤러가 본문을 읽지 못하고 있음"）
     - 영향이 가장 큰 문제 1~2가지
     - 먼저 착수할 개선과 기대할 수 있는 변화（순위·인용 보장은 쓰지 않음）
-->

**최우선 과제 3가지:**

1. {{top_priority_1}}
2. {{top_priority_2}}
3. {{top_priority_3}}

## 점수 개요

| 카테고리 | 점수 | 평가 | 한줄 코멘트 |
|---|---:|---|---|
| **종합** | **{{score}} / 100** | {{overall_grade}} | {{overall_comment}} |
| 크롤링 가능 여부·AI 접근 | {{score_crawlability}} / 100 | {{grade_crawlability}} | {{comment_crawlability}} |
| 온페이지 SEO | {{score_onpage}} / 100 | {{grade_onpage}} | {{comment_onpage}} |
| 구조화 데이터·엔티티 | {{score_structured_data}} / 100 | {{grade_structured_data}} | {{comment_structured_data}} |
| 콘텐츠 발췌 용이성 | {{score_extractability}} / 100 | {{grade_extractability}} | {{comment_extractability}} |
| 기술적 기본 사항 | {{score_technical}} / 100 | {{grade_technical}} | {{comment_technical}} |

카테고리 설명:

- **크롤링 가능 여부·AI 접근** — robots.txt가 AI 크롤러（GPTBot, ClaudeBot, PerplexityBot 등）를 어떻게 다루는지, llms.txt 유무, 사이트맵 상태.
- **온페이지 SEO** — title, meta description, 제목 구조（h1~h3）, 내부 링크, 이미지 alt 등.
- **구조화 데이터·엔티티** — JSON-LD 유무와 정확성. 조직·제품·FAQ 등이 기계가 읽을 수 있는 형태로 명시되어 있는지.
- **콘텐츠 발췌 용이성** — 결론이 맨 앞에 있는지, 제목이 질문형인지, 목록·표·수치가 AI에 인용되기 좋은 형태인지.
- **기술적 기본 사항** — HTTPS, 상태 코드, 리다이렉트, canonical, 모바일 표시, 페이지 속도 기본 항목.

## 지적 사항（심각도별）

### 🔴 심각도: 높음（방치하면 AI·검색에서 안 보이거나 오해받음）

#### {{finding_high_1_title}}

- **대상:** {{finding_high_1_target}}
- **현재 상태:** {{finding_high_1_current}}
- **영향:** {{finding_high_1_impact}}
- **권장 조치:** {{finding_high_1_fix}}

#### {{finding_high_2_title}}

- **대상:** {{finding_high_2_target}}
- **현재 상태:** {{finding_high_2_current}}
- **영향:** {{finding_high_2_impact}}
- **권장 조치:** {{finding_high_2_fix}}

### 🟡 심각도: 중간（개선하면 이해·인용 가능성이 올라감）

#### {{finding_medium_1_title}}

- **대상:** {{finding_medium_1_target}}
- **현재 상태:** {{finding_medium_1_current}}
- **영향:** {{finding_medium_1_impact}}
- **권장 조치:** {{finding_medium_1_fix}}

#### {{finding_medium_2_title}}

- **대상:** {{finding_medium_2_target}}
- **현재 상태:** {{finding_medium_2_current}}
- **영향:** {{finding_medium_2_impact}}
- **권장 조치:** {{finding_medium_2_fix}}

### 🟢 심각도: 낮음（여유 있을 때）

- {{finding_low_1}}
- {{finding_low_2}}
- {{finding_low_3}}

### ✅ 잘되어 있는 점（유지하세요）

- {{strength_1}}
- {{strength_2}}
- {{strength_3}}

## 우선순위별 개선 계획

### 바로 할 수 있는 것（퀵 윈: 몇 시간~1일）

| # | 조치 내용 | 대상 | 기대 효과 |
|---|---|---|---|
| 1 | {{quick_win_1}} | {{quick_win_1_target}} | {{quick_win_1_effect}} |
| 2 | {{quick_win_2}} | {{quick_win_2_target}} | {{quick_win_2_effect}} |
| 3 | {{quick_win_3}} | {{quick_win_3_target}} | {{quick_win_3_effect}} |

### 구조적 개선（1~수 주）

| # | 조치 내용 | 대상 | 기대 효과 |
|---|---|---|---|
| 1 | {{structural_1}} | {{structural_1_target}} | {{structural_1_effect}} |
| 2 | {{structural_2}} | {{structural_2_target}} | {{structural_2_effect}} |
| 3 | {{structural_3}} | {{structural_3_target}} | {{structural_3_effect}} |

### 콘텐츠 개선（지속적으로）

| # | 조치 내용 | 대상 | 기대 효과 |
|---|---|---|---|
| 1 | {{content_fix_1}} | {{content_fix_1_target}} | {{content_fix_1_effect}} |
| 2 | {{content_fix_2}} | {{content_fix_2_target}} | {{content_fix_2_effect}} |
| 3 | {{content_fix_3}} | {{content_fix_3_target}} | {{content_fix_3_effect}} |

## 그대로 붙여넣을 수 있는 스니펫

아래는 이번 감사 결과를 바탕으로 생성한, 복사해서 바로 쓸 수 있는 코드입니다. 적용 전에 내용（회사명, URL, 연락처 등）이 맞는지 꼭 확인하세요.

### robots.txt（AI 크롤러 정책: {{robots_preset}}）

```text
{{robots_txt_snippet}}
```

### llms.txt

```markdown
{{llms_txt_snippet}}
```

### 구조화 데이터（JSON-LD）

```html
<script type="application/ld+json">
{{schema_jsonld_snippet}}
</script>
```

### meta 태그 수정안

```html
{{meta_tags_snippet}}
```

## 다음 단계

1. {{next_step_1}}
2. {{next_step_2}}
3. 개선 반영 후 재감사해 점수 변화 확인（권장: {{reaudit_timing}}）.

---

### 감사 전제와 한계

- 이 리포트는 {{date}} 기준으로 크롤러에게 보이는 상태를 측정한 것입니다. JavaScript로 렌더링되는 콘텐츠는, 대부분의 AI 크롤러가 JS를 실행하지 않는 실제 동작에 맞춰 서버가 반환하는 HTML 내용으로 평가합니다.
- 점수는 개선 우선순위를 정하기 위한 기준이며, 검색 순위 상승이나 AI 답변 인용을 보장하지 않습니다.
- llms.txt는 아직 자리 잡아 가는 관행으로, 지원 여부와 효과는 AI 서비스마다 다릅니다.
- 구조화 데이터와 meta 태그 스니펫은 적용 전에 회사의 공식 정보와 일치하는지 확인하세요. 실제와 다른 구조화 데이터는 오히려 평가를 떨어뜨릴 수 있습니다.
