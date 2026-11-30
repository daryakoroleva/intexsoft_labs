from pathlib import Path

from main import calculate_deadline, days_until_deadline, is_overdue


def main() -> None:
    public = Path("public")
    public.mkdir(exist_ok=True)

    examples = [
        ("2026-05-01", 7, "2026-05-08"),
        ("2026-05-01", 0, "2026-05-01"),
        ("2026-04-20", 14, "2026-05-04"),
    ]

    rows = []
    for issue, days, current in examples:
        deadline = calculate_deadline(issue, days)
        overdue = is_overdue(deadline, current)
        left = days_until_deadline(deadline, current)
        rows.append(
            f"<tr><td>{issue}</td><td>{days}</td><td>{deadline}</td><td>{current}</td><td>{'Да' if overdue else 'Нет'}</td><td>{left}</td></tr>"
        )

    html = f"""<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Калькулятор дедлайнов</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 2rem; line-height: 1.5; }}
    table {{ border-collapse: collapse; width: 100%; max-width: 900px; }}
    th, td {{ border: 1px solid #ccc; padding: 0.5rem; text-align: left; }}
    th {{ background: #f3f3f3; }}
    code {{ background: #f6f8fa; padding: 0.1rem 0.3rem; }}
  </style>
</head>
<body>
  <h1>Задача 17: Калькулятор дедлайнов сдачи работ</h1>
  <p>Учебный мини-проект: расчёт дедлайна по дате выдачи и числу дней, проверка просрочки.</p>
  <h2>Примеры расчёта</h2>
  <table>
    <thead>
      <tr><th>Дата выдачи</th><th>Дней</th><th>Дедлайн</th><th>Текущая дата</th><th>Просрочено</th><th>Дней до дедлайна</th></tr>
    </thead>
    <tbody>
      {''.join(rows)}
    </tbody>
  </table>
  <h2>Локальный запуск</h2>
  <pre><code>pip install -r requirements.txt
python -m pytest -v</code></pre>
</body>
</html>
"""
    (public / "index.html").write_text(html, encoding="utf-8")
    print("Built public/index.html")


if __name__ == "__main__":
    main()
