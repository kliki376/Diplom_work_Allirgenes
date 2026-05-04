# INSTALL - Инструкция по запуску проекта

## 1) Требования

- Python 3.12+
- Docker Desktop (Windows) или Docker Engine (Linux/macOS)
- OpenAI API key

Примечание: в текущем MVP используются `PostgreSQL + pgvector`, `FastAPI` и `Chainlit` как AI-виджет для Tilda iframe. Redis, n8n и отдельный frontend не используются.

## 2) Подготовка окружения

В корне проекта:

```powershell
copy .env.example .env
```

Откройте `.env` и заполните минимум:
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_DB`
- `OPENAI_API_KEY`
- `SECRET_KEY`

Рекомендуется также проверить:
- `POSTGRES_HOST=localhost`
- `POSTGRES_PORT=5432`

## 3) Запуск базы данных

```powershell
docker compose up -d
```

Зачем нужен Docker:

- он поднимает локальный `PostgreSQL` уже с расширением `pgvector`;
- это нужно для настоящего semantic search по embedding-векторам;
- backend и Chainlit можно запускать без Docker, но база для MVP ожидается PostgreSQL/pgvector, а не SQLite.

Проверка:

```powershell
docker compose ps
```

Должен быть запущен контейнер PostgreSQL (`food_delivery_postgres`).

## 4) Запуск backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 5) Проверка

- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- Health: `http://localhost:8000/health`

Пример проверки:

```powershell
curl http://localhost:8000/health
```

## 6) Запуск Chainlit-виджета

В отдельном терминале:

```powershell
cd chainlit_app
$env:BACKEND_API_URL="http://localhost:8000"
chainlit run app.py --host 0.0.0.0 --port 8001
```

Виджет будет доступен на `http://localhost:8001`.

Для быстрого демо можно задать пользователя заранее:

```powershell
$env:CHAINLIT_DEFAULT_USER_ID="1"
chainlit run app.py --host 0.0.0.0 --port 8001
```

## 7) Tilda iframe

На странице Tilda добавьте HTML-блок:

```html
<iframe
  src="https://<chainlit-domain>"
  title="AI Food Assistant"
  style="width: 100%; height: 760px; border: 0;"
  allow="clipboard-write"
></iframe>
```

Подробная инструкция: `docs/TILDA_INTEGRATION.md`.

## 8) Остановка

Остановить backend: `Ctrl + C` в терминале с uvicorn.

Остановить БД:

```powershell
docker compose down
```

Полная очистка с volume:

```powershell
docker compose down -v
```

## 9) Типичные проблемы

### Порт 5432 или 8000 занят

```powershell
netstat -ano | findstr :5432
netstat -ano | findstr :8000
```

Завершите конфликтующий процесс по PID.

### База не поднимается

```powershell
docker compose logs -f postgres
```

Проверьте корректность `POSTGRES_USER/POSTGRES_PASSWORD/POSTGRES_DB` в `.env`.

### Не устанавливаются зависимости Python

Убедитесь, что активирован `backend\venv` и версия Python 3.12+:

```powershell
python --version
```

---

Последнее обновление: 2026-03-06
