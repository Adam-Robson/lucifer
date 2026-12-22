"""`stop` subcommand: stop one or more services."""

import logging
from collections.abc import Sequence

from service_cli.commands.formatting import quote_services, service_noun


class StopCommand:
    """Stop one or more services."""

    name = "stop"
    help = "Stop one or more services"
    nargs: int | str = "+"

    def __init__(self, logger: logging.Logger) -> None:
        self._logger = logger

    def run(self, services: Sequence[str]) -> None:
        """Stop every service in `services`."""
        listed = quote_services(services)
        self._logger.debug("About to stop %s", listed)
        # process commands ...
        self._logger.info(
            "Stopped the %s %s.", listed, service_noun(len(services))
        )
