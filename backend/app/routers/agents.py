from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import (
    ExplainRequest,
    ExplainResponse,
    OnboardingQuestionsResponse,
    QueryRewriteRequest,
    QueryRewriteResponse,
)
from ..services import get_agent_hub

router = APIRouter(prefix="/api/agents", tags=["Agents"])


@router.get("/onboarding/questions", response_model=OnboardingQuestionsResponse)
def onboarding_questions(db: Session = Depends(get_db)) -> OnboardingQuestionsResponse:
    hub = get_agent_hub()
    return OnboardingQuestionsResponse(questions=hub.onboarding_questions(db=db, locale="ru"))


@router.post("/query/rewrite", response_model=QueryRewriteResponse)
def rewrite_query(payload: QueryRewriteRequest) -> QueryRewriteResponse:
    hub = get_agent_hub()
    rewritten = hub.rewrite_query(query=payload.query, profile_summary=payload.profile_summary)
    return QueryRewriteResponse(rewritten_query=rewritten)


@router.post("/explain", response_model=ExplainResponse)
def explain(payload: ExplainRequest) -> ExplainResponse:
    hub = get_agent_hub()
    text = hub.explain_recommendation(
        query=payload.query,
        dish_name=payload.dish_name,
        safe=payload.safe,
        reason=payload.reason,
    )
    return ExplainResponse(explanation=text)
