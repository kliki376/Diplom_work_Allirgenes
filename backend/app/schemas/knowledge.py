from typing import Any, Dict, List, Optional

from pydantic import BaseModel


class KnowledgeItemIn(BaseModel):
    scope: str
    item_key: str
    title: Optional[str] = None
    content: str
    metadata_json: Dict[str, Any] = {}


class KnowledgeItemOut(BaseModel):
    id: int
    scope: str
    item_key: str
    title: Optional[str] = None
    content: str
    metadata_json: Dict[str, Any]


class IngestKnowledgeRequest(BaseModel):
    items: List[KnowledgeItemIn]
    replace_scope: Optional[str] = None


class IngestKnowledgeResponse(BaseModel):
    inserted: int
