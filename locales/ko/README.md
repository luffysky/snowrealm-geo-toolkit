# GEO Toolkit — AI Visibility Bundle（한국어 팩）

검색엔진뿐 아니라 ChatGPT, Perplexity, Google AI Overview 같은 AI 검색·AI 답변에서도 "발견되고, 인용되기 쉬운" 사이트로 만들기 위한 에이전트용 스킬 5종 세트입니다.

기존 SEO 점검에 더해 AI 크롤러 접근 정책, 구조화 데이터, llms.txt, AI가 발췌해 인용하기 좋은 콘텐츠 작성법까지 한 번에 다룹니다. 스크립트는 모두 Python 3 표준 라이브러리만으로 동작합니다. API 키가 필요 없고 `pip install`도 필요 없습니다.

## CLI — 에이전트 없이 직접 실행

다섯 가지 도구 모두 통합 CLI로 바로 실행할 수 있습니다. 설치가 필요 없습니다.

```bash
python3 geo.py audit https://YOUR-SITE-URL --md report.md
py -3 geo.py audit https://YOUR-SITE-URL --md report.md   # Windows
geo audit https://YOUR-SITE-URL                           # install.sh / install.ps1 실행 후
```

`YOUR-SITE-URL` 부분은 검사하려는 사이트 주소로 바꾸세요.

명령어: `geo audit <URL>`, `geo robots --preset search-only`,
`geo llms <URL>`, `geo schema --from-url <URL>`, `geo content <파일|URL>`.
`geo --help`로 목록을, `geo <명령어> --help`로 각 옵션을 확인할 수 있습니다.
선택 사항인 `install.sh` / `install.ps1`을 실행하면 `~/.local/bin`에
`geo` 실행 파일이 만들어져 어느 폴더에서든 `geo`라고 입력할 수 있습니다.

## 포함된 스킬（5종）

| 스킬 | 하는 일 | 주요 결과물 |
|---|---|---|
| `ai-visibility-audit` | SEO + GEO 종합 감사. 사이트를 크롤링해 0~100점으로 채점하고, 클라이언트에게 바로 전달할 수 있는 리포트 작성 | 점수, 카테고리별 평가, 우선순위별 개선 목록 |
| `ai-robots-manager` | robots.txt의 AI 크롤러 정책을 프리셋으로 생성·병합（`open` / `search-only` / `closed`） | robots.txt |
| `llms-txt-generator` | 사이트의 주요 페이지를 읽어 AI용 안내 파일 llms.txt 생성 | llms.txt |
| `schema-generator` | Organization, FAQ, Article, Product 등의 JSON-LD 구조화 데이터 생성 | `<script type="application/ld+json">` 스니펫 |
| `answer-ready-content` | 글이 AI에 발췌·인용되기 쉬운지 채점（extractability score）하고 다시쓰기안 제시 | 점수, 지적 사항, 리라이트안 |

## 설치

스킬 폴더（`skill/` 아래 5개 폴더）를 사용 중인 에이전트의 스킬 폴더에 복사하면 끝입니다.

- **Claude Code:** `~/.claude/skills/`
- **Codex:** `~/.codex/skills/`
- **Cursor:** Cursor 스킬 폴더

```bash
# macOS / Linux（Claude Code 예시）
cp -r skill/ai-visibility-audit skill/ai-robots-manager skill/llms-txt-generator \
      skill/schema-generator skill/answer-ready-content ~/.claude/skills/
```

```powershell
# Windows（PowerShell, Claude Code 예시）
Copy-Item -Recurse skill\ai-visibility-audit, skill\ai-robots-manager, `
  skill\llms-txt-generator, skill\schema-generator, skill\answer-ready-content `
  "$env:USERPROFILE\.claude\skills\"
```

필요한 건 Python 3뿐입니다. 외부 패키지도, API 키도 필요 없습니다.

## 권장 워크플로

