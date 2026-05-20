from pydantic import BaseModel, Field


class EssayRequest(BaseModel):
    applicant_name: str = Field(..., min_length=1, max_length=50)
    target_company: str = Field(..., min_length=1, max_length=100)
    target_role: str = Field(..., min_length=1, max_length=100)
    strengths: str = Field(..., min_length=1, max_length=500)
    experience: str = Field(..., min_length=1, max_length=2000)
    motivation: str = Field(..., min_length=1, max_length=1000)
    future_goal: str = Field(..., min_length=1, max_length=1000)


class EssayResponse(BaseModel):
    draft: str
    mode: str
