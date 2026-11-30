# Задача 17: Таблица коэффициентов стипендии

**Студент:** [Фамилия И.О.]

## Постановка задачи

Таблица правил начислений. Ветка `update-thresholds` меняет пороги баллов; ветка `update-amounts` меняет суммы в тех же строках. Слейте, согласуйте таблицу, опубликуйте репозиторий.

## Структура репозитория

- `scholarship.csv` — таблица коэффициентов и сумм стипендии.
- `calc.py` — небольшой учебный скрипт для чтения таблицы и определения стипендии по среднему баллу.
- `README.md` — отчёт о ходе работы, конфликте и командах Git.

## Ход работы

### 1. Инициализация локального репозитория

```bash
mkdir Lab5_Git_Repo_Conflicts
cd Lab5_Git_Repo_Conflicts
git init -b main
git config user.name "Student"
git config user.email "student@example.com"
```

Созданы файлы `scholarship.csv`, `calc.py`, `README.md`, выполнен начальный коммит:

```bash
git add .
git commit -m "Initial commit: scholarship table and calculator"
```

### 2. Создание веток и противоречивые изменения

Создана ветка `update-thresholds`, в которой изменены пороги баллов (`min_avg`, `max_avg`) в тех же строках таблицы:

```bash
git checkout -b update-thresholds
# редактирование scholarship.csv
git add scholarship.csv
git commit -m "Update scholarship thresholds"
```

Возврат на `main` и создание ветки `update-amounts`, где в тех же строках изменены суммы и коэффициенты:

```bash
git checkout main
git checkout -b update-amounts
# редактирование scholarship.csv
git add scholarship.csv
git commit -m "Update scholarship amounts and coefficients"
```

### 3. Моделирование merge-конфликта

Слияние ветки `update-thresholds` в `main` прошло без конфликта:

```bash
git checkout main
git merge update-thresholds
```

При слиянии `update-amounts` возник конфликт в `scholarship.csv`, так как обе ветки изменили одни и те же строки:

```bash
git merge update-amounts
# CONFLICT (content): Merge conflict in scholarship.csv
```

### 4. Фрагмент конфликтных маркеров

Пример конфликта (фрагмент):

```text
<<<<<<< HEAD
basic,70,79,1500,1.00,Базовая академическая стипендия
increased,80,89,2200,1.35,Повышенная стипендия за хорошую успеваемость
high,90,100,3000,1.80,Высокая стипендия за отличную успеваемость
=======
basic,75,84,1800,1.10,Базовая академическая стипендия
increased,85,92,2500,1.50,Повышенная стипендия за хорошую успеваемость
high,93,100,3500,2.00,Высокая стипендия за отличную успеваемость
>>>>>>> update-amounts
```

### 5. Разрешение конфликта

Конфликт разрешён осознанно: сохранены обновлённые пороги из `update-thresholds` и одновременно учтены актуализированные суммы/коэффициенты из `update-amounts`. Итоговая согласованная таблица:

```csv
level,min_avg,max_avg,amount_rub,coefficient,note
none,0,74,0,0.00,Стипендия не назначается
basic,70,79,1800,1.10,Базовая академическая стипендия
increased,80,89,2500,1.50,Повышенная стипендия за хорошую успеваемость
high,90,100,3500,2.00,Высокая стипендия за отличную успеваемость
```

Также скорректирована строка `none`, чтобы диапазоны не пересекались (`0-69`). После ручного редактирования:

```bash
git add scholarship.csv
git commit -m "Merge branch 'update-amounts' and resolve scholarship table conflict"
```

### 6. Работа с удалённым репозиторием

После создания пустого публичного репозитория на GitHub/GitLab:

```bash
git remote add origin <URL_ВАШЕГО_РЕПОЗИТОРИЯ>
git push -u origin main
git push -u origin update-thresholds
git push -u origin update-amounts
```

Проверка синхронизации:

```bash
git remote -v
git pull origin main
git log --oneline --graph --decorate --all
```

При необходимости можно создать Pull/Merge Request из ветки в `main`, но в данном сценарии конфликт уже смоделирован и разрешён локально через merge.

### 7. Проверка итогового состояния

```bash
python calc.py 82
# Ожидаемый вывод: increased: 2500 RUB (coeff 1.50)
```

## Список веток

- `main` — основная ветка с итоговой согласованной таблицей.
- `update-thresholds` — изменение порогов баллов.
- `update-amounts` — изменение сумм и коэффициентов.

## Примечание

В этом учебном окружении создан локальный Git-репозиторий и смоделирован конфликт. Для полной сдачи необходимо опубликовать его в публичный GitHub/GitLab и заменить `<URL_ВАШЕГО_РЕПОЗИТОРИЯ>` на реальную ссылку.