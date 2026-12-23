

# Logging CLI

Lucifer is a logging utility that is based on a CLI application
starter template found in the Python logging
[cookbook](https://docs.python.org/3/howto/logging-cookbook.html),
rebuilt for my own style, standards and principles.

It starts, stops, and restarts services and shows how one
`--log-level` option controls the logging of every sub-command.

Standards lib. Python 3.13 or later.

## How to Run

```sh
$ python -m logging_cli start foo
INFO start Started the 'foo' service.

$ python -m logging_cli --log-level DEBUG stop foo bar
DEBUG stop About to stop 'foo' and 'bar'
INFO stop Stopped the 'foo' and 'bar' services.

$ python -m logging_cli --log-level WARNING restart foo bar baz
```

`pip install -e .` also installs the logging_cli command.

Log levels: `DEBUG` `INFO` `WARNING` `ERROR` `CRITICAL`
Logs go to standard error. Bad input exits code 2.

## Use from Python

```python
from logging_cli import Logger

logger = Logger('DEBUG')
logger.start('foo')
logger.stop('foo', 'bar')
```

`Logger(level, stream, name)` configures only its own named logger, so it
does not change the logging of the program that imports it.

## Layout

| File                       | Role                                        |
|----------------------------|---------------------------------------------|
| `logging_cli/logger.py`    | `Logger`: setup, commands and list wording  |
| `logging_cli/cli.py`       | `Cli`: parses arguments and calls `Logger`  |
| `logging_cli/constants.py` | Log levels, format and the command table    |
| `logging_cli/main.py`      | Entry point for the installed command       |
| `tests/support.py`         | shared test help                            |

## Add a command

1. Add a method to `Logger`.
2. Add its name, help text and `nargs` to `COMMANDS` in `constants.py`.

## Configuration

No environment variables are used.

## Tests

```sh
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run mypy
```
