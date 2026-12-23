'''Shared test infrastructure.'''

import tempfile
import unittest
from pathlib import Path


class TempConfigTestCase(unittest.TestCase):
    '''Give each test its own config path, with no file there yet.'''

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / 'config.json'
