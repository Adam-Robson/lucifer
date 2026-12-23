'''Scan a Python file for environment-variable reads.'''

from pathlib import Path

from configleaf.models.scan_result import ScanResult
from configleaf.services.find_reads import find_reads


def scan(path: Path) -> ScanResult:
    '''Read a Python file and find its environment-variable reads.

    Args:
        path: The Python source file to scan.

    Returns:
        The literal and dynamic reads found, each sorted by line.
    '''
    return find_reads(path.read_text(encoding='utf-8'))
