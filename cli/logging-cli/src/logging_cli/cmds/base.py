'''A contract for every subcommand.'''

from collections.abc import Sequence
from typing import Protocol


class Cmd(Protocol):
    '''
    A subcommand the CLI can register and dispatch to.
    `name` is the word typed on the command line;
    `help` is shown by `--help`;
    `nargs` are the arguments handed to `argparse` when defining the command
    to execute. specify number of arguments expected by 1 for one,
    or + for one or more.
    '''

    name: str
    help: str
    nargs: int | str

    def run(self, services: Sequence[str]) -> None:
        '''Carry out the command for the given service names.'''
        ...
