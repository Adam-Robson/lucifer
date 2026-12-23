'''Detect whether an environment read provides a default value.'''

import ast


def has_fallback(call: ast.Call) -> bool:
    '''Return whether a call provides a fallback value.'''
    if len(call.args) > 1:
        return True
    return any(kw.arg == 'default' for kw in call.keywords)
