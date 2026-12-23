from configleaf.models.dynamic_read import DynamicRead
from configleaf.models.scan_result import ScanResult
from configleaf.models.variable_read import VariableRead
from configleaf.services.find_reads import find_reads

SOURCE = '''import os
a = os.environ['HOME']
b = os.environ.get('USER', 'nobody')
c = os.getenv(prefix + '_KEY')
d = 'PATH' in os.environ
e = os.environ[name]
f = os.getenv('SHELL', default='sh')
os.environ['SET_ONLY'] = '1'
'''


def test_splits_literal_and_dynamic_reads() -> None:
    result = find_reads(SOURCE)
    assert result.reads == [
        VariableRead(2, 'HOME', False),
        VariableRead(3, 'USER', True),
        VariableRead(5, 'PATH', False),
        VariableRead(7, 'SHELL', True),
    ]
    assert result.dynamic == [
        DynamicRead(4, "prefix + '_KEY'", False),
        DynamicRead(6, 'name', False),
    ]


def test_source_without_reads_is_empty() -> None:
    assert find_reads('x = 1\n') == ScanResult(reads=[], dynamic=[])


def test_empty_source_is_empty() -> None:
    assert find_reads('') == ScanResult(reads=[], dynamic=[])


def test_dynamic_reads_are_sorted_by_line() -> None:
    result = find_reads('import os\nos.getenv(b)\nos.getenv(a)\n')
    assert [r.line for r in result.dynamic] == [2, 3]


def test_bare_getenv_and_dynamic_fallback() -> None:
    result = find_reads('getenv(key, default=1)\n')
    assert result.dynamic == [DynamicRead(1, 'key', True)]


def test_unrelated_get_is_ignored() -> None:
    assert find_reads("config.get('HOME')\n").reads == []
