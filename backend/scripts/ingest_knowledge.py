from app.config import get_settings
from app.database import SessionLocal
from app.services import ingest_knowledge_records, load_knowledge_from_directory


def run() -> None:
    settings = get_settings()
    records = load_knowledge_from_directory(settings.knowledge_base_dir)
    if not records:
        print(f"No knowledge records found in {settings.knowledge_base_dir}")
        return

    with SessionLocal() as db:
        inserted = ingest_knowledge_records(db=db, records=records)
    print(f"Ingested knowledge records: {inserted}")


if __name__ == "__main__":
    run()
