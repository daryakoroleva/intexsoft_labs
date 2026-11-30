from datetime import date, datetime, timedelta


def parse_iso_date(value: str) -> date:
    """Parse YYYY-MM-DD string into date."""
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError("date must be in YYYY-MM-DD format") from exc


def calculate_deadline(issue_date: str, days: int) -> str:
    """Return deadline date as YYYY-MM-DD. days must be >= 0."""
    if days < 0:
        raise ValueError("days must be >= 0")
    start = parse_iso_date(issue_date)
    deadline = start + timedelta(days=days)
    return deadline.isoformat()


def is_overdue(deadline_date: str, current_date: str) -> bool:
    """Return True if current_date is after deadline_date."""
    deadline = parse_iso_date(deadline_date)
    current = parse_iso_date(current_date)
    return current > deadline


def days_until_deadline(deadline_date: str, current_date: str) -> int:
    """Positive - days left, 0 - today, negative - overdue days."""
    deadline = parse_iso_date(deadline_date)
    current = parse_iso_date(current_date)
    return (deadline - current).days
