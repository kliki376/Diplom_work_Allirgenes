import json
from pathlib import Path
from typing import Iterable, List

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from ..models import KnowledgeItem


def list_knowledge_items(db: Session, scope: str | None = None) -> List[KnowledgeItem]:
    stmt = select(KnowledgeItem).where(KnowledgeItem.is_active.is_(True))
    if scope:
        stmt = stmt.where(KnowledgeItem.scope == scope)
    return list(db.scalars(stmt.order_by(KnowledgeItem.scope, KnowledgeItem.item_key)).all())


def ingest_knowledge_records(
    db: Session,
    records: Iterable[dict],
    replace_scope: str | None = None,
) -> int:
    if replace_scope:
        db.execute(delete(KnowledgeItem).where(KnowledgeItem.scope == replace_scope))

    count = 0
    for rec in records:
        db.add(
            KnowledgeItem(
                scope=rec["scope"],
                item_key=rec["item_key"],
                title=rec.get("title"),
                content=rec["content"],
                metadata_json=rec.get("metadata_json", {}),
                is_active=True,
            )
        )
        count += 1
    db.commit()
    return count


def load_knowledge_from_directory(path: str) -> List[dict]:
    base = Path(path)
    if not base.exists():
        return []

    records: List[dict] = []
    for file in sorted(base.glob("*.json")):
        data = json.loads(file.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            data = [data]
        for item in data:
            records.append(
                {
                    "scope": item["scope"],
                    "item_key": item["item_key"],
                    "title": item.get("title"),
                    "content": item["content"],
                    "metadata_json": item.get("metadata_json", {}),
                }
            )
    return records
