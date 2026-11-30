import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from main import add_tag, common_tags, normalize_tag

scenarios("../tags.feature")


@pytest.fixture
def context():
    return {"tags": set(), "a": set(), "b": set(), "value": None, "error": None}


@given(parsers.parse('тег "{tag}"'), target_fixture="context")
def given_tag(tag):
    return {"tags": set(), "a": set(), "b": set(), "value": tag, "error": None}


@given("пустое множество тегов", target_fixture="context")
def empty_tags():
    return {"tags": set(), "a": set(), "b": set(), "value": None, "error": None}


@given(parsers.parse('множество A содержит "{items}"'), target_fixture="context")
def given_a(items, context):
    context["a"] = {i.strip() for i in items.split(",") if i.strip()}
    return context


@given(parsers.parse('множество B содержит "{items}"'))
def given_b(items, context):
    context["b"] = {i.strip() for i in items.split(",") if i.strip()}


@when("я нормализую тег")
def normalize_step(context):
    context["value"] = normalize_tag(context["value"])


@when(parsers.parse('я добавляю тег "{tag}"'))
def add_step(context, tag):
    add_tag(context["tags"], tag)


@when("я вычисляю пересечение тегов")
def common_step(context):
    context["value"] = common_tags(context["a"], context["b"])


@when(parsers.parse('я пытаюсь добавить тег "{tag}"'))
def add_invalid_step(context, tag):
    try:
        add_tag(context["tags"], tag)
    except Exception as exc:  # noqa: BLE001
        context["error"] = exc


@then(parsers.parse('нормализованный тег равен "{expected}"'))
def check_normalized(context, expected):
    assert context["value"] == expected


@then(parsers.parse('множество тегов содержит только "{expected}"'))
def check_only(context, expected):
    assert context["tags"] == {expected}


@then(parsers.parse('результат пересечения равен "{items}"'))
def check_common(context, items):
    expected = {i.strip() for i in items.split(",") if i.strip()}
    assert context["value"] == expected


@then(parsers.parse('возникает ошибка "{message}"'))
def check_error(context, message):
    assert context["error"] is not None
    assert str(context["error"]) == message
