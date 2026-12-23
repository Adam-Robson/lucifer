'''Entry point for the installed `config_cli` command.'''

from config_cli.cli import Cli


def main() -> int:
    '''Run the CLI and return the process exit code.'''
    return Cli().run()
