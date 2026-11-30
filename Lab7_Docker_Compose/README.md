# Задача 17: Электронный документооборот кафедры (реестр)

**Студент:** [Фамилия И.О.]

## Постановка задачи

API документов + PostgreSQL. Compose: `api` и `db`. Зарегистрировать документ, сменить статус согласования, поиск по названию. Переменные окружения для БД.

## Структура

- `app/app.py` — Flask API.
- `app/requirements.txt` — зависимости Python.
- `Dockerfile` — сборка образа API.
- `docker-compose.yml` — сервисы `api` и `db`, том, сеть по умолчанию Compose, healthcheck.
- `.env.example` — пример переменных окружения.

## Запуск

```bash
cp .env.example .env   # при необходимости
docker compose up --build
```

После запуска API доступен на `http://localhost:5000` (или порт из `APP_PORT`).

## Проверка работоспособности

Проверка health:

```bash
curl http://localhost:5000/health
```

Создание документа:

```bash
curl -X POST http://localhost:5000/documents \
  -H "Content-Type: application/json" \
  -d '{"title":"Служебная записка о командировке","author":"Иванов И.И."}'
```

Смена статуса согласования:

```bash
curl -X PATCH http://localhost:5000/documents/1/status \
  -H "Content-Type: application/json" \
  -d '{"status":"in_review"}'
```

Поиск по названию:

```bash
curl "http://localhost:5000/documents?q=служебная"
```

Список документов:

```bash
curl http://localhost:5000/documents
```

## Остановка

```bash
docker compose down
# с удалением тома БД:
docker compose down -v
```