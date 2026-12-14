# Development setup

## Project structure

```text
pyml-datasets/
├── .github/ISSUE_TEMPLATE/     # Issue forms (dataset, chore, documentation)
├── .github/workflows/          # CI workflows, each one calls Nox through uv
├── .github/PULL_REQUEST_TEMPLATE.md
├── assets/branding/            # Logos and the social preview image
├── development/                # Guides for the maintainer
├── docs/source/                # Sphinx documentation
│   ├── _generated/             # Generated includes (do not edit)
│   ├── datasets/               # One page per dataset
│   └── design/                 # Design notes
├── legal/evidence/             # One evidence file per dataset: where the license was read
├── LICENSES/                   # Full text of every license the data is under
├── pyml_datasets/              # Source code
│   ├── _cli/                   # The pyml-datasets command: list and show (private)
│   ├── data/                   # <name>.npz files and MANIFEST.json (generated)
│   ├── datasets/               # One module per dataset: INFO + load_<name>()
│   │   └── __init__.py         # DATASET_TASKS, the index of the datasets (generated)
│   ├── __init__.pyi            # Type information of the package, names every loader (generated)
│   ├── __main__.py             # python -m pyml_datasets
│   ├── _loader.py              # Reads an npz file into a Dataset
│   ├── _registry.py            # list_datasets, get_info, load_dataset
│   └── _types.py               # DatasetInfo and Dataset
├── scripts/                    # Development tools, not shipped in the wheel
│   ├── recipes/                # One recipe per dataset: how to get the arrays
│   ├── __main__.py             # Entry point of `python -m scripts`
│   ├── cli.py                  # The commands: new, build, gen, legal, refresh, check, list, show
│   ├── _console.py             # Colored output of the commands, with rich
│   ├── _npz.py                 # Converts, checks and saves the arrays of a data file
│   ├── _render.py              # Writes the generated text: notice, tables, includes
│   ├── build_datasets.py       # recipe + INFO -> data/<name>.npz
│   ├── generate.py             # INFO -> registry, NOTICE, README table, docs, manifest
│   ├── check_legal.py          # The legal gate
│   └── new_dataset.py          # Scaffolds the files of a new dataset
├── tests/                      # Test suite, organised by concern
│   └── expected/               # One module per dataset: independent facts
├── .python-version             # Python version uv uses by default (the Nox default)
├── .readthedocs.yaml           # Read the Docs config
├── .rumdl.toml                 # rumdl settings (Markdown lint)
├── CODE_OF_CONDUCT.md          # Contributor Covenant 3.0 (CC BY-SA 4.0), not the MIT code
├── CONTRIBUTING.md             # Entry point for contributors
├── LICENSE                     # MIT License (the code)
├── lychee.toml                 # lychee settings (link check of the Markdown files)
├── NOTICE.md                   # Creators, sources, citations, changes (generated)
├── noxfile.py                  # Nox sessions
├── pyproject.toml              # Project metadata, dependency groups and tool config
├── README.md                   # Project overview
├── SECURITY.md                 # How to report a vulnerability privately
└── uv.lock                     # Exact version of every locked dependency (committed)
```

A dataset is described once, in `pyml_datasets/datasets/<name>.py` (its `INFO`). Everything
that says where a dataset comes from or under which license it is distributed is generated
from it, see [single_source.rst](../docs/source/design/single_source.rst).

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/). It also installs the Python
  versions that are missing, so Python 3.12, 3.13 and 3.14 do not have to be installed by hand
  to run the whole Nox matrix. A single version can be run with `nox -s tests-3.13`.

To work on the code, create the project environment (`.venv`) with the development tools:

```bash
uv sync --locked    # the default group, dev: tests, lint, types, docstrings, packaging
uv run pytest       # run a command inside .venv, no activation needed
```

## Dependency groups

