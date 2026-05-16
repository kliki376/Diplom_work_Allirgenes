# Базы данных и SQL

В этой папке лежат файлы, которые удобно смотреть отдельно от кода приложения.

## Файлы

- `frontend_demo.db` - локальная SQLite-база для демонстрационного фронтенда и быстрого запуска без Docker.
- `init.sql` - стартовый SQL для инфраструктуры PostgreSQL/pgvector.
- `schema.sql` - SQL-схема проекта.

## Как открыть `frontend_demo.db`

Можно открыть любым SQLite-клиентом, например DB Browser for SQLite.

Через Python из корня проекта:

```powershell
.\.venv\Scripts\python.exe -c "import sqlite3; db=sqlite3.connect('database/frontend_demo.db'); print(db.execute('select name from sqlite_master where type=''table''').fetchall())"
```

Текущий локальный backend для демо должен запускаться с:

```text
DATABASE_URL=sqlite:///D:/Diplom_work/database/frontend_demo.db
```
