# SafeBite Delivery (Diploma MVP)

Сервис доставки еды с персональной фильтрацией блюд по аллергенам. Пользователь выбирает рестораны и блюда, сохраняет профиль аллергенов, собирает корзину и оформляет демо-заказ. Система подсвечивает блюда, которые подходят или конфликтуют с профилем пользователя.

## Актуальный сценарий

1. Пользователь открывает локальный сайт доставки.
2. Выбирает ресторан и смотрит блюда с фото, составом и аллергенами.
3. Заходит в профиль, указывает email, телефон, адрес и аллергены.
4. Возвращается в каталог: блюда получают персональные статусы `Подходит` / `Есть риск`.
5. Пользователь добавляет блюда в корзину.
6. Вводит адрес, телефон, комментарий и выбирает способ оплаты-заглушку.
7. Заказ сохраняется в базе и отображается в истории профиля.

## Что реализовано

- Статический frontend в стиле доставки еды: рестораны, меню, карточки блюд, корзина, профиль.
- Профиль пользователя: email, имя, телефон, адрес, аллергены.
- Карточки аллергенов с изображениями.
- Персональная проверка блюд по аллергенам пользователя.
- Корзина и оформление демо-заказа.
- История заказов хранится в базе данных.
- Выбор оплаты-заглушки: наличные, онлайн-карта, карта курьеру.
- Окно добавления карты без реальной проверки и без списаний.
- Каталог из 11 ресторанов и 32 блюд.
- FastAPI backend с API профиля, каталога, поиска, рекомендаций, заказов и событий.
- SQLite demo database для быстрого локального запуска.
- PostgreSQL/pgvector SQL-схема как база для production-like варианта.

## Что не используется

Старый вариант на внешнем конструкторе больше не является клиентским слоем проекта. Legacy webhook-код сохранен как совместимость/задел, но основной пользовательский сценарий реализован в `frontend/`.

Chainlit не является главным интерфейсом. Его можно оставить как экспериментальный AI-помощник, но дипломный демо-сценарий сейчас строится вокруг сайта доставки.

Реальная оплата не подключается. Реальная логистика доставки тоже не реализуется.

## Стек

- Python 3.12+
- FastAPI
- SQLAlchemy
- SQLite для локального frontend-demo
- PostgreSQL + pgvector как целевая БД для семантического поиска
- OpenAI API как планируемый AI-слой
- Static HTML/CSS/JS frontend без npm и сборки
- Docker Compose для PostgreSQL/pgvector

## Быстрый запуск

Из корня проекта:

```powershell
$env:DATABASE_URL="sqlite:///D:/Diplom_work/database/frontend_demo.db"
$env:SECRET_KEY="frontend-demo-secret"
$env:PYTHONPATH="D:/Diplom_work/backend"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Сайт:

```text
http://127.0.0.1:8000/site/
```

API docs:

```text
http://127.0.0.1:8000/docs
```

## Обновление demo-данных

```powershell
$env:DATABASE_URL="sqlite:///D:/Diplom_work/database/frontend_demo.db"
$env:SECRET_KEY="frontend-demo-secret"
$env:PYTHONPATH="D:/Diplom_work/backend"
.\.venv\Scripts\python.exe backend\scripts\seed_data.py
```

## Быстрая проверка API

```powershell
.\.venv\Scripts\python.exe backend\scripts\quick_check.py --base-url http://127.0.0.1:8000
```

Скрипт проверяет здоровье backend, профиль, поиск, рекомендации, mock webhook-совместимость и метрики.

## Структура проекта

```text
Diplom_work/
|-- backend/                 # FastAPI backend
|   |-- app/                 # models, routers, schemas, services
|   |-- scripts/             # seed, checks, pipelines
|   |-- tests/               # smoke/integration tests
|   `-- requirements.txt
|-- frontend/                # основной пользовательский сайт доставки
|-- database/                # frontend_demo.db + SQL scripts + README
|-- docs/                    # demo, ER, knowledge docs
|-- chainlit_app/            # optional experimental AI assistant
|-- runtime/                 # local logs, ignored by git
|-- docker-compose.yml
|-- INSTALL.md
|-- PRD.md
|-- TODO.md
`-- README.md
```

## Основные API

- `GET /health`
- `POST /api/profile/users`
- `GET /api/profile/lookup/by-identity`
- `GET /api/profile/{user_id}`
- `PUT /api/profile/{user_id}`
- `GET /api/catalog/restaurants`
- `GET /api/catalog/restaurants/{restaurant_id}/dishes`
- `GET /api/search`
- `GET /api/recommendations`
- `POST /api/orders`
- `GET /api/orders?user_id=...`
- `DELETE /api/orders?user_id=...`

## Документация

- [PRD](./PRD.md)
- [TODO](./TODO.md)
- [INSTALL](./INSTALL.md)
- [Demo Scenario](./docs/DEMO_SCENARIO.md)
- [ER Diagram](./docs/ER_DIAGRAM.md)
- [Knowledge Base](./docs/KNOWLEDGE_BASE.md)
- [Database README](./database/README.md)

---

Статус: active development  
Последнее обновление: 2026-05-16
