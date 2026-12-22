"""`restart` subcommand to restart one or more services."""

import logging
from collections.abc import Sequence

from service_cli.commands.formatting import quote_services, service_noun


class RestartCommand:
    """Restart one or more services."""

    name = "restart"
    help = "Restart one or more services"
    nargs: int | str = "+"

    def __init__(self, logger: logging.Logger) -> None:
        self._logger = logger

    def run(self, services: Sequence[str]) -> None:
        """Restart every service in ``services``."""
        listed = quote_services(services)
        self._logger.debug("About to restart %s", listed)
        # process command ...
        self._logger.info(
            "Restarted the %s %s.", listed, service_noun(len(services))
        )
