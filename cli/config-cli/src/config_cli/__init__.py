'''A reusable config class for JSON settings files, with a CLI.'''

from config_cli.config import Config
from config_cli.errors import ConfigError

__all__ = ['Config', 'ConfigError']
