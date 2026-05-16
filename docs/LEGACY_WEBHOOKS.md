# Legacy Webhooks

Этот документ заменяет старую инструкцию по внешнему конструктору сайта. В актуальной версии проекта он не используется: основной клиентский слой находится в `frontend/`, а сайт доступен через FastAPI по адресу `/site/`.

## Что осталось в коде

В backend сохранены старые webhook endpoints:

```text
POST /api/webhooks/tilda/profile
POST /api/webhooks/tilda/order
```

Они оставлены только как legacy-совместимость и запасной вариант для внешних форм. Основной сценарий регистрации, профиля, корзины и заказов работает через собственный frontend и API.

## Основной сценарий теперь

1. Пользователь открывает `http://127.0.0.1:8000/site/`.
2. Выбирает ресторан и блюда.
3. Создает профиль с телефоном, адресом и аллергенами.
4. Добавляет блюда в корзину.
5. Выбирает способ оплаты-заглушку.
6. Оформляет заказ.
7. Заказ сохраняется в `database/frontend_demo.db`.

## Актуальные API

```text
GET /api/catalog/restaurants
GET /api/catalog/restaurants/{restaurant_id}/dishes
POST /api/profile
GET /api/profile/{user_id}
POST /api/orders
GET /api/orders?user_id=<id>
DELETE /api/orders?user_id=<id>
```

## Что делать с этим файлом

Файл можно оставить как пояснение, почему в коде встречается старый путь `/api/webhooks/tilda/...`. Для защиты и текущего демо используйте `README.md`, `INSTALL.md`, `PRD.md` и `docs/DEMO_SCENARIO.md`.
