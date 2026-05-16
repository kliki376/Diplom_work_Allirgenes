# Chainlit AI Widget

Минимальный AI-виджет для встраивания в Tilda через iframe.

## Запуск

Из корня проекта:

```powershell
cd chainlit_app
$env:BACKEND_API_URL="http://localhost:8000"
chainlit run app.py --host 0.0.0.0 --port 8001
```

If Chainlit fails with `Invalid value for '-d' / '--debug': 'release'`, clear the inherited `DEBUG` variable before starting it:

```powershell
$env:DEBUG=""
$env:BACKEND_API_URL="http://localhost:8000"
chainlit run app.py --headless --host 127.0.0.1 --port 8001
```

Если нужно зафиксировать пользователя для демо:

```powershell
$env:CHAINLIT_DEFAULT_USER_ID="1"
chainlit run app.py --host 0.0.0.0 --port 8001
```

## Команды в чате

- `/user 1` - выбрать backend user ID.
- `/email demo@example.com` - найти backend user ID по email из Tilda Members.
- `/recommend` - получить персональные рекомендации.
- `/recommend легкий ужин` - рекомендации с учетом запроса.
- `/history` - последние поисковые запросы.
- Любой другой текст - семантический поиск блюд.

## Встраивание в Tilda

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
