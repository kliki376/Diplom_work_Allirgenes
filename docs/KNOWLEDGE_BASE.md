# Knowledge Base Strategy

## Цель
Сделать управляемую БЗ для агентного слоя без хардкода в промптах.

## Формат хранения
- Таблица: `knowledge_items`
- Поля:
  - `scope` (тип знаний: `onboarding_question`, `query_alias`, `safety_rule`, ...)
  - `item_key` (уникальный ключ внутри scope)
  - `title`
  - `content`
  - `metadata_json`

## Источники наполнения (MVP)
1. `backend/data/knowledge/*.json` (ручная валидация)
2. Импорт через API `/api/knowledge/ingest`
3. Скрипт `backend/scripts/ingest_knowledge.py`

## Минимальные scope для старта
- `onboarding_question`: вопросы AI-опроса
- `query_alias`: словарь синонимов и нормализация запросов
- `safety_rule`: текстовые правила предупреждений (добавим следующим шагом)

## Процесс обновления
1. Добавить/изменить JSON-файлы в `backend/data/knowledge`.
2. Запустить `python backend/scripts/ingest_knowledge.py`.
3. Проверить `/api/knowledge`.
4. Зафиксировать изменения в git.