The development tools are **dependency groups** ([PEP 735](https://peps.python.org/pep-0735/))
in `pyproject.toml`, not extras. They are not part of the published package: `pip install
pyml-datasets` installs the packages of `dependencies` in `pyproject.toml` (NumPy alone) and no
group. The package has one extra, `cli`, with rich and rich-argparse for the command line.
`uv.lock` pins the exact version of every package of every group and of the extra.

| Group           |                    Purpose                     |
|:----------------|:----------------------------------------------:|
| `dev-test`      |        pytest, pytest-sugar, pytest-cov        |
| `dev-lint`      |                      ruff                      |
| `dev-types`     |                      mypy                      |
| `dev-docstring` |                  interrogate                   |
| `dev-package`   |               build (the wheel)                |
| `dev-scripts`  |     rich and rich-argparse (for `scripts`)     |
| `dev`           | all `dev-*` groups, scikit-learn and ucimlrepo |
| `docs-lint`     |          doc8, rstcheck, sphinx-lint           |
| `docs-build`    |        Sphinx, its theme and extensions        |
| `docs`          |          `docs-lint` and `docs-build`          |
| `docs-live`     |       `docs-build` and sphinx-autobuild        |
| `md-lint`       |                     rumdl                      |
| `md-links`      |       lychee (the `lychee-bin` package)        |
| `nox`           |              Nox, to run sessions              |

scikit-learn and ucimlrepo are needed only to rebuild data files, never to use the package.

`uv sync` installs the `dev` group by default. Add or replace groups with flags:

```bash
uv sync --locked                      # the project and the dev group
uv sync --locked --group docs         # add one more group
uv sync --locked --all-groups         # every group
uv sync --locked --only-group nox     # only one group, without the project
```

`uv sync` makes `.venv` match the groups you ask for exactly, so it also **removes** the
packages of the groups you did not name. `--locked` makes uv fail instead of changing
`uv.lock` when it is out of date. Without it, `uv sync` and `uv run` update the lock file
silently.

## Dependencies and the lock file

> [!WARNING]
> `uv.lock` is generated by uv and is committed. Never edit it by hand.

Everyone, and the CI, installs the same versions. `pyproject.toml` holds the lower bounds
(`pytest>=8.0`), `uv.lock` holds the exact versions.

```bash
uv add --group dev-test pytest-xdist   # add a tool to a group and update the lock
uv remove --group dev-test pytest-xdist
uv lock                                # re-resolve after editing pyproject.toml by hand
uv lock --check                        # is uv.lock up to date? (writes nothing)
uv lock --upgrade                      # move every package to the newest allowed version
uv lock --upgrade-package ruff         # move one package only
```

Commit `uv.lock` together with the `pyproject.toml` change. The CI uses `--locked`, so a
forgotten `uv lock` turns the checks red. After an upgrade, run `nox` before you commit: a new
version can bring new lint rules or warnings (pytest runs with `filterwarnings = ["error"]`).

Two things are outside the lock: the `[build-system]` requirement (`setuptools`), which
is installed in an isolated build environment, and the Python version itself.

## Dependabot

Dependabot opens a pull request every week for the packages of `uv.lock` and for the actions
of the workflows. Such a pull request is merged when its checks pass. Comment
`@dependabot rebase` to bring it up to date.

> [!WARNING]
> Do not press *Update branch* on a Dependabot pull request. It can leave commits without a
> verified signature, which `main` refuses. Comment `@dependabot recreate` to repair it.

## Live documentation

To see the documentation while editing it:

```bash
uv run --group docs-live sphinx-autobuild docs/source docs/build/html
```

The logos and the social preview image are read from `assets/branding`, so add
`--watch assets` to the command if they change.

## Nox sessions

Every session installs its own environment from `uv.lock` (`uv sync --locked`) and only the
groups it needs.

| Session          |      Python      | Groups                      |                                     What it runs                                     |
|:-----------------|:----------------:|:----------------------------|:------------------------------------------------------------------------------------:|
| `lint`           |       3.13       | `dev-lint`                  |                          ruff check and ruff format --check                          |
| `types`          |       3.13       | `dev-types`, `dev-test`     |                 mypy (strict) on `pyml_datasets`, `scripts`, `tests`                 |
| `docstrings`     |       3.13       | `dev-docstring`, `dev-test` |             interrogate (100% coverage) and the doctests of the package              |
| `legal`          |       3.13       | `dev`                       |                              `python -m scripts check`                               |
| `markdown`       |       3.13       | `md-lint`                   |                    rumdl: syntax and style of the Markdown files                     |
| `tests`          | 3.12, 3.13, 3.14 | `dev-test`                  |                      pytest and the coverage of `pyml_datasets`                      |
| `tests-min`      |       3.12       | `dev-test`                  | as `tests`, with the oldest supported NumPy, rich and rich-argparse installed on top |
| `docs`           |       3.13       | `docs`                      |                    sphinx-lint, doc8, rstcheck, `sphinx-build -W`                    |
| `linkcheck`      |       3.13       | `docs-build`                |                 Sphinx linkcheck, validity of every link in the docs                 |
| `markdown-links` |       3.13       | `md-links`                  |       lychee: external links of the Markdown files, not the links between them       |
| `package`        |       3.13       | `dev-package`               |  builds the wheel, checks its contents, imports an installed copy, runs its command  |

The sessions that import the command line (`types`, `docstrings`, `tests`, `tests-min`, `docs`
and `linkcheck`) install the `cli` extra on top of their groups. `package` installs the wheel
without the extra first and checks that the command refuses to start with a message and exit
code 3, then installs it with the extra and runs the command.

`nox` without arguments runs every session except `linkcheck` and `markdown-links`, which need
the network and are slow.

```bash
uv run --locked --only-group nox nox -l                    # list all sessions
uv run --locked --only-group nox nox -s lint               # run one session
uv run --locked --only-group nox nox -s tests-3.13         # one session on one Python version
uv run --locked --only-group nox nox -s tests -- -k penguins   # arguments after -- go to pytest
uv run --locked --only-group nox nox -R                    # reuse the existing environments
```

If `nox` is already available in your shell (for example after `uv sync --group nox`), you
can drop the `uv run --locked --only-group nox` prefix and type `nox -s lint`.

## Continuous integration

Every workflow installs uv (`astral-sh/setup-uv`, with the cache keyed on `uv.lock`) and calls
Nox, so a failure in the CI is reproduced locally with the same command:
`uv run --locked --only-group nox nox -s <session>`.

| Workflow             | Runs on                     | Nox sessions                                                   |
|:---------------------|:----------------------------|:---------------------------------------------------------------|
| `quality.yml`        | push, pull request          | `lint`, `types`, `docstrings`, `legal`, `markdown`, `package`  |
| `tests.yml`          | push, pull request          | `tests` on 3.12, 3.13, 3.14 (and 3.13 on Windows), `tests-min` |
| `docs.yml`           | push, pull request          | `docs`                                                         |
| `linkcheck.yml`      | weekly schedule, manual run | `linkcheck`                                                    |
| `markdown-links.yml` | weekly schedule, manual run | `markdown-links`                                               |

"Push" means a push to `main`, and a pull request means one that targets `main`.
