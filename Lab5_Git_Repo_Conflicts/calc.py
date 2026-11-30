import csv
import sys
from pathlib import Path


def load_rules(path: str = "scholarship.csv"):
    rules = []
    with Path(path).open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rules.append(
                {
                    "level": row["level"],
                    "min_avg": float(row["min_avg"]),
                    "max_avg": float(row["max_avg"]),
                    "amount_rub": int(row["amount_rub"]),
                    "coefficient": float(row["coefficient"]),
                }
            )
    return rules


def find_scholarship(avg_score: float, rules):
    for rule in rules:
        if rule["min_avg"] <= avg_score <= rule["max_avg"]:
            return rule
    return None


def main():
    if len(sys.argv) != 2:
        print("Usage: python calc.py <avg_score>")
        raise SystemExit(1)
    avg = float(sys.argv[1])
    rule = find_scholarship(avg, load_rules())
    if not rule:
        print("No matching rule")
        raise SystemExit(2)
    print(f"{rule['level']}: {rule['amount_rub']} RUB (coeff {rule['coefficient']:.2f})")


if __name__ == "__main__":
    main()
