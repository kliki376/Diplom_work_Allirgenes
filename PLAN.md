# План разработки системы персонализированного подбора блюд

## Цель проекта
Разработка автоматизированной системы персонализированного подбора блюд для сервиса доставки с учётом диетических предпочтений и аллергенов (тестовое задание для IT-специалиста)

---

## Концепция системы

### Ключевая идея
**Мультивендорная платформа доставки еды** (аналог Яндекс.Еды) с AI-powered персонализацией:
- Множество ресторанов-партнёров
- Автоматический AI-парсинг состава блюд и определение аллергенов
- Семантический поиск через векторные embeddings
- Персонализированные рекомендации с объяснениями от LLM
- Жёсткая фильтрация по аллергенам для безопасности

### Основные компоненты
1. **База знаний**: Справочники ингредиентов, аллергенов, диет
2. **AI-парсинг**: Автоматическое извлечение аллергенов из описаний блюд
3. **Recommendation Engine**: Гибридная система (правила + семантика + LLM)
4. **Multi-vendor система**: Управление ресторанами и их меню
5. **Automation**: n8n workflows для обработки данных

---

## Технологический стек

### Backend
| Технология | Назначение |
|-----------|-----------|
| **FastAPI** | REST API, async endpoints |
| **PostgreSQL + pgvector** | Основная БД + векторный поиск |
| **Redis** | Кеширование LLM ответов, очереди |
| **SQLAlchemy + Alembic** | ORM и миграции |
| **n8n** | Workflow orchestration |

### AI/ML
| Технология | Назначение |
|-----------|-----------|
| **OpenAI GPT-4o-mini** | Парсинг ингредиентов, генерация объяснений |
| **OpenAI text-embedding-3-small** | Векторизация блюд для semantic search |
| **pgvector** | Хранение и поиск по векторам |

### Frontend
| Технология | Назначение |
|-----------|-----------|
| **React 18 + TypeScript** | Клиентское приложение |
| **Vite** | Build tool |
| **Axios** | HTTP клиент |
| **shadcn/ui + Tailwind** | UI компоненты |

### DevOps
| Технология | Назначение |
|-----------|-----------|
| **Docker + Docker Compose** | Контейнеризация |
| **GitHub** | Version control |

---

## Архитектура БД (PostgreSQL)

### Основные таблицы

```sql
-- Справочники
allergens (id, name, severity_level, icon_url)
diet_types (id, name, description, excluded_keywords[])

-- Рестораны
restaurants (
    id, name, address, cuisine_type, rating,
    delivery_time_min, delivery_cost, is_active, is_approved,
    coordinates, owner_id
)

-- Блюда
dishes (
    id, restaurant_id, name, description, price, 
    category, cuisine_type, image_url,
    raw_ingredients_text,      -- сырой текст от ресторана
    parsed_ingredients[],      -- распознано AI
    allergens[],               -- массив аллергенов
    calories, protein, fats, carbs,
    embedding vector(768),     -- для semantic search
    status                     -- active/processing/pending
)

-- Пользователи
users (id, email, password_hash, role, created_at)
-- role: customer / vendor / admin

user_profile (
    user_id, 
    allergens[],               -- массив ID аллергенов
    diet_type_id,
    preferred_cuisines[],
    disliked_ingredients[],
    address, coordinates
)

-- История заказов
orders (id, user_id, restaurant_id, status, total, created_at)
order_items (order_id, dish_id, quantity, price)
```

---

## Ключевые фичи

### 1. AI-парсинг блюд (через n8n)
**Workflow**: Ресторан добавляет блюдо → n8n автоматически:
1. Извлекает ингредиенты из описания (OpenAI)
2. Определяет аллергены
3. Генерирует embedding для semantic search
4. Обновляет статус блюда в БД

### 2. Фильтрация по аллергенам (жёсткие правила)
```sql
-- SQL запрос: исключить блюда с аллергенами пользователя
SELECT * FROM dishes 
WHERE NOT (allergens && user.allergens)  -- массивы не пересекаются
```

### 3. Семантический поиск
```python
# Пользователь: "хочу что-то лёгкое на ужин"
embedding = openai.embeddings.create(input=query)
# Поиск похожих блюд через pgvector
SELECT *, 1 - (embedding <=> query_embedding) as similarity
FROM dishes WHERE ...
ORDER BY embedding <=> query_embedding
LIMIT 10
```

### 4. AI-объяснения рекомендаций
```
LLM генерирует для каждого блюда:
"Том Ям подходит вам, потому что:
- Не содержит орехов (ваш аллерген)
- Острое блюдо (вы любите острое)
- Тайская кухня (ваше предпочтение)
- Лёгкое на ужин (ваш запрос)"
```

