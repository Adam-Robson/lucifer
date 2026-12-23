'''Checks for `Logger` used directly from Python, without the CLI.'''

import io
import logging
import unittest

from logging_cli import Logger


class LoggerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.stream = io.StringIO()
        self.logger = Logger('DEBUG', self.stream)

    def test_start_logs_debug_then_info(self) -> None:
        self.logger.start('foo')
        self.assertEqual(
            self.stream.getvalue(),
            'DEBUG start About to start foo\n'
            'INFO start Started the \'foo\' service.\n',
        )

    def test_one_service_is_singular(self) -> None:
        self.logger.stop('foo')
        self.assertIn('the \'foo\' service.', self.stream.getvalue())

    def test_name_containing_comma_is_kept_whole(self) -> None:
        self.logger.restart('a, b', 'c')
        self.assertIn('\'a, b\' and \'c\' services.', self.stream.getvalue())

    def test_no_names_is_rejected(self) -> None:
        for method in (self.logger.stop, self.logger.restart):
            with self.subTest(method=method), self.assertRaises(ValueError):
                method()


class SetupTests(unittest.TestCase):
    def test_unknown_level_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            Logger('LOUD')

    def test_second_logger_replaces_first(self) -> None:
        # Stacked handlers would print every message twice.
        first, second = io.StringIO(), io.StringIO()
        Logger(stream=first)
        Logger(stream=second).start('foo')
        self.assertEqual(first.getvalue(), '')
        self.assertEqual(second.getvalue().count('\n'), 1)

    def test_names_keep_loggers_separate(self) -> None:
        first, second = io.StringIO(), io.StringIO()
        one = Logger(stream=first, name='one')
        Logger(stream=second, name='two')
        one.start('foo')
        self.assertIn('foo', first.getvalue())
        self.assertEqual(second.getvalue(), '')

    def test_host_application_logging_is_untouched(self) -> None:
        # A reusable class must not reconfigure the program importing it.
        root = logging.getLogger()
        before = root.level, root.handlers[:]
        Logger('DEBUG', io.StringIO())
        self.assertEqual((root.level, root.handlers), before)
