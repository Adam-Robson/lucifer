"""A contract for every subcommand."""

from collections.abc import Sequence
from typing import Protocol


class Cmd(Protocol):
    """
    A subcommand the CLI can register and dispatch to.
    `name` is the word typed on the command line; `help` is shown by `--help`;
    `nargs` is handed to `argparse` to enumerate the service names the command
    will take (1 for one and '+' for one or more
    """

    name: str
    help: str
    nargs: int | str

    def run(self, services: Sequence[str]) -> None:
        """Carry out the command for the given service names."""
        ...
