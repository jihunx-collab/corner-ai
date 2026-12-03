# 부록. 있으면 좋은 스킬·플러그인

**필수는 아닙니다.** 1~4단계를 끝내고 클로드에 익숙해진 다음, 필요한 것만 골라 설치하세요.

> ⚠️ **많이 깔수록 좋은 게 아닙니다.** 스킬 설명이 매번 클로드의 기억 공간을 차지하고, 엉뚱한 스킬이 끼어들기도 합니다.
> 써보고 안 맞으면 `/plugin` → **Installed** 탭 → 해당 플러그인 → **Disable**(끄기) 또는 **Uninstall**(삭제).

설치 방법은 전부 같습니다. 클로드 안에서 **한 줄씩** 붙여넣고, 끝나면 `/exit` → `claude` 로 재시작.

| | 이름 | 한 줄 요약 | 추천 대상 |
|---|---|---|---|
| 📊 | [Anthropic 금융 플러그인](#1-anthropic-금융-플러그인) | 콤프스·DCF·LBO·티저·CIM·커버리지 리포트 | IM·밸류에이션 하는 사람 **강추** |
| 🇰🇷 | [k-skill](#2-k-skill--한국-특화-스킬-모음) | KRX 시세·한국은행 통계·증권사 리포트·뉴스·법령 | 국내 기업 리서치 |
| 🎨 | [Anthropic 예제 스킬](#3-anthropic-예제-스킬) | 보고서 공동작성·테마 색 조합·표지 디자인 | 보고서·장표 |
| 🖥️ | [frontend-design](#4-frontend-design) | 아티팩트·웹페이지를 덜 "AI스럽게" | 아티팩트 자주 쓰는 사람 |
| 🐴 | [ponytail](#5-ponytail--코드는-가장-단순하게) | 클로드가 코드를 과하게 짜지 않게 | 엑셀·장표 자동화 스크립트 |
| 🪨 | [caveman](#6-caveman--답변-짧게-사용량-절약) | 답변을 짧게 → 사용량 절약 | Pro 한도가 자주 차는 사람 |
| 🦸 | [superpowers](#7-superpowers--일하는-습관) | 큰 작업 전에 질문 → 계획 → 실행 → 검증 | 자동화·큰 작업 |
| 📝 | [claude-md-management](#8-claude-md-management) | 내 상시 규칙 파일(CLAUDE.md) 정리 | 클로드를 오래 쓸 사람 |

---

# 📊 금융·리서치

## 1. Anthropic 금융 플러그인

**Anthropic 이 직접 만든 금융업 플러그인 모음**입니다. IB·리서치·PE 실무 흐름이 스킬로 들어 있어서, **IM 구성이나 밸류에이션 방법을 참고하기에 특히 좋습니다.**

🔗 [github.com/anthropics/financial-services](https://github.com/anthropics/financial-services)

| 플러그인 | 들어 있는 스킬 | 이렇게 쓰면 됨 |
|---|---|---|
| **financial-analysis** | 콤프스(comps-analysis) · DCF · LBO · 3-statement 모델 · 경쟁 분석 · 장표 QC(ib-check-deck) · 엑셀 점검 | `하이트진로 국내 주류 피어로 comps 표 만들어줘. 숫자는 DART 에서` |
| **investment-banking** | 티저 · **CIM(=IM)** · 피치덱 · 바이어 리스트 · 합병 모델 | `cim-builder 스킬 구조 참고해서 우리 IM 목차 점검해줘` |
| **equity-research** | 커버리지 개시 리포트 · 섹터 개요 · 실적 분석 · 투자 아이디어 | `sector-overview 방식으로 국내 위스키 산업 개요 잡아줘` |

```
/plugin marketplace add anthropics/financial-services
```
```
/plugin install financial-analysis@claude-for-financial-services
```
```
/plugin install investment-banking@claude-for-financial-services
```
```
/plugin install equity-research@claude-for-financial-services
```

> ⚠️ **미국 IB 기준·영어**로 쓰여 있습니다. 결과물은 한국어로 달라고 하면 됩니다.
> ⚠️ `financial-analysis` 는 FactSet·S&P·PitchBook 같은 **유료 데이터 연결**이 같이 들어 있어서 `/mcp` 에 연결 실패로 보입니다. **정상**입니다. 숫자는 DART(02 문서)와 직접 준 자료로 쓰면 됩니다.
> 💡 장표 양식은 우리 `deck-ref`·코너 스킬을 따르게 하세요: `comps 방법은 financial-analysis, 장표 양식은 deck-ref 규칙대로`

---

## 2. k-skill — 한국 특화 스킬 모음

한국 서비스·공공데이터용 스킬 90여 개 묶음입니다. 리서치에 쓸 만한 것만 골라 쓰면 됩니다.

🔗 [github.com/NomaDamas/k-skill](https://github.com/NomaDamas/k-skill)

| 스킬 | 하는 일 | 별도 키 |
|---|---|---|
| `korean-stock-search` | KRX 상장 종목 검색·기본정보·일별 시세 | 불필요 |
| `company-analysis` | 공시·실적발표를 대조해 재무제표 변화·경쟁구도·주가를 6개 섹션으로 정리 | 불필요 |
| `bok-ecos-stats` | 한국은행 ECOS: 기준금리·환율·CPI·통화량 시계열 | 없이도 됨 (호출당 10행). 많이 받으려면 [ECOS 무료 키](https://ecos.bok.or.kr/api) |
| `daishin-report-search` | 대신증권 리포트 목록·원문·목표주가 표 | 불필요 |
| `naver-news-search` | 네이버 뉴스 검색 (제목·요약·발행시각·링크) | 불필요 |
| `korean-law-search` | 법령·조문·판례 검색 | 불필요 |

```
/plugin marketplace add NomaDamas/k-skill
```
```
/plugin install k-skill@k-skill
```

> ⚠️ **90여 개가 한 번에 깔립니다** (철도·쇼핑 등 무관한 것 포함). 엉뚱하게 끼어들면 `/plugin` 에서 끄세요.
> ⚠️ 시세·뉴스·법령 등 일부 스킬은 **제작자가 운영하는 중계 서버**(k-skill-proxy)를 거쳐 조회합니다. 검색어에 학회 내부 정보·딜 이름을 넣지 마세요.
> ⚠️ 키가 필요한 스킬은 처음 쓸 때 클로드가 발급 방법을 안내합니다. **키는 대화창에 붙여넣지 말고** 안내대로 설정하세요.
> 💡 `k-dart` 도 들어 있지만 DART 는 02 문서에서 이미 연결했으니 그쪽을 쓰면 됩니다.

---

# 🎨 문서·디자인

## 3. Anthropic 예제 스킬

03 문서에서 등록한 공식 스킬 진열대(`anthropic-agent-skills`)의 예제 묶음입니다.

🔗 [github.com/anthropics/skills](https://github.com/anthropics/skills/tree/main/skills)

| 스킬 | 이렇게 쓰면 됨 |
|---|---|
| **doc-coauthoring** | 보고서·IM 본문을 클로드와 **같이 쓰는 흐름**(맥락 수집 → 구조 → 초안 → 독자 관점 검토) |
| **theme-factory** | 장표·문서에 쓸 **색·폰트 조합** 고르기 |
| **canvas-design** | 표지·포스터 같은 한 장짜리 디자인 |

```
/plugin install example-skills@anthropic-agent-skills
```

> 03 문서를 건너뛰었다면 먼저 `/plugin marketplace add anthropics/skills`

---

## 4. frontend-design

**아티팩트·HTML 페이지의 디자인 품질**을 올리는 Anthropic 공식 스킬. 04 문서의 "결과는 아티팩트로 확인" 페이지, 리서치 대시보드를 만들 때 덜 뻔한 디자인이 나옵니다.

🔗 [github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design)

```
/plugin install frontend-design@claude-plugins-official
```

---

# 🛠️ 작업 습관

## 5. ponytail — 코드는 가장 단순하게

클로드는 코드를 짤 때 **필요 이상으로 길고 복잡하게** 만드는 경향이 있습니다. ponytail 은 "게으른 시니어 개발자"처럼 **이미 있는 것 → 기본 기능 → 한 줄** 순서로 가장 짧은 해법부터 찾게 합니다.

**우리한테 쓸모:** 장표 빌드 스크립트, DART → 엑셀 정리 스크립트처럼 클로드가 코드를 짜는 작업이 짧고 고치기 쉬워집니다. **글·장표 내용에는 영향이 없습니다** (코드 전용).

🔗 [github.com/DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)

```
/plugin marketplace add DietrichGebert/ponytail
```
```
/plugin install ponytail@ponytail
```

| 명령 | 하는 일 |
|---|---|
| `/ponytail lite` · `/ponytail full` · `/ponytail ultra` | 강도 조절 (기본 full) |
| `stop ponytail` | 끄기 |
| `/ponytail-review` | 지금 코드에서 지울 수 있는 것 찾기 |
| `/ponytail-help` | 명령 요약 |

> ⚠️ 공식 배포처는 `DietrichGebert/ponytail` 뿐입니다. 이름이 같은 다른 저장소는 설치하지 마세요.

---

## 6. caveman — 답변 짧게, 사용량 절약

클로드 답변에서 군더더기를 빼고 짧게 말하게 합니다. **Pro 한도가 자주 차는 사람**에게 좋습니다.

🔗 [github.com/JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman)

```
/plugin marketplace add JuliusBrussee/caveman
```
```
/plugin install caveman@caveman
```

| 명령 | 하는 일 |
|---|---|
| `/caveman` | 켜기 (자동으로 안 켜졌을 때) |
| `/caveman off` 또는 `stop caveman` | 끄기 |
| `/caveman status` | 지금 상태 |

> ⚠️ 처음 배우는 단계에서는 설명이 너무 짧아질 수 있습니다. **익숙해진 뒤에** 쓰세요. 보고서 문장 자체를 짧게 만드는 도구는 아닙니다.

---

## 7. superpowers — 일하는 습관

큰 작업을 바로 시작하지 않고 **질문으로 요구사항 정리 → 계획 → 실행 → 검증** 순서를 밟게 합니다. 원래 개발용이지만 "IM 전체 자동화 흐름 만들기" 같은 큰 작업에서 엉뚱한 방향으로 달려가는 걸 막아줍니다.

🔗 [github.com/obra/superpowers](https://github.com/obra/superpowers)

```
/plugin install superpowers@claude-plugins-official
```

> ⚠️ 작은 요청에도 질문을 먼저 하는 편이라 답답할 수 있습니다. 그때는 `바로 해줘` 라고 하면 됩니다.

---

## 8. claude-md-management

`CLAUDE.md` 는 클로드가 **매번 시작할 때 읽는 상시 규칙 파일**입니다 ("나는 코너 학회원, 숫자는 출처 필수, 답은 한국어로" 같은 것). 이 플러그인은 그 파일을 점검하고, 대화에서 배운 것을 정리해 넣어줍니다.

🔗 [github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management)

```
/plugin install claude-md-management@claude-plugins-official
```

> 💡 플러그인 없이도 `CLAUDE.md 에 "장표 숫자는 항상 출처를 붙인다" 추가해줘` 라고 하면 됩니다.

---

# 직접 찾아보고 싶다면

| 어디서 | 무엇 |
|---|---|
| 클로드 안에서 `/plugin` → **Discover** 탭 | 공식 진열대에 등록된 플러그인 검색 |
| [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Anthropic 이 검수해 올린 플러그인 목록 |
| [github.com/anthropics/skills](https://github.com/anthropics/skills) | Anthropic 공식 스킬 원본 |

**설치 전에 확인할 것**
- 만든 곳이 분명한가 (공식 / 유명 저장소)
- 최근까지 관리되는가 (GitHub 에서 최근 업데이트 날짜)
- 키·계정을 요구하면 왜 필요한지 README 에서 확인

> 모르겠으면 클로드에게: `이 플러그인 설치해도 안전한지, 우리 학회 작업에 쓸모 있는지 README 읽고 판단해줘: (GitHub 주소)`

**➡️ 처음으로 → [README](../README.md)**