### 5. Multi-vendor панель
- Vendor регистрация с approval workflow
- Dashboard с аналитикой заказов
- Добавление блюд с автоматическим AI-анализом

---

## План разработки (4 недели)

### Неделя 1: Backend Core + Database
**Дни 1-3:**
- ✅ Настройка проекта и Docker Compose
- ✅ PostgreSQL схема + pgvector extension
- ✅ SQLAlchemy модели + Alembic миграции
- ✅ FastAPI структура проекта

**Дни 4-5:**
- ✅ JWT аутентификация (users/vendors)
- ✅ CRUD endpoints для ресторанов
- ✅ CRUD endpoints для блюд

**Дни 6-7:**
- ✅ Базовые роутеры и валидация (Pydantic)
- ✅ Seed скрипты с тестовыми данными

---

### Неделя 2: AI Integration + n8n Workflows
**Дни 8-10:**
- ✅ Интеграция OpenAI API
- ✅ Функция парсинга ингредиентов и аллергенов
- ✅ Генерация embeddings для блюд
- ✅ Настройка n8n в Docker

**Дни 11-12:**
- ✅ n8n Workflow #1: AI-обработка новых блюд
  - Webhook → OpenAI парсинг → PostgreSQL update
- ✅ n8n Workflow #2: Email рассылка рекомендаций (опционально)

**Дни 13-14:**
- ✅ Тестирование AI-парсинга
- ✅ Настройка Redis для кеширования

---

### Неделя 3: Recommendation Engine + Frontend
**Дни 15-17:**
- ✅ Алгоритм фильтрации по аллергенам (SQL)
- ✅ Алгоритм фильтрации по диетам
- ✅ Semantic search endpoint
- ✅ Recommendation endpoint с scoring
- ✅ LLM генерация объяснений

**Дни 18-19:**
- ✅ React проект setup (Vite + TypeScript)
- ✅ Базовые компоненты: DishCard, AllergenBadge
- ✅ Страницы: HomePage, RestaurantPage, ProfilePage

**Дни 20-21:**
- ✅ API интеграция (Axios)
- ✅ Страница рекомендаций с AI-объяснениями
- ✅ User profile: выбор аллергенов и диеты

---

### Неделя 4: Vendor Dashboard + Polish
**Дни 22-24:**
- ✅ Vendor Dashboard (React)
- ✅ Форма добавления блюда
- ✅ Отображение AI-распознанных аллергенов
- ✅ Статистика заказов для вендора

**Дни 25-26:**
- ✅ Docker Compose финализация
- ✅ README с инструкциями запуска
- ✅ Документация API (Swagger)
- ✅ Unit тесты критичной логики

**Дни 27-28:**
- ✅ Подготовка демо-презентации
- ✅ Видео демо (3-5 минут)
- ✅ Финальное тестирование

---

## API Endpoints

### Authentication
```
POST /api/auth/register          # Регистрация (customer/vendor)
POST /api/auth/login             # Вход
GET  /api/auth/me                # Текущий пользователь
```

### Рестораны
```
GET  /api/restaurants            # Список ресторанов (с фильтрами)
GET  /api/restaurants/{id}       # Детали ресторана
POST /api/restaurants            # Создать (vendor only)
GET  /api/restaurants/safe       # Рестораны с >70% подходящих блюд
```

### Блюда
```
GET  /api/dishes                 # Все блюда (с фильтрацией)
GET  /api/dishes/{id}            # Детали блюда
POST /api/dishes                 # Добавить (vendor only) → триггер n8n
GET  /api/dishes/search          # Semantic search
```

### Рекомендации (AI)
```
GET  /api/recommendations        # Персональные топ-10
POST /api/recommendations/feedback  # Лайк/дизлайк
```

### User Profile
```
GET  /api/users/profile          # Профиль пользователя
PUT  /api/users/allergens        # Обновить аллергены
PUT  /api/users/preferences      # Обновить предпочтения
```

### Webhooks (для n8n)
```
POST /api/webhooks/n8n/dish-processed  # n8n возвращает результат парсинга
```

---

## n8n Workflows

### Workflow 1: AI-обработка нового блюда
```
Webhook (POST /webhook/process-dish)
    ↓
Set Variables (dish_id, name, description)
    ↓
OpenAI Node (парсинг ингредиентов + аллергены)
    ↓
OpenAI Node (генерация embedding)
    ↓
PostgreSQL Node (UPDATE dishes)
    ↓
HTTP Request (уведомить backend)
    ↓
IF error → Slack/Email уведомление админу
```

