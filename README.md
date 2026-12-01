# 🤖 스트림릿 챗봇 만들기

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Gemini API](https://img.shields.io/badge/Gemini_API-8E75B2?style=flat-square&logo=google&logoColor=white)

## 🤔 무엇을 만드나요?

- [ ] 에코봇 만들기
- [ ] Gemini API 연동하기
- [ ] 나만의 챗봇 만들기

## 순서

1. 파이썬 설치 및 환경설정
2. 프로젝트 의존성 추가
3. Streamlit 시작하기
4. 카운터 예제 세션 스테이트
5. 에코봇 예제 메시지 컨테이너 만들기
6. 제미나이 API 설정하기
7. 제미나이 API 연동하기
8. 페르소나 만들기
9. 내 감정을 알아주는 챗봇 만들기

## 📂 예제

`examples/` 폴더의 번호 순서대로 따라가요.

| 번호 | 예제 | 배우는 것 |
|---|---|---|
| 01 | [counter](examples/01_counter/) | 세션 스테이트 |
| 02 | [echobot](examples/02_echobot/) | 채팅 화면 (`st.chat_message`, `st.chat_input`) |
| 03 | [chatbot](examples/03_chatbot/) | 제미나이 API 연동 |
| 04 | [persona](examples/04_persona/) | 시스템 프롬프트로 페르소나 입히기 |
| 05 | [function_tools](examples/05_function_tools/) | 함수 도구로 팔레트 색 바꾸기 |

### 확장 예제 (E)

E는 확장(Expand)이에요. 본 예제에 기능을 더한 예제예요.

| 번호 | 예제 | 바탕 예제 | 배우는 것 |
|---|---|---|---|
| E1 | [stream](examples/E1_stream/) | 03 | 스트리밍 응답 (`st.write_stream`) |
| E2 | [system_prompt](examples/E2_system_prompt/) | 04 | 시스템 프롬프트를 파일로 분리 |
| E3 | [pixel](examples/E3_pixel/) | 05 | 시리얼 통신으로 네오픽셀 색 바꾸기 (아두이노 필요) |

예제 실행:

```
uv run streamlit run examples/03_chatbot/chatbot.py
```

## ⚡ 개발 환경 설정 (How to Run)

윈도우 기준이에요. 단계마다 확인까지 끝내고 다음으로 넘어가요.

VS Code에서 [파일] → [폴더 열기]로 이 프로젝트 폴더를 열고, 단축키 Ctrl + `를 누르거나 상단 메뉴에서 [터미널] → [새 터미널]을 눌러 터미널을 열어요. 아래 명령은 모두 이 터미널에 입력해요.

### 1. 파이썬과 uv 설치

**uv 설치**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

<details>
<summary>위 명령이 보안 프로그램이나 망 문제로 막히면: GitHub에서 내려받기</summary>

1. [uv 릴리스 페이지](https://github.com/astral-sh/uv/releases)의 맨 위 최신 버전에서 **Assets**를 펼쳐요. 파일이 많으면 "Show all assets"를 눌러요.
2. `uv-x86_64-pc-windows-msvc.zip` 파일을 받아요. ARM 노트북(설정 → 시스템 → 정보에서 "ARM 기반 프로세서")이면 `uv-aarch64-pc-windows-msvc.zip` 파일을 받아요.
3. 압축을 풀어 나온 `uv.exe`, `uvx.exe`, `uvw.exe`를 `C:\Users\내이름\.local\bin` 폴더에 넣어요. 폴더가 없으면 만들어요.
4. 시작 메뉴에서 "환경 변수"를 검색해 **계정의 환경 변수 편집**을 열어요. **Path** → 편집 → 새로 만들기 → `%USERPROFILE%\.local\bin`을 입력하고 확인을 눌러요.

</details>

설치가 끝나면 **VS Code를 완전히 껐다 다시 켜요.** 새 터미널만 열면 uv를 찾지 못해요.

확인: 버전 번호가 나오면 돼요.

```powershell
uv --version
```

**파이썬 설치**

프로젝트 폴더에서 실행하면 이 프로젝트에 맞는 파이썬 3.12를 설치해요.

```powershell
uv python install
```

확인: `Installed Python 3.12.x`가 나오면 돼요.

### 2. 의존성 설치

```powershell
uv sync
```

`.venv` 폴더가 생기고, `uv.lock`에 적힌 버전 그대로 라이브러리가 설치돼요.

**VS Code에서 가상환경 확인**

VS Code가 `.venv`의 파이썬을 자동으로 골라요. 오른쪽 아래 상태 표시줄에 `('.venv': venv)`가 보이는지 확인해요. 안 보이면 직접 골라요.

1. Ctrl + Shift + P를 누르고 `Python: Select Interpreter`를 입력해요. 한국어 화면이면 "Python: 인터프리터 선택"으로 나와요.
2. 목록에서 `.venv`가 들어간 항목을 골라요.

**실행 확인**

```powershell
uv run streamlit run app.py
```

확인: 브라우저에 "안녕하세요." 화면이 뜨고, 버튼을 누르면 풍선이 날아가요. 앱을 끌 때는 터미널에서 Ctrl + C를 눌러요.

앞으로 예제를 실행할 때도 `streamlit run` 앞에 `uv run`을 붙여요.

### 자주 나는 오류

| 증상 | 원인 | 해결 |
|---|---|---|
| `uv`를 찾을 수 없다고 나옴 | VS Code가 uv 설치 전의 설정을 그대로 씀 | VS Code를 완전히 껐다 다시 켜기. GitHub에서 받았다면 Path에 `%USERPROFILE%\.local\bin`이 있는지 확인 |
| uv 설치 명령이 막히거나 다운로드 오류가 남 | 보안 프로그램, 망 차단 | [GitHub에서 내려받기](#1-파이썬과-uv-설치)로 설치 |
| `uv python install`이 다운로드 오류로 실패 | GitHub 접속 차단 | 강사가 준 파이썬 3.12 설치 파일로 설치하고 2단계로 넘어가기. uv가 설치된 3.12를 찾아서 써요 |
| `No pyproject.toml found`가 나옴 | 프로젝트 폴더가 아닌 곳에서 실행함 | VS Code에서 [파일] → [폴더 열기]로 프로젝트 폴더를 열고 그 터미널에서 실행 |
| `uv sync` 중 인증서(certificate) 오류 | 학교·회사 망의 보안 장비 | `uv sync --system-certs` |
| `streamlit`을 찾을 수 없다고 나옴 | 앞에 `uv run`을 빠뜨림 | `uv run streamlit run app.py`처럼 앞에 `uv run`을 붙여 실행 |
| 첫 실행 때 터미널이 이메일을 물어봄 | Streamlit 첫 실행 안내 | 빈칸 그대로 Enter |
| 브라우저가 자동으로 열리지 않음 | 기본 브라우저 설정 | 터미널에 나온 `http://localhost:8501`을 직접 열기 |