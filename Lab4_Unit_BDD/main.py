# main.py


def normalize_tag(tag: str) -> str:
    """trim + lower; пустой после trim — ValueError."""
    normalized = tag.strip().lower()
    if not normalized:
        raise ValueError("tag must not be empty")
    return normalized


def add_tag(tags: set[str], tag: str) -> None:
    tags.add(normalize_tag(tag))


def has_tag(tags: set[str], tag: str) -> bool:
    return normalize_tag(tag) in tags


def common_tags(a: set[str], b: set[str]) -> set[str]:
    return a & b
