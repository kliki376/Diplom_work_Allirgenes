# Chainlit AI Widget

Дополнительный экспериментальный AI-интерфейс для поиска и рекомендаций блюд. В текущем MVP основным интерфейсом является сайт из папки `frontend/`, а Chainlit можно запускать отдельно для демонстрации AI-части.

## Запуск

Из корня проекта:

```powershell
cd chainlit_app
$env:BACKEND_API_URL="http://127.0.0.1:8000"
chainlit run app.py --host 127.0.0.1 --port 8001
```

Если Chainlit падает с `Invalid value for '-d' / '--debug': 'release'`, очистите переменную `DEBUG`:

```powershell
$env:DEBUG=""
$env:BACKEND_API_URL="http://127.0.0.1:8000"
chainlit run app.py --headless --host 127.0.0.1 --port 8001
```

Если нужно зафиксировать пользователя для демо:

```powershell
$env:CHAINLIT_DEFAULT_USER_ID="1"
chainlit run app.py --host 127.0.0.1 --port 8001
```

## Команды в чате

- `/user 1` - выбрать backend user ID.
- `/email demo@example.com` - найти backend user ID по email.
- `/recommend` - получить персональные рекомендации.
- `/recommend легкий ужин` - рекомендации с учетом запроса.
- `/history` - последние поисковые запросы.
- Любой другой текст - семантический поиск блюд.

## Статус

Chainlit не нужен для основного пользовательского сценария доставки. Его можно оставить как дополнительную AI-демонстрацию или убрать из защиты, если фокус будет только на сайте.
