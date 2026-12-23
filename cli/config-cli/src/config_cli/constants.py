'''Fixed values shared by the config class and its command line.'''

from typing import Any

PROG = 'config_cli'
DEFAULT_PATH = 'config.json'

# Default settings. Edit these, or pass your own `template` to `Config`.
TEMPLATE: dict[str, Any] = {
    'app': {'name': 'my-app', 'debug': False},
    'logging': {'level': 'INFO'},
}
