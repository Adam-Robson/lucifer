import ast

from configleaf.models.dynamic_read import DynamicRead
from configleaf.models.variable_read import VariableRead
from configleaf.services.build_read import build_read


def expr(source: str) -> ast.expr:
    return ast.parse(source, mode='eval').body


def test_literal_name_builds_variable_read() -> None:
    assert build_read(3, expr("'HOME'"), True) == VariableRead(3, 'HOME', True)


def test_computed_name_builds_dynamic_read() -> None:
    result = build_read(7, expr("prefix + '_KEY'"), False)
    assert result == DynamicRead(7, "prefix + '_KEY'", False)


def test_non_string_constant_builds_dynamic_read() -> None:
    assert build_read(1, expr('42'), False) == DynamicRead(1, '42', False)


def test_empty_string_is_still_literal() -> None:
    assert build_read(1, expr("''"), False) == VariableRead(1, '', False)
