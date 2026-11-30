import pytest

from main import calculate_deadline, days_until_deadline, is_overdue, parse_iso_date


def test_parse_iso_date_valid():
    assert parse_iso_date("2026-05-10").isoformat() == "2026-05-10"


def test_parse_iso_date_invalid_format():
    with pytest.raises(ValueError, match="YYYY-MM-DD"):
        parse_iso_date("10.05.2026")


def test_calculate_deadline_basic():
    assert calculate_deadline("2026-05-01", 7) == "2026-05-08"


def test_calculate_deadline_zero_days():
    assert calculate_deadline("2026-05-01", 0) == "2026-05-01"


def test_calculate_deadline_negative_days():
    with pytest.raises(ValueError, match="days must be >= 0"):
        calculate_deadline("2026-05-01", -1)


def test_is_overdue_true():
    assert is_overdue("2026-05-10", "2026-05-11") is True


def test_is_overdue_false_on_same_day():
    assert is_overdue("2026-05-10", "2026-05-10") is False


def test_days_until_deadline():
    assert days_until_deadline("2026-05-10", "2026-05-07") == 3
    assert days_until_deadline("2026-05-10", "2026-05-10") == 0
    assert days_until_deadline("2026-05-10", "2026-05-12") == -2
