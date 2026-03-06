from typing import List

from pydantic import BaseModel


class OnboardingQuestionsResponse(BaseModel):
    questions: List[str]


class QueryRewriteRequest(BaseModel):
    query: str
    profile_summary: str = ""


class QueryRewriteResponse(BaseModel):
    rewritten_query: str


class ExplainRequest(BaseModel):
    query: str
    dish_name: str
    safe: bool
    reason: str = ""


class ExplainResponse(BaseModel):
    explanation: str
