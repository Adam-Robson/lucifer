'''Build the model for a single environment-variable read.'''

import ast

from configleaf.models.dynamic_read import DynamicRead
from configleaf.models.variable_read import VariableRead
from configleaf.services.literal import literal


def build_read(
    line: int, key: ast.expr, fallback: bool
) -> VariableRead | DynamicRead:
    '''Build a read model, choosing the type by whether the name is literal.

    Args:
        line: The 1-based line number of the read.
        key: The expression that gives the variable name.
        fallback: Whether the read supplies a default value.

    Returns:
        A VariableRead for a string literal name, else a DynamicRead.
    '''
    name = literal(key)
    if name is None:
        return DynamicRead(line, ast.unparse(key), fallback)
    return VariableRead(line, name, fallback)
