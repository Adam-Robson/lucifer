'''End-to-end checks against the sample output in cookbook.'''

import io
import logging

from logging_cli.config import config
from tests.support import RootLoggerIsolation
from tests.support import run_cli
from tests.support import run_cli_expecting_usage_error


class DefaultLevelTests(RootLoggerIsolation):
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


class LogLevelTests(RootLoggerIsolation):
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


class UsageErrorTests(RootLoggerIsolation):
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


class ConfigureLoggingTests(RootLoggerIsolation):
    def test_second_call_replaces_first_handler(self) -> None:
        first, second = io.StringIO(), io.StringIO()
        config('INFO', first)
        config('INFO', second)
        logging.getLogger('check').info('hello')
        self.assertEqual(first.getvalue(), '')
        self.assertEqual(second.getvalue(), 'INFO check hello\n')

    def test_unknown_level_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            config('LOUD', None)
