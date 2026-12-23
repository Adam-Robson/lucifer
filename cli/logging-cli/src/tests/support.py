'''Shared test infrastructure.'''

import contextlib
import io
import logging
import unittest
from collections.abc import Sequence

from logging_cli.main import main


class RootLoggerIsolation(unittest.TestCase):
    '''Restore the root logger after each test that configures logging.'''

    def setUp(self) -> None:
        root = logging.getLogger()
        self._saved_handlers = root.handlers[:]
        self._saved_level = root.level

    def tearDown(self) -> None:
        root = logging.getLogger()
        root.handlers[:] = self._saved_handlers
        root.setLevel(self._saved_level)


def run_cli(argv: Sequence[str]) -> str:
    '''Run the CLI in-process and return everything it logged.'''
    stream = io.StringIO()
    main(argv, stream=stream)
    return stream.getvalue()


def run_cli_expecting_usage_error(argv: Sequence[str]) -> int:
    '''Run the CLI on bad input; return argparse's exit code.'''
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            main(argv, stream=io.StringIO())
        except SystemExit as exc:
            return int(exc.code or 0)
    raise AssertionError('expected argparse to exit')
