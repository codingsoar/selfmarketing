# Self Marketing Writer

취업용 자기소개서 초안을 내부망에서 작성할 수 있는 웹앱 MVP입니다.

## 목표

- 지원 회사와 직무에 맞는 자기소개서 초안을 빠르게 생성
- 외부 API 대신 내부망의 Ollama 서버를 통해 로컬 모델 사용
- 개인정보 저장을 최소화하고 기본값으로는 서버에 저장하지 않음
- 이후 기업별 문항 템플릿, 검토 프로세스, 계정 체계를 확장 가능

## 기본 모델

- 기본값: `gemma3:12b-it-qat`
- 이유: 정책 설명 부담이 비교적 낮고, 메모리 효율과 글쓰기 품질의 균형이 좋음

## 기술 구성

- Backend: FastAPI
- Frontend: Vanilla HTML/CSS/JS
- AI integration: Ollama HTTP API

## 빠른 실행

1. 가상환경과 의존성 설치

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Ollama에서 모델 준비

```bash
ollama pull gemma3:12b-it-qat
```

3. 환경 변수 파일 생성

```bash
copy .env.example .env
```

4. 앱 실행

```bash
uvicorn app.main:app --reload
```

브라우저에서 `http://127.0.0.1:8000` 접속

## 입력 항목

- 이름
- 지원 회사
- 지원 직무
- 강점
- 주요 경험
- 지원 동기
- 입사 후 목표

## 환경 변수

`.env.example` 참고

- `APP_NAME`: 앱 이름
- `AI_MODE`: `ollama` 또는 `mock`
- `OLLAMA_BASE_URL`: Ollama 서버 주소
- `OLLAMA_MODEL`: 사용할 모델명

## 현재 기능

- 지원 정보 입력 폼
- 취업용 자기소개서 초안 생성 API
- Ollama 로컬 모델 연동
- 비상용 `mock` 모드 지원

## 운영 메모

- 앱 서버와 Ollama 서버를 같은 장비에 두면 운영이 단순해집니다.
- 지원자 개인정보를 로그에 남기지 않도록 웹서버와 리버스 프록시 설정을 분리하는 편이 좋습니다.
- 생성 결과는 초안으로만 사용하고, 제출 전 사람이 검토하는 단계를 두는 것이 안전합니다.

## 권장 다음 단계

1. 기업별 자기소개서 문항 템플릿 추가
2. 사용자 로그인과 접근 제어 추가
3. 개인정보 마스킹과 감사 로그 정책 정의
4. 직무별 프롬프트와 평가 기준 세분화
5. 첨삭 이력과 피드백 기능 추가
