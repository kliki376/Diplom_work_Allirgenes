# 🚀 Инструкция по установке и запуску проекта

## Предварительные требования

- Python 3.12+
- Node.js 18+
- Docker Desktop (для PostgreSQL и Redis)
- OpenAI API ключ

---

## 📦 Установка

### 1. Клонирование репозитория

```bash
cd d:\Diplom_work
```

### 2. Настройка переменных окружения

```bash
# Создать файл .env из шаблона
copy .env.example .env

# Отредактировать .env и добавить:
# - OPENAI_API_KEY
# - SECRET_KEY (можно сгенерировать: openssl rand -hex 32)
# - Пароли для БД
# - URL вашего n8n сервера
```

---

## 🐘 Запуск инфраструктуры (PostgreSQL + Redis)

```bash
# Запустить PostgreSQL и Redis в Docker
docker-compose up -d

# Проверить статус
docker-compose ps
```

Это запустит:
- PostgreSQL с pgvector на порту 5432
- Redis на порту 6379

---

## 🐍 Backend Setup (Python/FastAPI)

### 1. Создать виртуальное окружение

```bash
cd backend

# Создать venv
python -m venv venv

# Активировать venv
.\venv\Scripts\activate  # Windows PowerShell
# или
venv\Scripts\activate.bat  # Windows CMD
```

### 2. Установить зависимости

```bash
pip install -r requirements.txt
```

### 3. Настроить Alembic и применить миграции

```bash
# Инициализировать Alembic (если еще не сделано)
alembic init alembic

# Применить миграции
alembic upgrade head
```

### 4. Запустить backend сервер

```bash
# Из папки backend с активированным venv
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend будет доступен на:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## ⚛️ Frontend Setup (React/Vite)

### 1. Установить зависимости

```bash
cd frontend

# Установить npm пакеты
npm install
```

### 2. Запустить dev сервер

```bash
npm run dev
```

Frontend будет доступен на:
- http://localhost:5173

---

## ✅ Проверка установки

### 1. Проверить Docker сервисы

```bash
docker-compose ps
```

Должны быть запущены:
- food_delivery_postgres (healthy)
- food_delivery_redis (healthy)

### 2. Проверить Backend

```bash
# В браузере или curl
curl http://localhost:8000/health
```

Ответ должен быть:
```json
{
  "status": "healthy",
  "database": "connected",
  "redis": "connected"
}
```

### 3. Проверить Frontend

Открыть http://localhost:5173 в браузере

---

## 📊 Заполнение тестовыми данными

```bash
cd backend

# Активировать venv если не активен
.\venv\Scripts\activate

# Запустить seed скрипт
python scripts/seed_data.py
```

---

## 🧪 Запуск тестов

### Backend тесты

```bash
cd backend
.\venv\Scripts\activate
pytest
```

### Frontend тесты

```bash
cd frontend
npm test
```

---

## 🛑 Остановка сервисов

### Остановить Backend
`Ctrl+C` в терминале где запущен uvicorn

### Остановить Frontend
`Ctrl+C` в терминале где запущен npm dev

### Остановить Docker сервисы

```bash
docker-compose down
```

Для полной очистки (включая volumes):
```bash
docker-compose down -v
```

---

## 🔄 Типичный рабочий процесс

### Запуск для разработки

```powershell
# Терминал 1: Docker сервисы
docker-compose up

# Терминал 2: Backend
cd backend
.\venv\Scripts\activate
uvicorn app.main:app --reload

# Терминал 3: Frontend
cd frontend
npm run dev
```

### Работа с миграциями

```bash
cd backend
.\venv\Scripts\activate

# Создать новую миграцию
alembic revision --autogenerate -m "Add new table"

# Применить миграции
alembic upgrade head

# Откатить миграцию
alembic downgrade -1
```

---

## 🐛 Troubleshooting

### Python не найден
```bash
# Убедитесь что Python 3.12+ установлен
python --version

# Обновите PATH если нужно
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
```

### Порты заняты
```bash
# Проверить какой процесс использует порт
netstat -ano | findstr :8000
netstat -ano | findstr :5432
netstat -ano | findstr :6379

# Остановить процесс по PID
Stop-Process -Id <PID>
```

### Docker проблемы
```bash
# Пересоздать контейнеры
docker-compose down -v
docker-compose up -d --build

# Проверить логи
docker-compose logs -f postgres
docker-compose logs -f redis
```

### Database connection refused
```bash
# Проверить что PostgreSQL запущен
docker-compose ps

# Проверить подключение
docker-compose exec postgres psql -U food_delivery_user -d food_delivery_db
```

---

## 📝 Примечания

- Backend использует auto-reload при изменении файлов
- Frontend использует HMR (Hot Module Replacement)
- Изменения в .env требуют перезапуска сервисов
- Миграции БД нужно применять вручную после изменения моделей

---

**Последнее обновление**: 29 января 2026
