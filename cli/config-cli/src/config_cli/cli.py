'''The command line for `Config`.'''

import argparse
import json
import sys
from collections.abc import Sequence
from typing import Any
from typing import TextIO

from config_cli.config import Config
from config_cli.constants import DEFAULT_PATH
from config_cli.constants import PROG
from config_cli.errors import ConfigError


class Cli:
    '''Parse arguments, call `Config` and print the result.'''

    def __init__(self, stream: TextIO | None = None) -> None:
        self._stream = stream
        self._parser = self._build_parser()

    def run(self, argv: Sequence[str] | None = None) -> int:
        '''Run one command and return the process exit code.'''
        options = self._parser.parse_args(argv)
        try:
            self._dispatch(Config(options.file), options)
        except (ConfigError, OSError) as exc:
            print(f'{PROG}: {exc}', file=sys.stderr)
            return 1
        return 0

    def _dispatch(self, config: Config, options: argparse.Namespace) -> None:
        '''Call the `Config` method for the chosen command.'''
        match options.cmd:
            case 'init':
                config.init()
            case 'show':
                self._print(config.show())
            case 'get':
                self._print(config.get(options.key))
            case 'set':
                config.set(options.key, self._parse(options.value))

    def _print(self, value: Any) -> None:
        '''Print text as it is, and anything else as JSON.'''
        if not isinstance(value, str):
            value = json.dumps(value, indent=2, ensure_ascii=False)
        print(value, file=self._stream)

    @staticmethod
    def _parse(text: str) -> Any:
        '''Read `text` as JSON, such as `true` or `8080`, or else as text.'''
        try:
            return json.loads(text)
        except ValueError:
            return text

    @staticmethod
    def _build_parser() -> argparse.ArgumentParser:
        '''Create the argument parser with a subparser per command.'''
        parser = argparse.ArgumentParser(prog=PROG)
        parser.add_argument(
            '--file', default=DEFAULT_PATH, help='Config file to use'
        )
        commands = parser.add_subparsers(
            dest='cmd', required=True, help='Available commands:'
        )
        commands.add_parser('init', help='Create a file from the template')
        commands.add_parser('show', help='Print every setting')
        get = commands.add_parser('get', help='Print one setting')
        get.add_argument('key', metavar='KEY', help='Such as app.name')
        set_ = commands.add_parser('set', help='Save one setting')
        set_.add_argument('key', metavar='KEY', help='Such as app.name')
        set_.add_argument('value', metavar='VALUE', help='JSON or plain text')
        return parser
