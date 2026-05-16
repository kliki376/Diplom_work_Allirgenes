# Backend

FastAPI backend для MVP доставки еды с учетом аллергенов. Он обслуживает статический frontend, каталог ресторанов и блюд, профили пользователей, корзинный сценарий заказов, историю заказов и дополнительные AI/semantic search endpoints.

## Структура

```text
backend/
|-- app/              # FastAPI application code
|-- scripts/          # seed, allergen pipeline, embeddings, knowledge ingest
|-- tests/            # smoke and optional integration tests
|-- data/             # local knowledge base JSON files
|-- alembic/          # migration scaffold
|-- Dockerfile        # backend container image
`-- requirements.txt  # Python dependencies
```

## Основной запуск

```powershell
$env:DATABASE_URL="sqlite:///D:/Diplom_work/database/frontend_demo.db"
$env:SECRET_KEY="frontend-demo-secret"
$env:PYTHONPATH="D:/Diplom_work/backend"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Сайт: `http://127.0.0.1:8000/site/`

Swagger: `http://127.0.0.1:8000/docs`

## Демо-данные

```powershell
$env:DATABASE_URL="sqlite:///D:/Diplom_work/database/frontend_demo.db"
$env:PYTHONPATH="D:/Diplom_work/backend"
.\.venv\Scripts\python.exe backend\scripts\seed_data.py
```

`seed_data.py` создает демо-пользователя, справочники аллергенов, рестораны и блюда для frontend.

## Основные API

- `GET /api/catalog/restaurants` - список ресторанов.
- `GET /api/catalog/restaurants/{restaurant_id}/dishes` - меню ресторана.
- `POST /api/orders` - создание заказа.
- `GET /api/orders?user_id=<id>` - история заказов.
- `DELETE /api/orders?user_id=<id>` - очистка заказов пользователя для тестов.
- `GET /api/profile/{user_id}` - профиль пользователя.
- `POST /api/profile` - создание/обновление профиля.

Legacy webhook endpoints в `app/routers/webhooks.py` сохранены только для обратной совместимости и не используются в основном демо.

## Тесты

```powershell
$env:PYTHONPATH="backend"
.\.venv\Scripts\python.exe -m pytest backend/tests -q
```
