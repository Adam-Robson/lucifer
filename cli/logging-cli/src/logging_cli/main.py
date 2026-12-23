'''Entry point for the installed `logging_cli` command.'''

from logging_cli.cli import Cli


def main() -> int:
    '''Run the CLI and return the process exit code.'''
    return Cli().run()
