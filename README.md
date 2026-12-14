<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/branding/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/branding/logo.svg">
    <img alt="pyml-datasets" src="assets/branding/logo.svg" width="420">
  </picture>
</p>

| Project | Badges |
|:--------|:---------|
| **Package** | [![Release](https://img.shields.io/github/v/release/sherzod-juraev/pyml-datasets)](https://github.com/sherzod-juraev/pyml-datasets/releases) [![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13%20%7C%203.14-blue)](https://www.python.org/) [![Code: MIT](https://img.shields.io/badge/code-MIT-yellow.svg)](LICENSE) [![Data: per dataset](https://img.shields.io/badge/data-per%20dataset-lightgrey.svg)](#license) |
| **CI** | [![Tests](https://github.com/sherzod-juraev/pyml-datasets/actions/workflows/tests.yml/badge.svg)](https://github.com/sherzod-juraev/pyml-datasets/actions/workflows/tests.yml) [![Quality](https://github.com/sherzod-juraev/pyml-datasets/actions/workflows/quality.yml/badge.svg)](https://github.com/sherzod-juraev/pyml-datasets/actions/workflows/quality.yml) [![Docs](https://github.com/sherzod-juraev/pyml-datasets/actions/workflows/docs.yml/badge.svg)](https://github.com/sherzod-juraev/pyml-datasets/actions/workflows/docs.yml) |
| **Docs** | [![Documentation](https://readthedocs.org/projects/pyml-datasets/badge/?version=latest)](https://pyml-datasets.readthedocs.io/en/latest/) |
| **Quality** | [![Ruff](https://img.shields.io/badge/Ruff-enabled-brightgreen)](https://docs.astral.sh/ruff/) [![mypy: strict](https://img.shields.io/badge/mypy-strict-blue.svg)](https://mypy.readthedocs.io/) [![Interrogate](https://img.shields.io/badge/Interrogate-100%25-brightgreen)](https://interrogate.readthedocs.io/) [![Coverage: 99%+](https://img.shields.io/badge/coverage-99%25%2B-brightgreen)](https://pytest-cov.readthedocs.io/) [![Nox](https://img.shields.io/badge/nox-sessions-blue)](https://nox.thea.codes/) |

> **Classic tabular datasets for machine learning, stored as NumPy `.npz` files.**

Each dataset is loaded with a single function call and carries its license, its source and its
citation. Nothing is downloaded at runtime, and pandas is not needed.

- **Documentation**: <https://pyml-datasets.readthedocs.io>
- **Source code**: <https://github.com/sherzod-juraev/pyml-datasets>
- **Main library**: [pyml](https://github.com/sherzod-juraev/pyml), a from-scratch machine
  learning library that uses these datasets in its examples

## Project scope

pyml-datasets is a personal, educational project. It was built by a student for
[pyml](https://github.com/sherzod-juraev/pyml) and as practice in packaging data properly. It may
be used, forked and developed further under the terms of its [licenses](#license).

> [!NOTE]
> Contributions are not actively sought. An issue or a pull request may be answered slowly or not
> at all.

Version 0.1.0 included three datasets (Diabetes, Linnerud and California Housing) whose
redistribution terms had not been confirmed. This was an unintentional error in the license
check. They were removed in 0.2.0. Since then, a dataset is bundled only if it is explicitly
under **CC0 1.0** or **CC BY 4.0**, and the evidence is kept in `legal/evidence/`. Rights holders
can ask for a change or a removal, see [Takedown and corrections](#takedown-and-corrections).

## Quick example

Every loader returns a `Dataset` with the features `X` and the targets `y`:

```python
from pyml_datasets import load_wine

X, y = load_wine()
print(X.shape, y.shape)  # (178, 13) (178,)
```

The license and the citation are always available, without reading the data:

```python
from pyml_datasets import get_info, list_datasets

print(list_datasets("classification"))
info = get_info("iris")
print(info.license, info.citation)
```

Some datasets have missing values. They are stored as `NaN` in `X`, and `has_missing` reports
them:

```python
from pyml_datasets import load_penguins

data = load_penguins()
print(data.has_missing, data.categorical_features)
```

Together with [pyml](https://github.com/sherzod-juraev/pyml):

```python
from pyml.model_selection import train_test_split
from pyml.neighbors import KNNClassifier
from pyml_datasets import load_iris

X, y = load_iris()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = KNNClassifier(n_neighbors=5)
model.fit(X_train, y_train)
print(model.score(X_test, y_test))  # accuracy on the test set
```

Importing `pyml_datasets` does not open any data file. A file is read from disk only when the
matching `load_*` function is called. Nothing is cached, so each call reads the file again.

## Installation

> [!NOTE]
> pyml-datasets is not published on PyPI. It is installed directly from GitHub.

Python 3.12 or newer is required. The data is read with NumPy alone, which is the only package
that a plain installation needs. The [command line](#command-line) also uses rich and
rich-argparse, which belong to the optional `cli` extra.

With pip:

```bash
pip install git+https://github.com/sherzod-juraev/pyml-datasets.git
```

With [uv](https://docs.astral.sh/uv/):

```bash
uv add git+https://github.com/sherzod-juraev/pyml-datasets.git
```

To install a fixed release, add its tag, replacing `vX.Y.Z` with a tag from the
[Releases](https://github.com/sherzod-juraev/pyml-datasets/releases) page:

```bash
pip install git+https://github.com/sherzod-juraev/pyml-datasets.git@vX.Y.Z
uv add git+https://github.com/sherzod-juraev/pyml-datasets.git --tag vX.Y.Z
```

The command line needs the `cli` extra, which installs rich and rich-argparse:

```bash
pip install "pyml-datasets[cli] @ git+https://github.com/sherzod-juraev/pyml-datasets.git"
uv add "pyml-datasets[cli] @ git+https://github.com/sherzod-juraev/pyml-datasets.git"
```

Without the extra the command prints which package is missing and ends with exit code 3.

## Command line

The package installs a command that prints the license, the source and the citation of a
dataset, without writing any Python:

```bash
pyml-datasets list                                    # a table of all datasets
pyml-datasets list --task regression --sort samples   # one task, ordered by size
pyml-datasets show iris                               # the facts about one dataset
pyml-datasets show german_credit --full               # with the changes and the notes
```

It also runs as `python -m pyml_datasets`. The output is meant for people, it is not a stable
interface. See the documentation for the details.

## What's inside

This table is generated from the data files. See [NOTICE.md](NOTICE.md) for the creators,
the sources, the citations and the changes made to each dataset.

<!-- datasets:start -->
| Function | Task | Samples × features | Missing values | License |
|:---------|:-----|:------------------:|:--------------:|:-------:|
| `load_abalone` | Regression | 4177 × 8 | no | CC BY 4.0 |
| `load_adult` | Classification | 48842 × 14 | yes | CC BY 4.0 |
| `load_airfoil_self_noise` | Regression | 1503 × 5 | no | CC BY 4.0 |
| `load_auto_mpg` | Regression | 398 × 7 | yes | CC BY 4.0 |
| `load_bank_marketing` | Classification | 45211 × 16 | no | CC BY 4.0 |
| `load_breast_cancer` | Classification | 569 × 30 | no | CC BY 4.0 |
| `load_combined_cycle_power_plant` | Regression | 9568 × 4 | no | CC BY 4.0 |
| `load_concrete_strength` | Regression | 1030 × 8 | no | CC BY 4.0 |
| `load_credit_card_default` | Classification | 30000 × 23 | no | CC BY 4.0 |
| `load_digits` | Classification | 1797 × 64 | no | CC BY 4.0 |
| `load_energy_efficiency` | Regression | 768 × 8 | no | CC BY 4.0 |
| `load_forest_fires` | Regression | 517 × 12 | no | CC BY 4.0 |
| `load_german_credit` | Classification | 1000 × 20 | no | CC BY 4.0 |
| `load_iris` | Classification | 150 × 4 | no | CC BY 4.0 |
| `load_mushroom` | Classification | 8124 × 22 | yes | CC BY 4.0 |
| `load_penguins` | Classification | 344 × 7 | yes | CC0 1.0 |
| `load_real_estate_valuation` | Regression | 414 × 6 | no | CC BY 4.0 |
| `load_superconductivity` | Regression | 21263 × 81 | no | CC BY 4.0 |
| `load_wine` | Classification | 178 × 13 | no | CC BY 4.0 |
| `load_wine_quality` | Regression | 6497 × 11 | no | CC BY 4.0 |
<!-- datasets:end -->

## License

The code is released under the [MIT license](LICENSE). The datasets were created by other
people and keep the license of their source, either
[CC0 1.0](LICENSES/CC0-1.0.txt) or [CC BY 4.0](LICENSES/CC-BY-4.0.txt), as shown in the
table.

> [!IMPORTANT]
> CC BY 4.0 requires attribution. A dataset that is used should be cited as given in
> [NOTICE.md](NOTICE.md) or in `get_info(name).citation`.

The wheel ships `NOTICE.md` and the license texts.

Each license was checked at the source of the dataset on the date written in
`legal/evidence/<name>.md`. This is not legal advice. A license can change at the source, so it
should be checked again where it matters.

## Takedown and corrections

A creator or rights holder of a bundled dataset may report a wrong license, attribution or list
of changes, or object to its distribution, by writing to 📧 <juraevsherzod9943@gmail.com>. The
dataset will be corrected or removed. Removal from the git history is also possible on request.

## Documentation

| Page | Contents |
|:-----|:---------|
| [Datasets](https://pyml-datasets.readthedocs.io/en/latest/datasets/index.html) | Features, target and example of every dataset |
| [License](https://pyml-datasets.readthedocs.io/en/latest/license.html) | Terms of the code and of the data |
| [Changelog](https://pyml-datasets.readthedocs.io/en/latest/changelog.html) | Changes in each release |
| [pyml documentation](https://pyml-edu.readthedocs.io) | The companion library |

## Development

The project is managed with [uv](https://docs.astral.sh/uv/). From a clone of the repository:

```bash
uv run --locked --only-group nox nox    # lint, types, tests, docs and the other checks
```

| Document | Contents |
|:---------|:---------|
| [CONTRIBUTING.md](CONTRIBUTING.md) | First steps, issues and pull requests, commits and versions |
| [development/](development/README.md) | Setup, conventions, adding a dataset, licensing, releasing |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Standards of conduct |
| [SECURITY.md](SECURITY.md) | Private vulnerability reporting |
