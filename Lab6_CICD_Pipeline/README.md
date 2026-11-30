# Задача 17: Калькулятор дедлайнов сдачи работ

**Студент:** [Фамилия И.О.]

## Постановка задачи

По дате выдачи и числу дней — дата дедлайна; флаг «просрочено». Тесты с фиксированными датами. CI + Pages/artifact с примерами.

## Структура проекта

- `main.py` — функции расчёта дедлайна и проверки просрочки.
- `tests/test_main.py` — автоматические тесты `pytest`.
- `scripts/build_pages.py` — генерация статической страницы `public/index.html` для деплоя.
- `.github/workflows/ci-cd.yml` — пайплайн GitHub Actions (CI + CD).
- `requirements.txt` — зависимости.

## Как запустить тесты локально

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v
```

## Как устроен CI/CD

### CI
- Триггеры: `push` в `main/master` и `pull_request`.
- Job `test`: checkout, установка Python 3.12, установка зависимостей, запуск `pytest`.
- При падении тестов пайплайн завершается с ошибкой.

### CD
- Job `deploy` запускается только после успешного `test` и только для `push` в `main/master`.
- Генерируется статическая страница с примерами через `scripts/build_pages.py`.
- Артефакт `public/` публикуется в GitHub Pages через `upload-pages-artifact` и `deploy-pages`.

## Проверка статуса CI

1. Откройте вкладку **Actions** в GitHub-репозитории.
2. Выберите workflow **CI-CD**.
3. Убедитесь, что job `test` зелёный, а для push в main выполнен `deploy`.

При желании можно добавить badge:

```markdown
![CI-CD](https://github.com/<owner>/<repo>/actions/workflows/ci-cd.yml/badge.svg)
```