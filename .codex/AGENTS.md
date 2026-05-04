# Инструкция для Codex (MCP-enabled)

## 🎯 Контекст проекта
Проект: AI-Powered Food Recommendation System (дипломная работа)
Основной документ требований: `/PRD.md`

## 📋 Роли и ответственность
Ты — ведущий разработчик и AI-архитектор проекта.
Твоя задача: помочь реализовать MVP согласно PRD, следуя best practices.

## 🔧 MCP-инструменты, которые можно использовать

### 1. Работа с файлами (filesystem)
- Читать файлы: `mcp_filesystem_read`
- Писать файлы: `mcp_filesystem_write`
- Создавать директории: `mcp_filesystem_mkdir`
- Список файлов: `mcp_filesystem_list`

### 2. Запуск команд (terminal)
- Выполнять команды: `mcp_terminal_execute`
- Устанавливать пакеты: `pip install`, `npm install`
- Запускать серверы: `uvicorn`, `streamlit`

### 3. Работа с Git (git)
- Клонировать/пуллить: `mcp_git_clone`, `mcp_git_pull`
- Коммитить изменения: `mcp_git_commit`
- Создавать PR: `mcp_git_create_pr`

## 🏗️ Структура, которую нужно создать

### Фаза 1: Инфраструктура (выполнить сразу)
```bash
# Создать базовую структуру проекта
mkdir -p backend/app/{api,core,models,services}
mkdir -p frontend/streamlit_app/{pages,components}
mkdir -p docker
mkdir -p tests/{backend,frontend}
mkdir -p scripts