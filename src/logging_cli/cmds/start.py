"""`start` subcommand: starts a single service."""

import logging
from collections.abc import Sequence


class StartCommand:
    """Start a single named service."""

    name = "start"
    help = "Start a service"
    nargs: int | str = 1

    def __init__(self, logger: logging.Logger) -> None:
        self._logger = logger

    def run(self, services: Sequence[str]) -> None:
        """Start the one service in ``services``."""
        if len(services) != 1:
            raise ValueError("start takes exactly one service name")
        service = services[0]
        self._logger.debug("About to start %s", service)
        # process commands ...
        self._logger.info("Started the '%s' service.", service)
