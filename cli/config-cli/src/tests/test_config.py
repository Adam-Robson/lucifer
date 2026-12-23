'''Checks for `Config` used directly from Python, without the CLI.'''

import json

from config_cli import Config
from config_cli import ConfigError
from tests.support import TempConfigTestCase

TEMPLATE = {'app': {'name': 'demo', 'port': 80}}


class ConfigTests(TempConfigTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.config = Config(self.path, TEMPLATE)

    def test_init_writes_the_template(self) -> None:
        self.config.init()
        self.assertEqual(json.loads(self.path.read_text()), TEMPLATE)

    def test_init_keeps_an_existing_file(self) -> None:
        # Running `init` twice must not wipe out saved settings.
        self.path.write_text('{}')
        with self.assertRaises(ConfigError):
            self.config.init()
        self.assertEqual(self.path.read_text(), '{}')

    def test_template_is_used_without_a_file(self) -> None:
        self.assertEqual(self.config.get('app.name'), 'demo')

    def test_set_saves_only_the_change(self) -> None:
        # Copying defaults into the file would freeze them there, and later
        # template changes would have no effect.
        self.config.set('app.port', 8080)
        self.assertEqual(
            json.loads(self.path.read_text()), {'app': {'port': 8080}}
        )
        self.assertEqual(
            self.config.show(), {'app': {'name': 'demo', 'port': 8080}}
        )

    def test_unknown_keys_are_rejected(self) -> None:
        for key in ('missing', 'app.missing', 'app.name.deeper', ''):
            with self.subTest(key=key), self.assertRaises(ConfigError):
                self.config.get(key)

    def test_set_rejects_keys_that_break_the_structure(self) -> None:
        for key in ('app', 'app.name.deeper', 'app..name', ''):
            with self.subTest(key=key), self.assertRaises(ConfigError):
                self.config.set(key, 1)
        self.assertFalse(self.path.exists())

    def test_unusable_files_are_rejected(self) -> None:
        for text in ('{broken', '[1, 2]'):
            self.path.write_text(text)
            with self.subTest(text=text), self.assertRaises(ConfigError):
                self.config.show()

    def test_changing_a_result_does_not_change_the_template(self) -> None:
        self.config.show()['app']['name'] = 'changed'
        self.assertEqual(self.config.get('app.name'), 'demo')
