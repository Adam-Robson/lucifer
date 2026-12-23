import ast

from configleaf.services.is_environ import is_environ

ENV_FUNCS = {'getenv', 'get'}
def is_env_call(func: ast.expr) -> bool:
    '''Return whether a call reads an environment variable.'''
    if isinstance(func, ast.Attribute) and func.attr in ENV_FUNCS:
        return func.attr == 'getenv' or is_environ(func.value)
    return isinstance(func, ast.Name) and func.id == 'getenv'
