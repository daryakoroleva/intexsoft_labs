from __future__ import annotations

from dataclasses import dataclass, field


VALID_STATUSES = ["registered", "in_review", "approved", "rejected"]
ALLOWED_TRANSITIONS = {
    "registered": {"in_review"},
    "in_review": {"approved", "rejected"},
    "approved": set(),
    "rejected": {"in_review"},
}


@dataclass
class Document:
    doc_id: int
    title: str
    author: str
    status: str = "registered"
    history: list[str] = field(default_factory=lambda: ["registered"])


class DocumentRegistry:
    def __init__(self) -> None:
        self._docs: dict[int, Document] = {}
        self._next_id = 1

    def register(self, title: str, author: str) -> Document:
        title = title.strip()
        author = author.strip()
        if not title:
            raise ValueError("title must not be empty")
        if not author:
            raise ValueError("author must not be empty")
        doc = Document(doc_id=self._next_id, title=title, author=author)
        self._docs[self._next_id] = doc
        self._next_id += 1
        return doc

    def get(self, doc_id: int) -> Document:
        if doc_id not in self._docs:
            raise KeyError("document not found")
        return self._docs[doc_id]

    def change_status(self, doc_id: int, new_status: str) -> Document:
        doc = self.get(doc_id)
        if new_status not in VALID_STATUSES:
            raise ValueError("invalid status")
        if new_status == doc.status:
            return doc
        if new_status not in ALLOWED_TRANSITIONS[doc.status]:
            raise ValueError(f"transition {doc.status}->{new_status} is not allowed")
        doc.status = new_status
        doc.history.append(new_status)
        return doc

    def find_by_title(self, query: str) -> list[Document]:
        q = query.strip().lower()
        if not q:
            return []
        return [d for d in self._docs.values() if q in d.title.lower()]

    def list_by_status(self, status: str) -> list[Document]:
        if status not in VALID_STATUSES:
            raise ValueError("invalid status")
        return [d for d in self._docs.values() if d.status == status]
