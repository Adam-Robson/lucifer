'''Model for an environment-variable read with a literal name.'''

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, order=True)
class VariableRead:
    '''An environment-variable read whose name is a string literal.

    Attributes:
        line: The 1-based line number of the read.
        name: The variable name.
        has_fallback: Whether the read supplies a default value.
    '''

    line: int
    name: str
    has_fallback: bool
