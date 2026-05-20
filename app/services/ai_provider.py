import httpx

from app.config import Settings
from app.models import EssayRequest


class AIProvider:
    def generate(self, payload: EssayRequest) -> str:
        raise NotImplementedError


class MockAIProvider(AIProvider):
    def generate(self, payload: EssayRequest) -> str:
        return (
            f"{payload.applicant_name}은 {payload.target_company}의 {payload.target_role} 직무에 지원하며, "
            f"{payload.strengths}라는 강점을 바탕으로 조직에 기여하고자 합니다.\n\n"
            f"그동안 {payload.experience} 경험을 통해 실무에 필요한 태도와 문제 해결 역량을 길렀고, "
            f"이 과정에서 {payload.motivation}에 대한 확신을 더욱 분명히 했습니다.\n\n"
            f"입사 후에는 {payload.future_goal}를 목표로 맡은 역할에서 빠르게 성과를 내고, "
            f"동료와 협업하며 꾸준히 성장하는 구성원이 되고자 합니다."
        )


class OllamaProvider(AIProvider):
    def __init__(self, settings: Settings):
        self.settings = settings

    def generate(self, payload: EssayRequest) -> str:
        prompt = build_prompt(payload)
        response = httpx.post(
            f"{self.settings.ollama_base_url}/api/generate",
            json={
                "model": self.settings.ollama_model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.5,
                },
            },
            timeout=300.0,
        )
        response.raise_for_status()
        body = response.json()
        draft = body.get("response", "").strip()
        if not draft:
            raise RuntimeError("Ollama returned an empty response.")
        return draft


def build_prompt(payload: EssayRequest) -> str:
    return f"""
당신은 취업용 자기소개서 작성 도우미입니다.
과장하거나 사실을 지어내지 말고, 입력된 내용만 바탕으로 한국어 자기소개서 초안을 작성하세요.
문체는 실제 채용 지원서에 제출할 수 있도록 단정하고 구체적으로 유지하세요.
지원 기업과 직무에 맞는 동기, 경험, 강점, 입사 후 포부가 자연스럽게 연결되도록 쓰세요.
출력은 완성된 자기소개서 본문만 작성하고, 제목이나 불릿은 쓰지 마세요.
분량은 3~4문단으로 구성하세요.

[지원자 정보]
- 이름: {payload.applicant_name}
- 지원 회사: {payload.target_company}
- 지원 직무: {payload.target_role}
- 강점: {payload.strengths}
- 주요 경험: {payload.experience}
- 지원 동기: {payload.motivation}
- 입사 후 목표: {payload.future_goal}
""".strip()


def build_provider(settings: Settings) -> AIProvider:
    if settings.ai_mode == "ollama":
        return OllamaProvider(settings)
    return MockAIProvider()