### Workflow 2: Еженедельные рекомендации (опционально)
```
Cron Trigger (каждый понедельник 10:00)
    ↓
PostgreSQL (SELECT активные пользователи)
    ↓
Loop Over Items
    ↓
HTTP Request (GET /api/recommendations?user_id=X)
    ↓
OpenAI Node (генерация персонального email)
    ↓
Gmail/SendGrid Node (отправка)
```

---

## Демо-сценарии

### Сценарий 1: Регистрация пользователя с аллергиями
1. Пользователь регистрируется
2. Выбирает аллергии: "орехи", "лактоза"
3. Выбирает диету: "веган"
4. Система показывает главную с безопасными блюдами

### Сценарий 2: AI-парсинг блюда
1. Вендор добавляет новое блюдо: "Том Ям с креветками"
2. Описание: "Острый суп с креветками, кокосовым молоком..."
3. n8n автоматически определяет: аллергены = ["моллюски", "лактоза"]
4. Блюдо становится активным с бейджами аллергенов

### Сценарий 3: Персонализированные рекомендации
1. Пользователь пишет: "хочу что-то лёгкое на ужин"
2. Система:
   - Фильтрует по аллергенам (исключает орехи, молочку)
   - Semantic search: находит лёгкие блюда
   - LLM генерирует объяснения для каждого
3. Показывает топ-10 с AI-объяснениями

### Сценарий 4: Безопасные рестораны
1. Пользователь открывает раздел "Безопасные для вас"
2. Система показывает рестораны где >70% блюд подходят
3. Для каждого: бейдж "85% блюд подходят вам"

---

## Метрики успеха

### Для демонстрации работодателю
- ✅ Работающее приложение в Docker
- ✅ AI корректно определяет аллергены (>90% точность)
- ✅ Semantic search работает на естественном языке
- ✅ n8n workflows визуально демонстрируют автоматизацию
- ✅ Чистый, документированный код
- ✅ Инструкции запуска в README

### Технические показатели
- Время ответа API: <200ms (без AI)
- Время AI-парсинга блюда: <3 сек
- Поддержка 100+ ресторанов, 1000+ блюд
- 14 категорий аллергенов
- 5+ типов диет

---

## Преимущества решения

### Уникальные фичи
1. **AI-автоматизация**: Вендор не вводит аллергены вручную
2. **Semantic search**: Естественный язык вместо фильтров
3. **Объяснения**: Пользователь понимает, почему блюдо рекомендовано
4. **n8n orchestration**: Визуальные workflows для автоматизации
5. **Multi-vendor**: Полноценная платформа, не один ресторан

### Современный стек
- FastAPI (высокая производительность)
- React + TypeScript (типобезопасность)
- PostgreSQL + pgvector (production-ready)
- OpenAI API (state-of-the-art AI)
- n8n (enterprise automation)
- Docker (легкий deploy)

---

## Риски и митигация

| Риск | Митигация |
|------|-----------|
| OpenAI API недоступен | Fallback на простые правила + ручная разметка |
| Высокая стоимость LLM | Кеширование в Redis, batch processing |
| Ошибки AI-парсинга | Vендор может исправить вручную + feedback loop |
| Сложность настройки | Docker Compose с готовыми конфигами + документация |

---

## Следующие шаги после MVP

### Возможные улучшения
1. **Collaborative filtering**: Учёт "похожих пользователей"
2. **Computer Vision**: Распознавание блюд по фото
3. **Telegram/WhatsApp bot**: Заказ через мессенджеры
4. **A/B тестирование**: Оптимизация алгоритма рекомендаций
5. **Real-time tracking**: Отслеживание доставки
6. **Nutrition goals**: Планирование рациона на неделю
7. **Social features**: Отзывы, рейтинги, share рецептов

---

## Ресурсы и референсы

### GitHub проекты для изучения
- **FoodOnline**: Multi-vendor архитектура (Django)
- **AllergyDelight**: Логика фильтрации аллергенов
- **TOMATO**: Современный MERN стек
- **AllergySavvy**: ML для детекции аллергенов
- **RecipeKG**: Knowledge graph рецептов

### Датасеты
- USDA FoodData Central (нутриенты)
- RecipeKG (рецепты + nutrition)
- Food allergen datasets (маппинги)

### Документация
- OpenAI API docs
- pgvector GitHub
- n8n documentation
- FastAPI guide

---

**Создано**: 29 января 2026
**Автор**: План на основе анализа требований
**Версия**: 1.0
