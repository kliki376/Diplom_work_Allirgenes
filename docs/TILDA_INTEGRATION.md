# Tilda Integration Guide

Документ описывает клиентский слой MVP на Tilda: профиль пользователя через Tilda Forms, регистрация через Tilda Members и страница AI-виджета через iframe.

## 1. Backend endpoint

Профиль пользователя принимает endpoint:

```text
POST https://<backend-domain>/api/webhooks/tilda/profile
```

Для локальной проверки:

```text
POST http://localhost:8000/api/webhooks/tilda/profile
```

Если задан `TILDA_WEBHOOK_SECRET`, Tilda должна отправлять HTTP header:

```text
X-Tilda-Secret: <secret>
```

Endpoint принимает оба формата:

- `application/json`
- `application/x-www-form-urlencoded` / `multipart/form-data`

## 2. Tilda Members

Минимальная настройка:

1. Включить Tilda Members для проекта.
2. Создать закрытую страницу личного кабинета.
3. После регистрации вести пользователя на страницу профиля.
4. Email пользователя должен попадать в форму профиля как поле `email`.

Для MVP можно использовать email как стабильный идентификатор пользователя. Если доступен ID участника Tilda Members, передавайте его в поле `tilda_member_id`.

## 3. Tilda Form: профиль аллергенов

Создайте форму в личном кабинете пользователя.

Обязательные поля:

| Field name | Тип | Пример | Назначение |
|---|---|---|---|
| `email` | input/email | `demo@example.com` | идентификатор пользователя |
| `full_name` | input/text | `Анна Иванова` | имя пользователя |
| `tilda_member_id` | hidden/input | `12345` | внешний ID из Tilda, если есть |
| `allergen_codes` | checkbox/multiselect/text | `peanuts,milk` | коды аллергенов |
| `dietary_preference_codes` | checkbox/multiselect/text | `vegan,halal` | коды диет |
| `notes` | textarea | `не люблю острое` | дополнительные ограничения |

Backend также понимает алиасы:

- `name` вместо `full_name`
- `allergens` вместо `allergen_codes`
- `diets` вместо `dietary_preference_codes`
- `comment` вместо `notes`

## 4. Allergen codes

Значения чекбоксов должны быть именно такими:

| Код | Название в интерфейсе |
|---|---|
| `celery` | Сельдерей |
| `cereals_gluten` | Злаки с глютеном |
| `crustaceans` | Ракообразные |
| `eggs` | Яйца |
| `fish` | Рыба |
| `lupin` | Люпин |
| `milk` | Молоко |
| `molluscs` | Моллюски |
| `mustard` | Горчица |
| `peanuts` | Арахис |
| `sesame` | Кунжут |
| `soybeans` | Соя |
| `sulphites` | Сульфиты |
| `tree_nuts` | Орехи |

## 5. Diet codes

| Код | Название в интерфейсе |
|---|---|
| `vegan` | Веган |
| `vegetarian` | Вегетарианец |
| `keto` | Кето |
| `halal` | Халяль |

## 6. Webhook payload examples

JSON:

```json
{
  "email": "demo@example.com",
  "external_id": "tilda-member-123",
  "full_name": "Demo User",
  "allergen_codes": ["peanuts", "milk"],
  "dietary_preference_codes": ["vegan"],
  "notes": "не люблю острое"
}
```

Form payload:

```text
email=demo@example.com
full_name=Demo User
tilda_member_id=tilda-member-123
allergen_codes=peanuts,milk
dietary_preference_codes=vegan
notes=не люблю острое
```

Успешный ответ:

```json
{
  "user_id": 1,
  "email": "demo@example.com",
  "full_name": "Demo User",
  "external_id": "tilda-member-123",
  "allergen_codes": ["milk", "peanuts"],
  "dietary_preference_codes": ["vegan"],
  "notes": "не люблю острое",
  "updated_at": "2026-03-07T00:00:00Z"
}
```

## 7. Mock order button

For the MVP, the order button does not process payments or delivery. It sends a mock event to FastAPI:

```text
POST https://<backend-domain>/api/webhooks/tilda/order
```

JSON payload:

```json
{
  "email": "demo@example.com",
  "external_id": "tilda-member-123",
  "dish_id": 10,
  "dish_name": "Tomato Soup",
  "restaurant_name": "Test Kitchen",
  "quantity": 1,
  "comment": "Demo order from Tilda"
}
```

Form payload:

```text
email=demo@example.com
tilda_member_id=tilda-member-123
dish_id=10
dish_name=Tomato Soup
restaurant_name=Test Kitchen
quantity=1
comment=Demo order from Tilda
```

Successful response:

```json
{
  "event_id": 1,
  "event_name": "mock_order_created",
  "status": "mock_received",
  "user_id": 1
}
```

If `TILDA_WEBHOOK_SECRET` is enabled, send the same `X-Tilda-Secret` header as for the profile webhook.

## 8. AI widget page

В Tilda создайте отдельную страницу, например `/ai-assistant`.

Chainlit-виджет находится в папке:

```text
chainlit_app/
```

Локальный запуск:

```powershell
cd chainlit_app
$env:BACKEND_API_URL="http://localhost:8000"
chainlit run app.py --host 0.0.0.0 --port 8001
```

Добавьте HTML-блок:

```html
<section style="height: 760px; width: 100%;">
  <iframe
    src="https://<chainlit-domain>"
    title="AI Food Assistant"
    style="width: 100%; height: 100%; border: 0;"
    allow="clipboard-write"
  ></iframe>
</section>
```

Для локальной разработки Chainlit обычно будет:

```html
<iframe src="http://localhost:8001" title="AI Food Assistant"></iframe>
```

Команды внутри виджета:

- `/user 1` - выбрать backend user ID.
- `/email demo@example.com` - найти backend user ID по email из Tilda Members.
- `/recommend` - получить персональные рекомендации.
- `/recommend легкий ужин` - рекомендации с учетом запроса.
- `/history` - последние поисковые запросы.
- любой другой текст - семантический поиск.

## 9. Demo flow

1. Пользователь регистрируется через Tilda Members.
2. Открывает страницу профиля в Tilda.
3. Заполняет аллергенные и диетические ограничения.
4. Tilda отправляет форму на `/api/webhooks/tilda/profile`.
5. Backend создает или обновляет пользователя и профиль.
6. Пользователь открывает страницу AI-виджета.
7. Chainlit обращается к FastAPI endpoints:

```text
GET /api/search?user_id=<id>&q=<query>
GET /api/recommendations?user_id=<id>&q=<query>
GET /api/profile/<id>/history
GET /api/profile/lookup/by-identity?email=<email>
POST /api/events
```

## 10. Что нужно от владельца Tilda

Нужно будет предоставить:

- публичный домен Tilda проекта;
- URL backend, доступный из интернета;
- способ прокинуть email/ID Tilda Members в форму;
- финальный URL Chainlit-виджета;
- решение, нужен ли `TILDA_WEBHOOK_SECRET` для защиты webhook.
