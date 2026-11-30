# Задача 17: Система тегов

**Студент:** [Фамилия И.О.]

## Постановка задачи

Реализуйте и протестируйте:

```python
# main.py
def normalize_tag(tag: str) -> str:
    """trim + lower; пустой после trim — ValueError."""
    ...

def add_tag(tags: set[str], tag: str) -> None:
    ...

def has_tag(tags: set[str], tag: str) -> bool:
    ...

def common_tags(a: set[str], b: set[str]) -> set[str]:
    ...
```

BDD: добавление дубликата (множество), пересечение тегов.

## Структура репозитория

- `main.py` — реализация функций системы тегов.
- `test_main.py` — юнит-тесты (pytest).
- `features/tags.feature` — BDD-сценарии Gherkin.
- `features/steps/test_tag_steps.py` — step definitions для `pytest-bdd`.
- `requirements.txt` — зависимости.

## Запуск юнит-тестов

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest test_main.py -v
```

## Запуск BDD

```bash
python -m pytest features -v
```

Запуск всех тестов:

```bash
python -m pytest -v
```

## Red–Green–Refactor (кратко)

### Пример 1: `normalize_tag`

1. **Red:** написан юнит-тест `test_normalize_tag_empty_raises` и BDD-сценарий «Пустой тег вызывает ошибку». Без валидации пустая строка принималась бы как тег.
2. **Green:** добавлены `strip().lower()` и проверка на пустое значение с `ValueError("tag must not be empty")`. Тесты прошли.
3. **Refactor:** нормализация вынесена в одну функцию, которую переиспользуют `add_tag` и `has_tag`, чтобы правило очистки было единым.

### Пример 2: `add_tag`

1. **Red:** BDD-сценарий «Добавление дубликата не создаёт второй элемент» ожидал, что после `BDD` и `" bdd "` множество содержит только `bdd`. При наивной реализации без нормализации появлялись дубликаты по смыслу.
2. **Green:** `add_tag` вызывает `normalize_tag` и добавляет результат в `set`, что естественно устраняет дубликаты.
3. **Refactor:** тесты дополнены проверкой `has_tag` с нормализацией, чтобы поведение поиска и добавления было согласованным.