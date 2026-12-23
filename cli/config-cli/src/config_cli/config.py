'''The config: one class that reads and writes a JSON settings file.'''

import copy
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from config_cli.constants import DEFAULT_PATH
from config_cli.constants import TEMPLATE
from config_cli.errors import ConfigError


class Config:
    '''Settings from a JSON file, on top of a template of defaults.

    Keys are dotted paths, such as `app.name`. A setting missing from the
    file falls back to `template`, so the file only needs what differs.
    '''

    def __init__(
        self,
        path: str | Path = DEFAULT_PATH,
        template: Mapping[str, Any] = TEMPLATE,
    ) -> None:
        self._path = Path(path)
        self._template = copy.deepcopy(dict(template))

    def init(self) -> None:
        '''Write the template to a new file, never over an existing one.'''
        if self._path.exists():
            raise ConfigError(f'{self._path} already exists')
        self._write(self._template)

    def show(self) -> dict[str, Any]:
        '''Return every setting, with the file's values over the template.'''
        return self._merge(self._template, self._read())

    def get(self, key: str) -> Any:
        '''Return the setting or section at `key`.'''
        node: Any = self.show()
        for part in key.split('.'):
            if not isinstance(node, dict) or part not in node:
                raise ConfigError(f'unknown key: {key}')
            node = node[part]
        return node

    def set(self, key: str, value: Any) -> None:
        '''Save `value` at `key`, creating the file if needed.'''
        # Try it on the merged settings first, so that a clash with the
        # template is caught as well as one with the file.
        self._assign(self.show(), key, value)
        settings = self._read()
        self._assign(settings, key, value)
        self._write(settings)

    def _read(self) -> dict[str, Any]:
        '''Return the file's own settings, or none if it does not exist.'''
        try:
            settings = json.loads(self._path.read_text(encoding='utf-8'))
        except FileNotFoundError:
            return {}
        except ValueError as exc:
            raise ConfigError(f'{self._path} is not valid JSON') from exc
        if not isinstance(settings, dict):
            raise ConfigError(f'{self._path} must hold a JSON object')
        return settings

    def _write(self, settings: dict[str, Any]) -> None:
        '''Replace the file's contents with `settings`.'''
        text = json.dumps(settings, indent=2, ensure_ascii=False)
        self._path.write_text(f'{text}\n', encoding='utf-8')

    @classmethod
    def _merge(
        cls, base: dict[str, Any], changes: dict[str, Any]
    ) -> dict[str, Any]:
        '''Return a copy of `base` with `changes` applied at every depth.'''
        merged = copy.deepcopy(base)
        for key, value in changes.items():
            current = merged.get(key)
            if isinstance(current, dict) and isinstance(value, dict):
                merged[key] = cls._merge(current, value)
            else:
                merged[key] = value
        return merged

    @staticmethod
    def _assign(settings: dict[str, Any], key: str, value: Any) -> None:
        '''Set `key` in place, refusing to turn a section into a value.'''
        *parents, last = key.split('.')
        if not all((*parents, last)):
            raise ConfigError(f'invalid key: {key!r}')
        node = settings
        for parent in parents:
            node = node.setdefault(parent, {})
            if not isinstance(node, dict):
                raise ConfigError(f'{parent} in {key} is not a section')
        if isinstance(node.get(last), dict) and not isinstance(value, dict):
            raise ConfigError(f'{key} is a section, not a setting')
        node[last] = value
