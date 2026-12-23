'''Build the command line, configure logging, and dispatch cmds.'''

import argparse
import logging
from collections.abc import Mapping
from collections.abc import Sequence
from typing import TextIO

from logging_cli.cmds import Cmd
from logging_cli.cmds import RestartCmd
from logging_cli.cmds import StartCmd
from logging_cli.cmds import StopCmd
from logging_cli.config import DEFAULT_LEVEL
from logging_cli.config import LEVELS
from logging_cli.config import config

PROG = 'logging_cli'


def build_cmds() -> dict[str, Cmd]:
    '''Create every cmd, each with its own named logger.'''
    cmds: tuple[Cmd, ...] = (
        StartCmd(logging.getLogger('start')),
        StopCmd(logging.getLogger('stop')),
        RestartCmd(logging.getLogger('restart')),
    )
    return {c.name: c for c in cmds}


def build_parser(cmds: Mapping[str, Cmd]) -> argparse.ArgumentParser:
    '''Create the argument parser with a subparser per cmd.'''
    parser = argparse.ArgumentParser(prog=PROG)
    parser.add_argument('--log-level', default=DEFAULT_LEVEL, choices=LEVELS)
    subparsers = parser.add_subparsers(
        dest='command', required=True, help='Available commands:'
    )
    for c in cmds.values():
        subparser = subparsers.add_parser(c.name, help=c.help)
        subparser.add_argument(
            'names',
            metavar='NAME',
            nargs=c.nargs,
            help=f'Name of service to {c.name}',
        )
        return parser


def main(
    argv: Sequence[str] | None = None,
    stream: TextIO | None = None,
    cmds: Mapping[str, Cmd] | None = None,
) -> int:
    '''Run the CLI and return the process exit code.'''
    registry = build_cmds() if cmds is None else cmds
    options = build_parser(registry).parse_args(argv)
    config(options.log_level, stream)
    cmd_name: str = options.cmd
    names = options.names
    registry[cmd_name].run(names)
    return 0

