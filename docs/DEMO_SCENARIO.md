# Demo Scenario

Сквозной сценарий для защиты MVP: Tilda profile form -> FastAPI webhook -> Chainlit widget -> personalized recommendations.

## 1. Подготовка

Запустить PostgreSQL:

```powershell
docker compose up -d
```

Запустить backend:

```powershell
cd backend
.\venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Заполнить справочники и демо-блюда:

```powershell
cd backend
$env:PYTHONPATH="."
python scripts/seed_data.py
```

Seed создает демо-пользователя:

```text
email: demo@example.com
external_id: tilda-demo-1
allergens: peanuts, milk
diet: vegetarian
```

Опционально разметить аллергены и эмбеддинги:

```powershell
python scripts/run_allergen_pipeline.py
python scripts/reembed_dishes.py
```

Запустить Chainlit:

```powershell
cd chainlit_app
$env:BACKEND_API_URL="http://localhost:8000"
chainlit run app.py --host 0.0.0.0 --port 8001
```

## 2. Проверка webhook Tilda

Локальный form-urlencoded payload, аналогичный Tilda Forms:

```powershell
curl -X POST "http://localhost:8000/api/webhooks/tilda/profile" `
  -H "Content-Type: application/x-www-form-urlencoded" `
  -d "email=demo@example.com" `
  -d "full_name=Demo User" `
  -d "tilda_member_id=tilda-demo-1" `
  -d "allergen_codes=peanuts,milk" `
  -d "dietary_preference_codes=vegetarian" `
  -d "notes=не люблю острое"
```

Ожидаемый результат:

- backend создает или обновляет пользователя;
- в ответе есть `user_id`;
- в `product_events` появляется событие `profile_saved`.

## 3. Проверка Chainlit

Открыть:

```text
http://localhost:8001
```

В чате:

```text
/email demo@example.com
```

Затем:

```text
легкий ужин без арахиса
```

Ожидаемый результат:

- виджет находит backend profile по email;
- FastAPI выполняет поиск;
- блюда с аллергенами пользователя исключаются;
- пользователь видит объяснение, основанное на доступном составе.

## 4. Проверка рекомендаций

В Chainlit:

```text
/recommend легкий ужин
```

Ожидаемый результат:

- возвращаются персональные рекомендации;
- объяснения не обещают абсолютную безопасность;
- при отсутствии явных аллергенов есть рекомендация уточнить состав при высокой чувствительности.

## 5. Проверка истории

В Chainlit:

```text
/history
```

Ожидаемый результат:

- отображаются последние поисковые запросы;
- в backend есть записи `search_history`.

## 6. Tilda iframe

На странице Tilda вставить HTML-блок:

```html
<iframe
  src="https://<chainlit-domain>"
  title="AI Food Assistant"
  style="width: 100%; height: 760px; border: 0;"
  allow="clipboard-write"
></iframe>
```

Для локальной проверки вместо публичного домена:

```html
<iframe
  src="http://localhost:8001"
  title="AI Food Assistant"
  style="width: 100%; height: 760px; border: 0;"
  allow="clipboard-write"
></iframe>
```

## 7. Что показать на защите

- профиль пользователя в Tilda Forms;
- webhook response в FastAPI Swagger или логах;
- Chainlit-виджет внутри Tilda iframe;
- поиск с жесткой фильтрацией аллергенов;
- объяснение рекомендации;
- историю поиска.
