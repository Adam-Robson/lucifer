'''Find environment-variable reads in Python source text.'''

import ast

from configleaf.models.dynamic_read import DynamicRead
from configleaf.models.scan_result import ScanResult
from configleaf.models.variable_read import VariableRead
from configleaf.services.build_read import build_read
from configleaf.services.has_fallback import has_fallback
from configleaf.services.is_env_call import is_env_call
from configleaf.services.is_environ import is_environ


def find_reads(source: str) -> ScanResult:
    '''Find every environment-variable read in Python source.

    Args:
        source: The Python source text to analyse.

    Returns:
        The literal and dynamic reads found, each sorted by line.
    '''
    found: list[VariableRead | DynamicRead] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Subscript) and is_environ(node.value):
            if isinstance(node.ctx, ast.Load):
                found.append(build_read(node.lineno, node.slice, False))
        elif isinstance(node, ast.Call) and node.args:
            if is_env_call(node.func):
                fallback = has_fallback(node)
                found.append(build_read(node.lineno, node.args[0], fallback))
        elif isinstance(node, ast.Compare) and any(
            is_environ(c) for c in node.comparators
        ):
            found.append(build_read(node.lineno, node.left, False))
    return ScanResult(
        reads=sorted(r for r in found if isinstance(r, VariableRead)),
        dynamic=sorted(r for r in found if isinstance(r, DynamicRead)),
    )
