# Food Recommendation System (Diploma MVP)

Система персонализированного подбора блюд с фокусом на аллергенную безопасность, семантический поиск и AI-объяснения.

## Описание проекта (из PRD)

Платформа помогает пользователю безопасно выбирать блюда с учётом аллергий и диетических предпочтений.  
Сценарий использования:
- пользователь регистрируется через `Tilda Members`;
- заполняет профиль аллергенов и диет в `Tilda Forms`;
- данные профиля отправляются в `FastAPI` через webhook;
- пользователь взаимодействует с AI-виджетом `Chainlit`, получает поиск и рекомендации;
- система показывает объяснение, почему блюдо подходит или не подходит под профиль.

## Цели проекта

### Бизнес-цели
- Продемонстрировать рабочий MVP AI-парсинга аллергенов из описаний блюд.
- Реализовать семантический поиск на `pgvector` + `text-embedding-3-small`.
- Выдавать персональные рекомендации с объяснениями от LLM.
- Подготовить архитектуру к дальнейшему масштабированию.

### Пользовательские цели
- Быстро находить безопасные блюда без ручного анализа каждого состава.
- Искать блюда на естественном языке с учётом персонального профиля.
- Получать понятные объяснения по включению/исключению блюда из выдачи.
- Легко управлять аллергенами и диетическими предпочтениями в профиле.

## Ключевые задачи MVP

- Профиль пользователя: 14 EU major allergens + диетические предпочтения.
- AI-парсинг блюд: автоопределение аллергенов из описаний.
- Векторизация блюд: хранение и поиск через `pgvector`.
- Семантический поиск: релевантная выдача + жёсткая фильтрация по аллергенам.
- Персональные рекомендации: ранжирование + LLM-объяснения.
- Интеграция `Tilda` и `FastAPI` через webhook.
- Встраивание `Chainlit` в `Tilda` через iframe.

## Tilda-интеграция

Клиентский слой MVP делается на `Tilda`, а не как отдельный frontend-проект. Основной контракт:

- `Tilda Members` отвечает за регистрацию и доступ в личный кабинет.
- `Tilda Forms` отправляет профиль аллергенов и диет в `FastAPI`.
- `Chainlit` встраивается на страницу Tilda через HTML-блок `iframe`.

Подробная инструкция: [docs/TILDA_INTEGRATION.md](./docs/TILDA_INTEGRATION.md).
Код AI-виджета: [chainlit_app](./chainlit_app).

## Что реализуется на Tilda

Tilda в проекте выступает как клиентский слой (presentation layer), а вся бизнес-логика и данные живут в backend.

- Публичный лендинг: ценностное предложение сервиса, сценарии использования, CTA.
- Регистрация и вход: через `Tilda Members`.
- Личный кабинет: форма профиля аллергенов и диетических предпочтений через `Tilda Forms`.
- Страница AI-помощника: встраивание `Chainlit` через iframe в HTML-блок Tilda.
- Экран заказа (MVP): кнопка «Заказать» как mock-сценарий с отправкой данных в backend.

## Взаимодействие клиента (user flow)

1. Пользователь заходит на сайт и авторизуется через `Tilda Members`.
2. После входа открывается всплывающая AI-форма (чат/опросник), где агент задаёт вопросы про аллергены и пищевые предпочтения.
3. Ответы пользователя отправляются через webhook в `FastAPI` и сохраняются в `PostgreSQL` как профиль пользователя.
4. На основе сохранённого профиля backend выполняет персональную фильтрацию и семантический подбор.
5. Пользователь получает только релевантные и безопасные для него рекомендации, с объяснением причин выбора.
6. При необходимости пользователь уточняет запрос в AI-виджете и получает обновлённую персональную выдачу.

Ключевая логика: профиль формируется из ответов пользователя один раз, после чего система автоматически подстраивает результаты под его ограничения и предпочтения.

## B2B-модель: backend для ресторанов и магазинов

Backend проектируется как единая платформа, которую могут использовать несколько партнёров одновременно (рестораны, дарксторы, продуктовые магазины).

- Мультивендорная модель данных: каждый товар/блюдо связан с конкретным поставщиком (vendor).
- Единые API-контракты для интеграции каталогов разных партнёров.
- Единая система AI-обработки: парсинг аллергенов, эмбеддинги, объяснения.
- Персонализация на стороне пользователя сохраняется независимо от конкретного поставщика.
- Возможность масштабирования: добавление новых вендоров без изменения клиентского слоя на Tilda.

## Актуальный статус

Проект приведён к целевой архитектуре из PRD:
- Presentation Layer: `Tilda`
- AI Widget Layer: `Chainlit` (встраивание через iframe)
- Backend Layer: `FastAPI`
- Data Layer: `PostgreSQL + pgvector`
- AI Layer: `OpenAI (GPT-4o-mini, text-embedding-3-small)`

