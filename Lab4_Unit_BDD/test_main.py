import pytest

from main import add_tag, common_tags, has_tag, normalize_tag


def test_normalize_tag_trim_and_lower():
    assert normalize_tag("  Python  ") == "python"


def test_normalize_tag_empty_raises():
    with pytest.raises(ValueError, match="tag must not be empty"):
        normalize_tag("   ")


def test_add_tag_normalizes_and_adds():
    tags: set[str] = set()
    add_tag(tags, "  PyTest ")
    assert tags == {"pytest"}


def test_add_tag_duplicate_does_not_create_second_item():
    tags = {"python"}
    add_tag(tags, "PYTHON")
    add_tag(tags, " python ")
    assert tags == {"python"}


def test_has_tag_uses_normalization():
    tags = {"python", "bdd"}
    assert has_tag(tags, " BDD ") is True
    assert has_tag(tags, "tdd") is False


def test_common_tags_returns_intersection():
    a = {"python", "pytest", "bdd"}
    b = {"bdd", "ci", "python"}
    assert common_tags(a, b) == {"python", "bdd"}


def test_common_tags_empty_intersection():
    assert common_tags({"a"}, {"b"}) == set()
