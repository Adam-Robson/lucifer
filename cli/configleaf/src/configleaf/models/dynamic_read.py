'''Model for an environment-variable read with a computed name.'''

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, order=True)
class DynamicRead:
    '''An environment-variable read whose name is not a string literal.

    Attributes:
        line: The 1-based line number of the read.
        expression: The source of the name expression, unparsed.
        has_fallback: Whether the read supplies a default value.
    '''

    line: int
    expression: str
    has_fallback: bool
