from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import IngestKnowledgeRequest, IngestKnowledgeResponse, KnowledgeItemOut
from ..services import ingest_knowledge_records, list_knowledge_items

router = APIRouter(prefix="/api/knowledge", tags=["Knowledge Base"])


@router.get("", response_model=list[KnowledgeItemOut])
def get_knowledge(scope: str | None = Query(default=None), db: Session = Depends(get_db)) -> list[KnowledgeItemOut]:
    items = list_knowledge_items(db=db, scope=scope)
    return [
        KnowledgeItemOut(
            id=item.id,
            scope=item.scope,
            item_key=item.item_key,
            title=item.title,
            content=item.content,
            metadata_json=item.metadata_json,
        )
        for item in items
    ]


@router.post("/ingest", response_model=IngestKnowledgeResponse)
def ingest_knowledge(payload: IngestKnowledgeRequest, db: Session = Depends(get_db)) -> IngestKnowledgeResponse:
    inserted = ingest_knowledge_records(
        db=db,
        records=[item.model_dump() for item in payload.items],
        replace_scope=payload.replace_scope,
    )
    return IngestKnowledgeResponse(inserted=inserted)