1. **감사** — `ai-visibility-audit`로 현재 상태를 채점하고 약한 카테고리를 파악
2. **robots 정책** — `ai-robots-manager`로 AI 크롤러를 어디까지 허용할지 결정
3. **llms.txt** — `llms-txt-generator`로 AI용 안내 파일 준비
4. **구조화 데이터** — `schema-generator`로 JSON-LD를 추가해 엔티티 정보를 명시
5. **콘텐츠 개선** — `answer-ready-content`로 주요 글을 "인용되기 쉬운" 형태로 다듬기
6. **재감사** — 다시 감사해 점수 변화 확인

## 명령어 예시

### macOS / Linux

```bash
# 1. 감사（JSON + Markdown 리포트）
python3 skill/ai-visibility-audit/scripts/audit.py https://YOUR-SITE-URL --out report.json --md report.md

# 2. robots.txt（AI 검색만 허용하는 search-only 프리셋）
python3 skill/ai-robots-manager/scripts/manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt

# 3. llms.txt 생성
python3 skill/llms-txt-generator/scripts/generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt

# 4. 구조화 데이터（기존 페이지에서 생성）
python3 skill/schema-generator/scripts/generate_schema.py --from-url https://YOUR-SITE-URL

# 5. 콘텐츠 발췌 용이성 점검
python3 skill/answer-ready-content/scripts/check_extractability.py article.md --md extractability.md
```

### Windows

Windows에서는 `python3`가 없는 경우가 많으니 `py -3`를 사용하세요.

```powershell
py -3 skill\ai-visibility-audit\scripts\audit.py https://YOUR-SITE-URL --out report.json --md report.md
py -3 skill\ai-robots-manager\scripts\manage_ai_robots.py --preset search-only --url https://YOUR-SITE-URL --out robots.txt
py -3 skill\llms-txt-generator\scripts\generate_llms_txt.py https://YOUR-SITE-URL --out llms.txt
py -3 skill\schema-generator\scripts\generate_schema.py --from-url https://YOUR-SITE-URL
py -3 skill\answer-ready-content\scripts\check_extractability.py article.md --md extractability.md
```

평소에는 명령어를 직접 입력할 필요가 없습니다. 에이전트에게 "이 사이트 감사해줘"라고 하면 스킬이 알아서 스크립트를 실행합니다. 말하는 법 예시는 [`triggers.md`](triggers.md)를 참고하세요.

## 솔직한 한계（되는 것과 안 되는 것）

- **순위나 인용을 보장하지 않습니다.** 이 도구는 "AI와 검색엔진이 발견하고 이해하기 쉬운" 기반을 갖추는 것입니다. 검색 순위 상승이나 AI 답변 인용을 약속하지 않습니다.
- **JavaScript로 렌더링되는 콘텐츠는 크롤러에게 보이는 그대로 측정합니다.** 대부분의 AI 크롤러는 JS를 실행하지 않으므로, 클라이언트 사이드 렌더링으로만 있는 본문은 "없는 것"으로 평가됩니다. 버그가 아니라 크롤러의 실제 동작에 맞춘 측정입니다.
- **llms.txt는 아직 자리 잡아 가는 관행입니다.** 지원하는 AI 서비스가 늘고 있지만 확정된 표준은 아니고, 효과도 서비스마다 다릅니다. 넣어 둬서 손해는 없지만 과한 기대는 금물입니다.
- 점수는 개선 우선순위를 정하기 위한 기준입니다. 점수 자체보다 지적 내용과 순서가 중요합니다.

## 언어 팩 안내

이 폴더는 한국어 팩입니다. 문서, 리포트 템플릿（[`report-template.md`](report-template.md)）, 요청 문구 모음（[`triggers.md`](triggers.md)）이 한국어로 되어 있습니다.

스크립트의 CLI 옵션과 JSON 키 이름은 영어로 유지됩니다（호환성을 위해）. 언어 팩이 현지화하는 건 문서·템플릿·리포트 출력 문구뿐입니다. 에이전트에게는 한국어로 편하게 말하면 되고, 리포트도 한국어로 작성됩니다.
