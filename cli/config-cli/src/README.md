# Config CLI

A reusable config class for JSON settings files, with a command line.
Default settings live in a template, and the file only needs to hold the
values that differ from it.

Standard library only. Python 3.13 or later.

## How to Run

```sh
$ python -m config_cli init
$ python -m config_cli get app.name
my-app
$ python -m config_cli set app.debug true
$ python -m config_cli --file other.json show
```

`pip install -e .` also installs the config_cli command.

The file is `config.json` in the current folder unless `--file` is given.
`set` reads its value as JSON (`true`, `8080`), or else as plain text.
Config errors exit code 1. Bad input exits code 2.

## Use from Python

```python
from config_cli import Config

config = Config('settings.json', {'server': {'port': 8080}})
config.set('server.port', 9000)
config.get('server.port')
```

## Reuse in a new project

Pass your own template to `Config`, as above. To change what the command
line uses, edit `TEMPLATE` in `constants.py`.

## Layout

| File                      | Role                                       |
|---------------------------|--------------------------------------------|
| `config_cli/config.py`    | `Config`: init, show, get and set          |
| `config_cli/cli.py`       | `Cli`: parses arguments and calls `Config` |
| `config_cli/constants.py` | Default path and template                  |
| `config_cli/errors.py`    | `ConfigError`                              |
| `config_cli/main.py`      | Entry point for the installed command      |
| `tests/support.py`        | shared test help                           |

## Tests

```sh
uv sync
uv run pytest
uv run ruff check . && uv run ruff format --check .
uv run mypy
```
