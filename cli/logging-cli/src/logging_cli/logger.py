'''The logger: one class that configures logging and reports on services.'''

import logging
from typing import TextIO

from logging_cli.constants import DEFAULT_LEVEL
from logging_cli.constants import LEVELS
from logging_cli.constants import LOG_FORMAT
from logging_cli.constants import PROG


class Logger:
    '''Start, stop and restart services, logging each step.

    Records go to `stream`, or to standard error when it is `None`. Only the
    logger called `name` is configured, so the host application's own logging
    is left alone. Reusing a `name` replaces its earlier settings.
    '''

    def __init__(
        self,
        level: str = DEFAULT_LEVEL,
        stream: TextIO | None = None,
        name: str = PROG,
    ) -> None:
        if level not in LEVELS:
            raise ValueError(f'unknown log level: {level!r}')
        handler = logging.StreamHandler(stream)
        handler.setFormatter(logging.Formatter(LOG_FORMAT))
        self._logger = logging.getLogger(name)
        self._logger.handlers[:] = [handler]
        self._logger.propagate = False
        self._logger.setLevel(level)

    def start(self, service: str) -> None:
        '''Start a single service.'''
        self._logger.debug('About to start %s', service)
        # process command ...
        self._logger.info('Started the %s service.', self._quote(service))

    def stop(self, *services: str) -> None:
        '''Stop one or more services.'''
        listed = self._quote(*services)
        self._logger.debug('About to stop %s', listed)
        # process command ...
        self._logger.info('Stopped the %s %s.', listed, self._noun(*services))

    def restart(self, *services: str) -> None:
        '''Restart one or more services.'''
        listed = self._quote(*services)
        self._logger.debug('About to restart %s', listed)
        # process command ...
        self._logger.info('Restarted the %s %s.', listed, self._noun(*services))

    @staticmethod
    def _quote(*names: str) -> str:
        '''Join names as `'a'`, `'a' and 'b'` or `'a', 'b' and 'c'`.'''
        if not names:
            raise ValueError('at least one service name is required')
        *rest, last = [f'\'{name}\'' for name in names]
        return f'{', '.join(rest)} and {last}' if rest else last

    @staticmethod
    def _noun(*names: str) -> str:
        '''Return `service` for one name, otherwise `services`.'''
        return 'service' if len(names) == 1 else 'services'
