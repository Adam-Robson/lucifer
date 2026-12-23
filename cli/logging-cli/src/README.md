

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

## Layout

| File                          | Role                                       |
|-------------------------------|--------------------------------------------|
| `logging_cli/main.py`         | Build parser, configure logger, dispatches |
| `logging_cli/config.py`       | Log levels, format and configure logger    |
| `logging_cli/cmds/base.py`    | `Cmd` protocol every subcommand meets      |
| `logging_cli/cmds/start.py`   | `start NAME`                               |
| `logging_cli/cmds/stop.py`    | `stop NAME [NAME ...]`                     |
| `logging_cli/cmds/restart.py` | `restart NAME [NAME ...]`                  |
| `logging_cli/cmds/format.py`  | `'a', 'b' and 'c'` list wording            |
| `tests/support.py`            | shared test help                           |

## Add a command

1. Write a class with `name`, `help`, `nargs` and `run(services)`, that
   takes a `logging.Logger` in its constructor.
2. Add it to the tuple in `build_cmds()` in `main.py`

## Configuration

No environment variables are used.

## Tests

```sh
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run mypy
```
