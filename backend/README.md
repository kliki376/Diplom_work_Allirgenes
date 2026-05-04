# Backend

FastAPI backend MVP: профиль пользователя, Tilda webhook, семантический поиск, рекомендации, события и метрики.

## Структура

```text
backend/
|-- app/              # FastAPI application code
|-- scripts/          # CLI scripts: seed, allergen pipeline, embeddings, knowledge ingest
|-- tests/            # smoke and optional integration tests
|-- data/             # local knowledge base JSON files
|-- alembic/          # migration scaffold
|-- Dockerfile        # backend container image
`-- requirements.txt  # Python dependencies
```

## Основной запуск

```powershell
cd backend
.\venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Swagger: `http://localhost:8000/docs`

## Демо-данные

```powershell
cd backend
$env:PYTHONPATH="."
python scripts/seed_data.py
python scripts/run_allergen_pipeline.py
python scripts/reembed_dishes.py
```

`seed_data.py` создает демо-пользователя `demo@example.com`.

## Тесты

```powershell
$env:PYTHONPATH="backend"
.\.venv\Scripts\python.exe -m pytest backend/tests -q
```
