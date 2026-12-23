from pathlib import Path

from configleaf.models.variable_read import VariableRead
from configleaf.services.scan import scan


def test_reads_file_and_finds_reads(tmp_path: Path) -> None:
    path = tmp_path / 'sample.py'
    path.write_text("import os\nos.getenv('HOME')\n", encoding='utf-8')
    assert scan(path).reads == [VariableRead(2, 'HOME', False)]
