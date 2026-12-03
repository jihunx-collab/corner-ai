# 01. Claude Code 설치 (윈도우) — 복사·붙여넣기만 하면 끝

**터미널을 처음 써도 됩니다.** 회색 박스를 그대로 복사해서 붙여넣고 Enter만 치면 됩니다.
각 단계마다 **"▶ 이렇게 나오면 성공"** 을 적어뒀으니 화면과 비교만 하세요.

⏱️ **15분이면 클로드가 돌아갑니다.**

공식 문서(영문): [code.claude.com/docs/en/setup](https://code.claude.com/docs/en/setup)

## 목차

| 단계 | 내용 | 시간 |
|---|---|---|
| 0 | [시작 전에 — PowerShell 여는 법](#0-시작-전에--powershell-여는-법) | 2분 |
| 1 | [Git 설치 (권장)](#1단계-git-설치-3분) | 3분 |
| 2 | [Claude Code 설치](#2단계-claude-code-설치-2분) | 2분 |
| 3 | [Claude 로그인](#3단계-claude-로그인-3분) | 3분 |
| 4 | [가이드 폴더 받기](#4단계-가이드-폴더-받기-1분) | 1분 |
| 5 | [장표·DART용 도구 설치 (Python 등)](#5단계-장표dart용-도구-설치-5분) | 5분 |
| — | [전체 점검](#전체-점검) · [문제 해결](#문제-해결) · [부록](#부록) | — |

---

# 0. 시작 전에 — PowerShell 여는 법

## PowerShell 열기

`윈도우 키` → `powershell` 입력 → **Windows PowerShell** 클릭

> 윈도우 11이면 **터미널(Windows Terminal)** 을 열어도 됩니다. 기본이 PowerShell 입니다.
> **관리자 권한으로 열 필요 없습니다.**

이렇게 생긴 줄이 보이면 준비 완료입니다. **맨 앞에 `PS` 가 있어야 PowerShell 입니다.**

```
PS C:\Users\내이름>
```

> `PS` 없이 `C:\Users\내이름>` 만 보이면 그건 **CMD(명령 프롬프트)** 입니다. 창을 닫고 PowerShell 로 다시 여세요.

## 붙여넣기 규칙

| 상황 | 어떻게 |
|---|---|
| 회색 박스 복사 | 박스 오른쪽 위 복사 버튼, 또는 드래그 후 `Ctrl+C` |
| PowerShell에 붙여넣기 | `Ctrl+V` 또는 **마우스 오른쪽 클릭** → **Enter** |
| 여러 줄 붙여넣기 경고가 뜸 | **"그래도 붙여넣기"** 클릭 |
| `[Y] 예 [N] 아니요` 같은 질문 | `Y` 입력 후 Enter |

## 이것만 기억하세요

- 글자가 와르르 쏟아지는 건 **정상**입니다.
- 다시 `PS C:\Users\내이름>` 줄이 나타나면 그 명령이 **끝난 것**입니다.
- 노란 `WARNING` 은 무시해도 됩니다. **빨간 글씨**만 신경 쓰면 됩니다.
- 막히면 → 맨 아래 [문제 해결](#문제-해결) 표.

---

# 1단계. Git 설치 (3분)

**Git** 은 두 군데 씁니다. ① 4단계에서 이 가이드 폴더를 내 PC로 받을 때 ② 클로드가 명령을 실행할 때 (Git Bash). 공식 문서도 설치를 권장합니다.

```powershell
winget install --id Git.Git -e --source winget
```

중간에 `원본 계약 조건에 동의하십니까? [Y] 예 [N] 아니요` → `Y` + Enter.
윈도우 보안 팝업("이 앱이 디바이스를 변경하도록 허용하시겠어요?")이 뜨면 **예**.

**▶ 이렇게 나오면 성공**
```
설치 성공
```

> **`winget` 을 찾을 수 없다고 나오면** → [git-scm.com/downloads/win](https://git-scm.com/downloads/win) 에서 설치 파일을 받아 **전부 기본값(Next 연타)** 으로 설치하세요.

**설치가 끝나면 PowerShell 창을 닫고 다시 여세요.** (새 창부터 git 을 알아봅니다)

---

# 2단계. Claude Code 설치 (2분)

```powershell
irm https://claude.ai/install.ps1 | iex
```

> 설치 중에 **진행 표시가 안 보이는 게 정상**입니다. 1~2분 기다리세요.

**▶ 이렇게 나오면 성공** (문구는 버전마다 조금 다를 수 있습니다)
```
Claude Code successfully installed!
```

## ⚠️ 여기서 PowerShell 을 껐다 켜세요

창 오른쪽 위 **X** 로 닫고 다시 엽니다.
(방금 설치한 프로그램 위치를 새 창부터 알기 때문입니다. 안 하면 다음 명령이 실패합니다.)

확인:

```powershell
claude --version
```

**▶ 이렇게 나오면 성공** (숫자는 다를 수 있습니다)
```
2.1.211 (Claude Code)
```

**▶ `'claude' 용어가 cmdlet ... 이름으로 인식되지 않습니다` 가 나오면** 아래 한 줄을 붙여넣고, PowerShell 을 **다시 껐다 켠 뒤** 재시도하세요.

```powershell
[Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path","User") + ";$env:USERPROFILE\.local\bin", "User")
```

> 업데이트는 **자동**입니다. 따로 할 필요 없습니다.

---

# 3단계. Claude 로그인 (3분)

```powershell
claude
```

처음 실행하면 질문이 순서대로 나옵니다. **화살표 키(↑↓)로 고르고 Enter** 입니다.

## 질문 ① 화면 색상
```
Choose the text style that looks best with your terminal:
❯ Dark mode
  Light mode
```
→ 아무거나 괜찮습니다. 그냥 **Enter**.

## 질문 ② 로그인 방법 ⭐ 여기가 중요
```
Select login method:
❯ 1. Claude account with subscription
  2. Anthropic Console account
```
→ **1번 (Claude account with subscription)** 선택 후 Enter.

> ⚠️ 2번은 쓴 만큼 돈이 나가는 방식입니다. 구독(Pro/Max)을 쓸 거면 **반드시 1번**.

## 질문 ③ 브라우저 인증
브라우저가 자동으로 열립니다 → Claude 계정 로그인 → **Authorize** 클릭 → PowerShell 로 자동 복귀.

> 브라우저가 안 열리면 화면에 나온 **긴 주소를 복사**해서 브라우저에 붙여넣으세요.
> 브라우저에 **코드**가 나오면 복사해서 PowerShell 에 붙여넣고 Enter.

## 질문 ④ 폴더 신뢰
```
Do you trust the files in this folder?
❯ Yes, proceed
  No, exit
```
→ **Yes, proceed**.

**▶ 이렇게 나오면 성공**
```
╭──────────────────────────────────────╮
│ ✻ Welcome to Claude Code             │
╰──────────────────────────────────────╯

>
```

## 🎉 바로 써보세요

```
안녕! 지금 내가 있는 폴더가 어디야?
```

**나가는 법:** `/exit` 입력 후 Enter (또는 `Ctrl+C` 두 번)

---

# 4단계. 가이드 폴더 받기 (1분)

지금 보고 있는 이 가이드를 **내 PC 로 통째로 받아서, 그 폴더를 작업 폴더로** 씁니다.
그러면 클로드가 이 가이드를 직접 읽을 수 있어서, 막힐 때 "가이드 읽고 알려줘" 가 됩니다.

클로드 안이면 `/exit` 로 나온 뒤, 아래를 **통째로** 복사해서 붙여넣으세요.

```powershell
cd $HOME
git clone https://github.com/jihunx-collab/corner-ai.git
cd corner-ai
```

**▶ 이렇게 나오면 성공**
```
Cloning into 'corner-ai'...
Receiving objects: 100% ... done.
```

> 탐색기로 보면 `C:\Users\내이름\corner-ai` 입니다.
> - `input` 폴더 — IR 자료·PDF·기존 장표를 넣는 곳 (클로드가 읽을 재료)
> - `output` 폴더 — 클로드가 만든 엑셀·장표가 저장되는 곳
> - 두 폴더 안의 파일은 **GitHub 에 절대 올라가지 않게** 막아뒀습니다. 안심하고 넣으세요.

## 🎉 이제 여기서 클로드 실행

```powershell
claude
```

폴더 신뢰 질문이 나오면 **Yes, proceed**. 그다음 이걸 붙여넣어 보세요.

```
이 폴더의 README 랑 docs 읽고, 내가 지금 어디까지 했고 다음에 뭘 하면 되는지 알려줘
```

> 앞으로 작업 시작은 **항상 이 두 줄**입니다.
> ```powershell
> cd $HOME\corner-ai
> claude
> ```

> 가이드가 업데이트됐다고 공지가 오면 `cd $HOME\corner-ai` 후 `git pull` 한 줄이면 최신으로 바뀝니다.

---

# 5단계. 장표·DART용 도구 설치 (5분)

장표 스킬과 DART 플러그인이 쓰는 프로그램들입니다. **한 줄씩** 붙여넣으세요. (이미 있는 건 "이미 설치됨"이라고 나오고 넘어갑니다)

| 도구 | 어디에 쓰나 |
|---|---|
| **Python** | 장표(.pptx)·엑셀 만드는 스크립트 실행 |
| **uv** | DART 플러그인 실행기 (2단계 문서에서 필수) |
| **Node.js** | 공식 장표(pptx) 스킬이 슬라이드 만들 때 사용 |
| **LibreOffice** | 클로드가 만든 장표를 이미지로 바꿔 **스스로 검수**할 때 사용 |

```powershell
winget install --id Python.Python.3.12 -e --source winget
```
```powershell
winget install --id astral-sh.uv -e --source winget
```
```powershell
winget install --id OpenJS.NodeJS.LTS -e --source winget
```
```powershell
winget install --id TheDocumentFoundation.LibreOffice -e --source winget
```

**⚠️ PowerShell 을 껐다 켠 뒤**, 장표용 파이썬 패키지를 설치합니다.

```powershell
python -m pip install python-pptx openpyxl pandas pillow lxml defusedxml pymupdf
```

**▶ 이렇게 나오면 성공**
```
Successfully installed python-pptx-1.x.x openpyxl-3.x.x ...
```

> **귀찮으면** 클로드한테 시켜도 됩니다: `장표랑 DART 플러그인에 필요한 Python, uv, Node, LibreOffice 설치돼 있는지 확인하고 없는 거 깔아줘`

---

# 전체 점검

```powershell
Write-Host "── 설치 점검 ──"
claude --version
git --version
python --version
uv --version
node --version
Test-Path $HOME\corner-ai
Write-Host "──────────────"
```

**▶ 이렇게 나오면 완료** (숫자는 달라도 됩니다)
```
── 설치 점검 ──
2.1.211 (Claude Code)
git version 2.5x.x.windows.1
Python 3.12.x
uv 0.x.x
v22.x.x
True
──────────────
```

**➡️ 다 됐으면 → [02-dart.md](02-dart.md) 로 가세요.**

---

# 문제 해결

| 화면에 나온 것 | 뜻 | 해결 |
|---|---|---|
| `'claude' 용어가 ... 인식되지 않습니다` | 경로 등록 안 됨 | PowerShell 재시작 → 그래도 안 되면 [2단계](#2단계-claude-code-설치-2분) 아래 Path 한 줄 |
| `'irm' is not recognized` | CMD 에서 실행함 | PowerShell(`PS` 붙은 창)에서 다시 |
| `The token '&&' is not a valid statement separator` | CMD용 명령을 PowerShell 에 붙임 | 위 [2단계](#2단계-claude-code-설치-2분) PowerShell 명령을 쓰기 |
| `winget` 을 찾을 수 없음 | 앱 설치 관리자 없음/구버전 | Microsoft Store 에서 **앱 설치 관리자** 업데이트, 또는 각 사이트에서 설치 파일로 설치 |
| `python` 치면 **Microsoft Store 가 열림** | 진짜 Python 이 아직 없음 | 5단계 Python 설치 후 PowerShell 재시작 |
| 로그인 실패 / `Invalid API key` | 로그인 방법을 잘못 고름 | `claude` → `/login` → **1번** |
| 사용량 부족이라고 나옴 | 구독 없음/한도 소진 | claude.ai 에서 구독 확인, 한도면 몇 시간 뒤 또는 `/model` 로 Sonnet |
| 클로드가 Git Bash 를 못 찾는다고 함 | Git 설치 위치를 모름 | 아래 [부록: Git Bash 경로 지정](#git-bash-경로-지정) |
| 사용자 폴더 이름이 **한글**(C:\Users\홍길동)이라 Python/uv 가 이상함 | 일부 도구가 한글 경로에 약함 | 클로드한테 에러를 그대로 붙여넣기. 계속되면 `cd C:\` 후 `git clone` 을 다시 해서 `C:\corner-ai` 에서 작업 |
| `git` 을 찾을 수 없다고 나옴 | Git 설치 직후 창을 안 껐다 켬 | PowerShell 재시작 → 그래도 안 되면 [1단계](#1단계-git-설치-3분) 다시 |
| `destination path 'corner-ai' already exists` | 이미 받아둔 폴더가 있음 | 그대로 쓰면 됩니다. `cd $HOME\corner-ai` |
| 회사/학교 PC라 설치가 막힘 | 보안 정책 | 개인 PC 사용 권장 |
| 클로드 답변이 이상하거나 헤맴 | 대화가 너무 길어짐 | `/clear` 후 다시 요청 |

## 그래도 막히면 — 클로드한테 물어보세요

```powershell
claude "윈도우 PowerShell 에서 이 에러가 났어. 어떻게 고쳐? → 여기에 에러 붙여넣기"
```

설치 상태를 한 번에 진단하려면:
```powershell
claude doctor
```

---

# 부록

<details>
<summary><b>터미널이 정말 싫다면 — Claude 데스크톱 앱</b></summary>

[Claude 데스크톱 앱(윈도우)](https://claude.ai/claude-code/desktop-download?platform=win) 에서도 Claude Code 를 쓸 수 있습니다 (앱 안 **Code** 탭).
폴더를 고르고 채팅하듯 쓰면 됩니다. 스킬·플러그인도 같은 `C:\Users\내이름\.claude` 를 씁니다.
단, 이 가이드의 명령(`/plugin` 등)은 터미널 기준으로 적었습니다.
</details>

<details>
<summary><b>VS Code 연동</b> — 클로드가 고친 내용을 나란히 보기</summary>

```powershell
winget install --id Microsoft.VisualStudioCode -e --source winget
```

VS Code 실행 → 왼쪽 확장(□ 4개 아이콘) → `Claude Code` 검색 → 설치.
이후 VS Code 에서 폴더를 열고 오른쪽 위 Claude 아이콘으로 실행하면, 파일 변경 전/후를 나란히 보여줍니다.
</details>

<details>
<summary id="git-bash-경로-지정"><b>Git Bash 경로 지정</b></summary>

클로드가 Git Bash 를 못 찾을 때만 하면 됩니다. 클로드한테 이렇게 말하세요:

```
내 settings.json 에 env CLAUDE_CODE_GIT_BASH_PATH 를 "C:\Program Files\Git\bin\bash.exe" 로 넣어줘
```

직접 하려면 `C:\Users\내이름\.claude\settings.json` 에:
```json
{
  "env": {
    "CLAUDE_CODE_GIT_BASH_PATH": "C:\\Program Files\\Git\\bin\\bash.exe"
  }
}
```
</details>

<details>
<summary><b>WSL(리눅스)로 쓰고 싶다면</b></summary>

이미 WSL 을 쓰는 사람만 해당됩니다. WSL 터미널 안에서 맥과 같은 명령으로 설치합니다.
```bash
curl -fsSL https://claude.ai/install.sh | bash
```
이 가이드의 나머지(PowerShell 명령)는 WSL 에선 다르게 동작하니, 모르면 **그냥 PowerShell 로** 하세요.
</details>

<details>
<summary><b>Claude Code 삭제</b></summary>

```powershell
Remove-Item -Path "$env:USERPROFILE\.local\bin\claude.exe" -Force
Remove-Item -Path "$env:USERPROFILE\.local\share\claude" -Recurse -Force
```
</details>
