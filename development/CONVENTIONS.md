# Conventions

## Code

- Public names are importable from `pyml_datasets`: `load_<name>`, `load_dataset`,
  `get_info`, `list_datasets`, `Dataset`, `DatasetInfo`. The import block and `__all__` are
  generated, do not edit the parts between the `<generated:...>` markers.
- Everything is checked by mypy in strict mode, ruff (line length 100) and interrogate
  (100% docstring coverage, private members and scripts included).
- Data files are read with `allow_pickle=False`. Never store an object array.
- A recipe either downloads only from `https` addresses and pins the SHA-256 of the file,
  or reads a UCI dataset with `ucimlrepo` and checks its shape, dtypes and target values.
  A recipe does not import pandas.
- Files use LF line endings on every operating system, see `.gitattributes`.

## Generated files

The index of the datasets, the exports, `NOTICE.md`, the table of the README, the documentation
includes and `MANIFEST.json` are written by `uv run -m scripts gen`.

> [!WARNING]
> Never edit a generated file by hand. `uv run -m scripts gen --check`, which the `legal` session
> runs, fails on a file that differs from what would be generated.

## Docstrings

- NumPy style. The docstring explains the behavior and does not repeat the code.
- Examples are doctests. The `docstrings` session runs them, so they must stay correct.
- The examples of the documentation go into `.. doctest::` blocks, which the `docs` session
  runs. A `code-block` is not tested.

## Tests

`tests/` is organised by concern, not by source file:

| Tests                                                   | What they cover                          |
|:--------------------------------------------------------|:-----------------------------------------|
| `test_loader`, `test_registry`, `test_init`, `test_info` | reading and finding the datasets        |
| `test_lazy_loading`                                     | using one dataset imports no other       |
| `test_contract`, `test_missing_values`                  | the rules of every dataset               |
| `test_facts`                                            | the data against `tests/expected`        |
| `test_integrity`, `test_notice`                         | manifest, stored provenance, the notice  |
| `test_legal`, `test_legal_evidence`                     | the legal check                          |
| `test_generate_init`, `test_scripts`, `test_cli`        | the development scripts                  |
| `test_package_cli`, `test_list_options`                 | the `pyml-datasets` command              |
| `test_output_options`, `test_missing_cli_packages`      | its files, and a missing `cli` extra     |

- A test that must hold for every dataset uses the `name` fixture and runs once per dataset, so a
  new dataset is tested without writing a test.
- `tests/expected/<name>.py` holds facts taken from the source of the dataset, never copied from
  the file under test.
- A warning is a failure (`filterwarnings = ["error"]`). Fix its cause, or filter that one warning
  in `pyproject.toml` with a comment that says why.
- The `tests` and `tests-min` sessions measure the coverage of `pyml_datasets` with `pytest-cov`,
  branches included, and fail below `fail_under` in `pyproject.toml`. The coverage is measured only
  when no arguments follow `--`. To measure it by hand, run `uv run pytest --cov`. `scripts/` is
  not measured, its recipes need the network. The coverage badge in `README.md` shows this
  threshold, so change it together with `fail_under`.

## Dependencies

- A development tool goes into a group of `[dependency-groups]`, never into
  `[project] dependencies`, which is what the users of the package install.
- Every change of `pyproject.toml` dependencies is followed by `uv lock`, and `uv.lock` is
  committed in the same commit.
- A new Nox session installs only the groups it needs with `_sync(session, "--group", ...)`.

## Extending the project

| Goal                                   | Where                                                                  |
|:---------------------------------------|:-----------------------------------------------------------------------|
| allow another license                  | Avoid it unless there is a strong reason. `LICENSE_IDS` in `pyml_datasets/_types.py`, add `LICENSES/<id>.txt`, `pyproject.toml` license expression, `_LICENSE_NAMES` in `scripts/_render.py`, `new_dataset.py` and [LICENSING.md](LICENSING.md) |
| add a field that every dataset has     | `DatasetInfo` in `_types.py`, then `scripts/_render.py` to show it, then regenerate and rebuild (the `meta` array changes) |
| change the file format                 | Bump `_FORMAT_VERSION` in `_loader.py` and `FORMAT_VERSION` in `scripts/_npz.py`, rebuild everything, write the change in the changelog |
| add a new kind of task (e.g. clustering) | `TASKS` in `_types.py`, the dtype rules in `scripts/_npz.py`, the checks in `validate`, the loader doc |
| add a new generated file               | A function in `scripts/_render.py`, and one line in `expected_files()` of `scripts/generate.py` |
| add a legal rule                       | `scripts/check_legal.py` and a test in `tests/test_legal.py` or `tests/test_legal_evidence.py` |
| add a development tool                 | A group in `[dependency-groups]`, `uv lock`, then `_sync(session, "--group", ...)` in `noxfile.py` |
| rebuild a data file                    | `uv run -m scripts refresh NAME --force`; compare the new manifest digest with the old one |
