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
streamlit run examples/03_chatbot/chatbot.py
```

## ⚡ 프로젝트 실행 방법 (How to Run)

단축키 Ctrl + `를 누르거나, 상단 메뉴에서 [터미널] -> [새 터미널]을 클릭하세요.

### 1. 파이썬 라이브러리 추가하기

```Bash
pip install -r requirements.txt
```

### 2. Streamlit 시작하기

```
streamlit run app.py
```