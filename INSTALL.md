# INSTALL - запуск проекта

## 1. Требования

- Python 3.12+
- Виртуальное окружение `.venv`
- SQLite для быстрого локального демо
- Docker Desktop только если нужен PostgreSQL/pgvector
- OpenAI API key только для AI/semantic search частей

В текущей версии MVP основной интерфейс - собственный сайт из папки `frontend/`, который отдается через FastAPI по адресу `/site/`. Внешний конструктор сайта не используется.

## 2. Быстрый запуск демо

Из корня проекта:

```powershell
$env:DATABASE_URL="sqlite:///D:/Diplom_work/database/frontend_demo.db"
$env:SECRET_KEY="frontend-demo-secret"
$env:PYTHONPATH="D:/Diplom_work/backend"
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Открыть сайт:

```text
http://127.0.0.1:8000/site/
```

Полезные адреса:

- API: `http://127.0.0.1:8000`
- Swagger: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`
- Рестораны: `http://127.0.0.1:8000/api/catalog/restaurants`

## 3. База данных

Для локального демо используется файл:

```text
database/frontend_demo.db
```

Его можно открыть через DB Browser for SQLite или проверить из PowerShell:

```powershell
.\.venv\Scripts\python.exe -c "import sqlite3; db=sqlite3.connect('database/frontend_demo.db'); print(db.execute('select name from sqlite_master where type=''table''').fetchall())"
```

Повторно заполнить демо-данные:

```powershell
$env:DATABASE_URL="sqlite:///D:/Diplom_work/database/frontend_demo.db"
$env:PYTHONPATH="D:/Diplom_work/backend"
.\.venv\Scripts\python.exe backend\scripts\seed_data.py
```

## 4. Что проверять в демо

1. Главная страница показывает рестораны и поиск.
2. Внутри ресторана отображаются блюда, состав и аллергены.
3. Без профиля видны все возможные аллергены блюда.
4. После входа/создания профиля выбранные аллергены подсвечиваются персонально.
5. Корзина принимает блюда и оформляет заказ.
6. Заказ сохраняется в базе и отображается в профиле пользователя.
7. Способ оплаты выбирается как заглушка: наличные, онлайн-карта или карта курьеру.

## 5. PostgreSQL-режим

Если нужен режим ближе к production, можно поднять PostgreSQL с pgvector:

```powershell
copy .env.example .env
docker compose up -d
```

После этого заполните переменные в `.env` и запускайте backend с PostgreSQL `DATABASE_URL`.

## 6. AI-помощник

Chainlit оставлен как экспериментальный дополнительный интерфейс. Он не является основным клиентским слоем проекта.

Запуск:

```powershell
cd chainlit_app
$env:BACKEND_API_URL="http://127.0.0.1:8000"
chainlit run app.py --host 127.0.0.1 --port 8001
```

## 7. Типичные проблемы

### Порт 8000 занят

```powershell
netstat -ano | findstr :8000
```

Завершите конфликтующий процесс по PID или запустите uvicorn на другом порту.

### База не находится

Проверьте, что `DATABASE_URL` указывает на:

```text
sqlite:///D:/Diplom_work/database/frontend_demo.db
```

### Зависимости Python не установлены

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

---

Последнее обновление: 2026-05-16
