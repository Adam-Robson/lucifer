'''Model for the result of scanning a file.'''

from dataclasses import dataclass

from configleaf.models.dynamic_read import DynamicRead
from configleaf.models.variable_read import VariableRead


@dataclass(frozen=True, slots=True)
class ScanResult:
    '''The environment-variable reads found in one file.

    Attributes:
        reads: Reads with a literal name, sorted by line.
        dynamic: Reads with a computed name, sorted by line.
    '''

    reads: list[VariableRead]
    dynamic: list[DynamicRead]
