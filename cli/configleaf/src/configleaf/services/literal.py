'''Extract literal values from AST nodes.'''

import ast


def literal(node: ast.expr) -> str | None:
    '''Return a string literal value, or None if the node is not a string.'''
    try:
        value = ast.literal_eval(node)
    except (ValueError, TypeError, SyntaxError):
        return None
    return value if isinstance(value, str) else None
