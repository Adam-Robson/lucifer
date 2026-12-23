'''Check whether an expression refers to os.environ.'''

import ast


def is_environ(node: ast.expr) -> bool:
    '''Return whether an expression refers to os.environ.'''
    return (
        isinstance(node, ast.Attribute)
        and node.attr == 'environ'
        and isinstance(node.value, ast.Name)
        and node.value.id == 'os'
    )
