# Задача 17: Система скидок

**Студент:** *[Укажите ФИО/инициалы студента]*

## Постановка задачи

Напишите тесты и измерьте покрытие для модуля ниже.

```python
# main.py
from typing import List


def add_product(order: List[float], price: float) -> None:
    if price < 0:
        raise ValueError("price must be >= 0")
    order.append(price)


def subtotal(order: List[float]) -> float:
    return sum(order)


def apply_coupon(subtotal_value: float, percent: float) -> float:
    if percent < 0 or percent > 100:
        raise ValueError("percent must be in [0, 100]")
    return subtotal_value * (1 - percent / 100.0)


def apply_threshold_discount(subtotal_value: float, threshold: float, percent: float) -> float:
    if subtotal_value >= threshold:
        return apply_coupon(subtotal_value, percent)
    return subtotal_value


def final_price(order: List[float], coupon_percent: float = 0.0, threshold: float = 100.0, threshold_percent: float = 5.0) -> float:
    base = subtotal(order)
    after_coupon = apply_coupon(base, coupon_percent)
    return apply_threshold_discount(after_coupon, threshold, threshold_percent)
```

## Структура репозитория

- `main.py` — модуль с функциями расчёта скидок (выданный код без изменения поведения).
- `test_main.py` — юнит-тесты на `pytest`.
- `requirements.txt` — зависимости для тестирования.

## Как запустить тесты

1. Установите Python 3.10+.
2. (Рекомендуется) создайте виртуальное окружение:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
```

3. Установите зависимости:

```bash
pip install -r requirements.txt
```

4. Запустите тесты:

```bash
python -m pytest -v
```

## Как получить отчёт о покрытии

Запуск покрытия для `main.py` с отчётом в терминале:

```bash
python -m pytest --cov=main --cov-report=term-missing -v
```

Генерация HTML-отчёта:

```bash
python -m pytest --cov=main --cov-report=html -v
```

После выполнения HTML-отчёт будет создан в каталоге `htmlcov/` (откройте `htmlcov/index.html` в браузере).

## Что проверяют тесты

- `add_product`: добавление валидной цены, нулевая цена, несколько товаров, ошибка при отрицательной цене.
- `subtotal`: пустой заказ, один товар, несколько товаров.
- `apply_coupon`: скидка 0% и 100%, типичная скидка, ошибки при percent вне [0, 100], нулевая сумма.
- `apply_threshold_discount`: ниже/на/выше порога, проброс ошибки некорректного процента.
- `final_price`: значения по умолчанию, применение пороговой скидки, комбинация купона и пороговой скидки, купон опускает сумму ниже порога, пустой заказ, кастомные threshold/percent, ошибки невалидных процентов.
