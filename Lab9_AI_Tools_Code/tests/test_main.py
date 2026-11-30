import pytest

from main import DocumentRegistry


def test_register_document_assigns_id_and_status():
    reg = DocumentRegistry()
    doc = reg.register("Служебная записка", "Иванов И.И.")
    assert doc.doc_id == 1
    assert doc.status == "registered"
    assert doc.history == ["registered"]


def test_register_rejects_empty_fields():
    reg = DocumentRegistry()
    with pytest.raises(ValueError):
        reg.register("  ", "Иванов")
    with pytest.raises(ValueError):
        reg.register("Тема", " ")


def test_change_status_valid_transition():
    reg = DocumentRegistry()
    doc = reg.register("Документ", "Автор")
    reg.change_status(doc.doc_id, "in_review")
    reg.change_status(doc.doc_id, "approved")
    assert reg.get(doc.doc_id).status == "approved"
    assert reg.get(doc.doc_id).history == ["registered", "in_review", "approved"]


def test_change_status_invalid_transition():
    reg = DocumentRegistry()
    doc = reg.register("Документ", "Автор")
    with pytest.raises(ValueError, match="not allowed"):
        reg.change_status(doc.doc_id, "approved")


def test_change_status_unknown_document():
    reg = DocumentRegistry()
    with pytest.raises(KeyError):
        reg.change_status(999, "in_review")


def test_find_by_title_case_insensitive():
    reg = DocumentRegistry()
    reg.register("Служебная записка", "A")
    reg.register("Протокол заседания", "B")
    found = reg.find_by_title("служебная")
    assert len(found) == 1
    assert found[0].title == "Служебная записка"


def test_list_by_status_and_validation():
    reg = DocumentRegistry()
    d1 = reg.register("A", "Author")
    reg.register("B", "Author")
    reg.change_status(d1.doc_id, "in_review")
    assert [d.doc_id for d in reg.list_by_status("in_review")] == [1]
    with pytest.raises(ValueError):
        reg.list_by_status("unknown")
