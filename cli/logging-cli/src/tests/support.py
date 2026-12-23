'''Shared test infrastructure.'''

import contextlib
import io
from collections.abc import Sequence

from logging_cli.cli import Cli


def run_cli(argv: Sequence[str]) -> str:
    '''Run the CLI in-process and return everything it logged.'''
    stream = io.StringIO()
    Cli(stream).run(argv)
    return stream.getvalue()


def run_cli_expecting_usage_error(argv: Sequence[str]) -> int:
    '''Run the CLI on bad input; return argparse's exit code.'''
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            Cli(io.StringIO()).run(argv)
        except SystemExit as exc:
            return int(exc.code or 0)
    raise AssertionError('expected argparse to exit')
