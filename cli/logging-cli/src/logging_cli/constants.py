'''Fixed values shared by the logger and its command line.'''

PROG = 'logging_cli'
LEVELS = ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL')
DEFAULT_LEVEL = 'INFO'

# `funcName` is the `Logger` method that wrote the record, such as `start`.
LOG_FORMAT = '%(levelname)s %(funcName)s %(message)s'

# Method name on `Logger`, help text, and `nargs` for `argparse`.
COMMANDS: tuple[tuple[str, str, int | str], ...] = (
    ('start', 'Start a service', 1),
    ('stop', 'Stop one or more services', '+'),
    ('restart', 'Restart one or more services', '+'),
)
