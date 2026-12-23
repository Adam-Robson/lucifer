'''End-to-end checks against the sample output in cookbook.'''

import unittest

from logging_cli import Logger
from logging_cli.constants import COMMANDS
from tests.support import run_cli
from tests.support import run_cli_expecting_usage_error


class CommandTests(unittest.TestCase):
    def test_every_command_is_a_logger_method(self) -> None:
        # The CLI looks methods up by name, so a typo would only show at run
        # time without this check.
        for name, _, _ in COMMANDS:
            with self.subTest(name=name):
                self.assertTrue(callable(getattr(Logger, name, None)))

    def test_start(self) -> None:
        self.assertEqual(
            run_cli(['start', 'foo']),
            'INFO start Started the \'foo\' service.\n',
        )

    def test_stop(self) -> None:
        self.assertEqual(
            run_cli(['stop', 'foo', 'bar']),
            'INFO stop Stopped the \'foo\' and \'bar\' services.\n',
        )

    def test_restart(self) -> None:
        self.assertEqual(
            run_cli(['restart', 'foo', 'bar', 'baz']),
            'INFO restart Restarted the '
            '\'foo\', \'bar\' and \'baz\' services.\n',
        )


class LogLevelTests(unittest.TestCase):
    def test_debug_adds_detail(self) -> None:
        self.assertEqual(
            run_cli(['--log-level', 'DEBUG', 'stop', 'foo', 'bar']),
            'DEBUG stop About to stop \'foo\' and \'bar\'\n'
            'INFO stop Stopped the \'foo\' and \'bar\' services.\n',
        )

    def test_warning_silences_commands(self) -> None:
        for argv in (['start', 'foo'], ['restart', 'foo', 'bar']):
            with self.subTest(argv=argv):
                self.assertEqual(run_cli(['--log-level', 'WARNING', *argv]), '')


class UsageErrorTests(unittest.TestCase):
    def test_bad_input_exits_with_code_2(self) -> None:
        cases: tuple[list[str], ...] = (
            [],
            ['--log-level', 'LOUD', 'start', 'foo'],
            ['launch', 'foo'],
            ['start'],
            ['start', 'foo', 'bar'],
            ['stop'],
        )
        for argv in cases:
            with self.subTest(argv=argv):
                self.assertEqual(run_cli_expecting_usage_error(argv), 2)
