import logging
import unittest

from logging_cli.cmds import RestartCmd
from logging_cli.cmds import StartCmd
from logging_cli.cmds import StopCmd

LOGGER_NAME = 'test.command'


class StartCmdTests(unittest.TestCase):
    def setUp(self) -> None:
        self.command = StartCmd(logging.getLogger(LOGGER_NAME))

    def test_logs_debug_then_info(self) -> None:
        with self.assertLogs(LOGGER_NAME, level='DEBUG') as logs:
            self.command.run(['foo'])
        self.assertEqual(
            logs.output,
            [
                f'DEBUG:{LOGGER_NAME}:About to start foo',
                f'INFO:{LOGGER_NAME}:Started the \'foo\' service.',
            ],
        )

    def test_more_than_one_name_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.command.run(['foo', 'bar'])

    def test_no_name_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.command.run([])


class StopCmdTests(unittest.TestCase):
    def setUp(self) -> None:
        self.command = StopCmd(logging.getLogger(LOGGER_NAME))

    def test_single_service_is_singular(self) -> None:
        with self.assertLogs(LOGGER_NAME, level='INFO') as logs:
            self.command.run(['foo'])
        self.assertEqual(
            logs.output, [f'INFO:{LOGGER_NAME}:Stopped the \'foo\' service.']
        )

    def test_several_services_are_plural(self) -> None:
        with self.assertLogs(LOGGER_NAME, level='DEBUG') as logs:
            self.command.run(['foo', 'bar'])
        self.assertEqual(
            logs.output,
            [
                f'DEBUG:{LOGGER_NAME}:About to stop \'foo\' and \'bar\'',
                f'INFO:{LOGGER_NAME}:Stopped the \'foo\' and \'bar\' services.',
            ],
        )

    def test_no_names_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.command.run([])


class RestartCmdTests(unittest.TestCase):
    def setUp(self) -> None:
        self.command = RestartCmd(logging.getLogger(LOGGER_NAME))

    def test_three_services(self) -> None:
        with self.assertLogs(LOGGER_NAME, level='DEBUG') as logs:
            self.command.run(['foo', 'bar', 'baz'])
        self.assertEqual(
            logs.output,
            [
                f'DEBUG:{LOGGER_NAME}:About to restart '
                '\'foo\', \'bar\' and \'baz\'',
                f'INFO:{LOGGER_NAME}:Restarted the '
                '\'foo\', \'bar\' and \'baz\' services.',
            ],
        )

    def test_no_names_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.command.run([])
