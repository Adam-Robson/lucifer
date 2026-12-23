'''End-to-end checks of the command line.'''

import contextlib
import io

from config_cli.cli import Cli
from tests.support import TempConfigTestCase


class CliTests(TempConfigTestCase):
    def run_cli(self, *argv: str) -> tuple[int, str, str]:
        '''Return the exit code, the output and the error output.'''
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err):
            code = Cli(out).run(['--file', str(self.path), *argv])
        return code, out.getvalue(), err.getvalue()

    def test_init_then_get(self) -> None:
        self.assertEqual(self.run_cli('init'), (0, '', ''))
        self.assertEqual(self.run_cli('get', 'app.name'), (0, 'my-app\n', ''))

    def test_set_keeps_json_types(self) -> None:
        # Without this, `false` would be saved as text, which is truthy.
        for text in ('true', '8080', 'plain text'):
            with self.subTest(text=text):
                self.run_cli('set', 'app.value', text)
                self.assertEqual(
                    self.run_cli('get', 'app.value'), (0, f'{text}\n', '')
                )
        self.run_cli('set', 'app.value', 'false')
        self.assertIn('"value": false', self.run_cli('show')[1])

    def test_config_errors_exit_with_code_1(self) -> None:
        code, out, err = self.run_cli('get', 'missing')
        self.assertEqual((code, out), (1, ''))
        self.assertEqual(err, 'config_cli: unknown key: missing\n')

    def test_usage_errors_exit_with_code_2(self) -> None:
        for argv in ([], ['get'], ['set', 'app.name'], ['launch']):
            with self.subTest(argv=argv):
                with self.assertRaises(SystemExit) as caught:
                    self.run_cli(*argv)
                self.assertEqual(caught.exception.code, 2)
