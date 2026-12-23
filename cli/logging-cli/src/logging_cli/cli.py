'''The command line for `Logger`.'''

import argparse
from collections.abc import Sequence
from typing import TextIO

from logging_cli.constants import COMMANDS
from logging_cli.constants import DEFAULT_LEVEL
from logging_cli.constants import LEVELS
from logging_cli.constants import PROG
from logging_cli.logger import Logger


class Cli:
    '''Parse arguments and call the matching `Logger` method.'''

    def __init__(self, stream: TextIO | None = None) -> None:
        self._stream = stream
        self._parser = self._build_parser()

    def run(self, argv: Sequence[str] | None = None) -> int:
        '''Run one command and return the process exit code.'''
        options = self._parser.parse_args(argv)
        logger = Logger(options.log_level, self._stream)
        getattr(logger, options.cmd)(*options.names)
        return 0

    @staticmethod
    def _build_parser() -> argparse.ArgumentParser:
        '''Create the argument parser with a subparser per command.'''
        parser = argparse.ArgumentParser(prog=PROG)
        parser.add_argument(
            '--log-level', default=DEFAULT_LEVEL, choices=LEVELS
        )
        subparsers = parser.add_subparsers(
            dest='cmd', required=True, help='Available commands:'
        )
        for name, help_text, nargs in COMMANDS:
            subparser = subparsers.add_parser(name, help=help_text)
            subparser.add_argument(
                'names',
                metavar='NAME',
                nargs=nargs,
                help=f'Name of service to {name}',
            )
        return parser