## Что уже есть

- Базовая структура backend-проекта
- `docker-compose.yml` для PostgreSQL (pgvector)
- Базовый FastAPI-приложение (`/`, `/health`, `/docs`)
- Расширенный seed-набор ресторанов и блюд для демо
- Статический тестовый frontend для проверки профиля, поиска, рекомендаций и mock-заказа
- Chainlit AI-виджет для Tilda iframe
- Документы проекта: `PRD.md`, `TODO.md`, `PLAN.md`

## Текущий стек

- Python 3.12+
- FastAPI
- PostgreSQL (образ `ankane/pgvector`)
- SQLAlchemy / Alembic (по плану проекта)
- OpenAI API (по плану проекта)
- Docker Compose (для БД)

## Быстрый запуск

### 1. Подготовка окружения

```bash
cp .env.example .env
```

Заполните переменные в `.env` (минимум параметры PostgreSQL и OpenAI API key).

### 2. Запуск PostgreSQL

```bash
docker compose up -d
```

Проверка:
- PostgreSQL: `localhost:5432`

### 3. Запуск backend локально

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API будет доступен на `http://localhost:8000`.

### 4. Документация API

- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 5. Тестовый frontend

Откройте в браузере:

```text
frontend/index.html
```

Frontend по умолчанию обращается к `http://localhost:8000`. URL backend можно поменять прямо в интерфейсе.

### 6. Быстрая проверка демо

Когда backend уже запущен и база заполнена seed-данными, весь основной MVP-сценарий можно проверить одной командой:

```powershell
.\.venv\Scripts\python.exe backend\scripts\quick_check.py
```

Скрипт проверяет:
- `/health`;
- webhook профиля Tilda;
- аллергенную безопасность поиска;
- аллергенную безопасность рекомендаций;
- webhook mock-заказа Tilda;
- базовую сводку API-метрик.

Если backend запущен не на стандартном порту:

```powershell
.\.venv\Scripts\python.exe backend\scripts\quick_check.py --base-url http://127.0.0.1:8000
```

## Структура проекта

```text
Diplom_work/
|-- backend/                 # FastAPI backend
|   |-- app/                 # application code: models, routers, schemas, services
|   |-- scripts/             # seed, allergen pipeline, embeddings, knowledge ingest
|   |-- tests/               # smoke and optional pgvector tests
|   |-- data/                # local knowledge base JSON
|   |-- Dockerfile
|   `-- requirements.txt
|-- chainlit_app/            # AI widget embedded into Tilda through iframe
|-- frontend/                # static delivery-style customer frontend demo
|-- database/                # SQLite demo DB + PostgreSQL/pgvector SQL scripts
|-- docs/                    # Tilda/demo/ER/knowledge docs
|-- runtime/                 # local runtime logs, ignored by git
|-- docker-compose.yml       # local PostgreSQL + pgvector
|-- .env.example             # environment template
|-- INSTALL.md               # local runbook
|-- PRD.md
|-- TODO.md
|-- PLAN.md
`-- README.md
```

Главная навигация держится в этом README, чтобы не плодить лишние файлы в каждой папке.

## Зачем Docker

Docker в MVP нужен прежде всего для локального `PostgreSQL + pgvector`.

Почему не просто SQLite:

- `pgvector` нужен для настоящего semantic search по embeddings;
- PostgreSQL ближе к production-сценарию;
- на Windows проще поднять готовый контейнер `ankane/pgvector`, чем вручную ставить PostgreSQL и расширение vector;
- база запускается одинаково на любом компьютере через `docker compose up -d`.

Backend и Chainlit можно запускать локально из Python venv, а Docker держит только инфраструктуру базы.

## Что в работе (MVP)

- AI-парсинг аллергенов (14 EU allergens)
- Генерация и хранение эмбеддингов блюд
- Семантический поиск с жёсткой фильтрацией по профилю
- Персональные рекомендации с LLM-объяснениями
- Интеграция `Tilda Forms/Members` с FastAPI через webhook
- Встраивание `Chainlit` в Tilda через iframe

## Документация

- [PRD](./PRD.md)
- [TODO](./TODO.md)
- [PLAN](./PLAN.md)
- [INSTALL](./INSTALL.md)
- [Tilda Integration](./docs/TILDA_INTEGRATION.md)
- [Demo Scenario](./docs/DEMO_SCENARIO.md)
- [ER Diagram](./docs/ER_DIAGRAM.md)
- [Knowledge Base](./docs/KNOWLEDGE_BASE.md)

---

Статус: In active development  
Последнее обновление: 2026-03-06
