'''Centralized logging configuration.'''

import logging
from typing import TextIO


LEVELS = ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL')
DEFAULT_LEVEL = 'INFO'
LOG_FORMAT = '%(levelname)s %(name)s %(message)s'


def config(lvl: str, stream: TextIO | None) -> None:
    '''
    Send log records at `lvl` and above to `stream`.

    Standard error is logging's default
    '''
    if lvl not in LEVELS:
        raise ValueError(f'unknown log level: {lvl!r}')
    logging.basicConfig(
        level=lvl, format=LOG_FORMAT, stream=stream, force=True
    )
    
