# Adding a dataset

> [!IMPORTANT]
> The package holds as many classification as regression datasets. Each new dataset takes the
> other task than the one before it.

> [!WARNING]
> Never write a license, a DOI, an identifier, a name, a link, a count or a code table from
> memory. Read it on the page of the source. The facts of the tests come from the original file,
> not from the `.npz` file that is under test.

The example adds `seeds`. Every step is done with the tools, and only the lines marked `TODO`
are edited by hand. The commands run in the project environment, so `uv run` comes before them
(the `dev` group has everything they need).

**1. Decide that it is allowed.** Read the [admission policy](LICENSING.md#admission-policy).
If the license page is not clear, stop here.

**2. Scaffold.**

```bash
uv run -m scripts new seeds -l by -t clf
```

`-l` takes `CC0-1.0` (`cc0`) or `CC-BY-4.0` (`by`), `-t` takes `classification` (`clf`) or
`regression` (`reg`). The full names work as well.

This creates five files and refuses to overwrite anything:

| File                                | What goes into it                                         |
|:------------------------------------|:----------------------------------------------------------|
| `pyml_datasets/datasets/seeds.py`   | `INFO` (provenance, license) and `load_seeds()`           |
| `scripts/recipes/seeds.py`          | `build()`: how to get the arrays, returns `Built`         |
| `tests/expected/seeds.py`           | Facts from the source: shape, class counts, means         |
| `docs/source/datasets/seeds.rst`    | Prose for students: features, target, example             |
| `legal/evidence/seeds.md`           | Where and when the license was read                       |

**3. Fill in `INFO`.** Every field is validated when the module is imported: the license
must be allowed, URLs must be `https`, the DOI must look like a DOI, creators and changes
must not be empty. Set `has_missing=True` if the data has `NaN`, and `categorical={...}` for
categorical features (feature name -> names of the categories, in code order).

**4. Write the recipe.** `build()` returns a `Built` with `X`, `y`, `feature_names`, and
optionally `target_names` and `extras`. A recipe gets the arrays in one of two ways. For a
file on the internet use `scripts.recipes._sources.download(url, sha256)`; it accepts only
`https` and checks the digest. For a UCI dataset use `ucimlrepo` (`fetch_ucirepo(id=...)`,
see `scripts/recipes/credit_card_default.py`): check the shape, the dtypes, the target
values and the variable descriptions, and save `ucimlrepo_version` in `extras`. Do not
import pandas in a recipe, use the methods of the frames that `ucimlrepo` returns. Missing
values become `NaN`, categories become integer codes. Values that the source does not
document stay as they are and are described in `notes`. Check the expected shape and
values, so a silent change at the source is noticed. A recipe knows nothing about licenses.

**5. Build the data file and generate.**

```bash
uv run -m scripts build seeds
uv run -m scripts gen
```

`uv run -m scripts refresh seeds` runs both and the legal check in a row.

`uv run -m scripts list` and `uv run -m scripts show seeds` print the table of the datasets and the
facts about one dataset. They run the `pyml-datasets` command of the package.

The first command combines the recipe and `INFO`, validates the arrays and saves
`pyml_datasets/data/seeds.npz`. The second updates the index of the datasets (`DATASET_TASKS`), the
exports, `NOTICE.md`, the README table, the toctree of the datasets index, the other documentation
includes and `MANIFEST.json`. Never edit those by hand; `gen --check` fails after a hand edit. A
dataset module is imported when the dataset is first used, not by `import pyml_datasets`, so the new
dataset costs nothing at import time. Running `gen` again changes nothing when nothing changed.

**6. Fill in the facts and the evidence.** Write `tests/expected/seeds.py` from the source
documentation. A fact that is not on the page of the source (for example class counts) is checked
against the original file, and where it comes from is noted in a comment. Then write the
documentation page (`gen` adds it to the toctree) and `legal/evidence/seeds.md`. To finish the
evidence:

1. Open the license page in a browser and save it to the Wayback Machine.
2. Open the saved copy and check that it shows the license.
3. Put its link in `Archive`, and the name of the maintainer and the date in `Maintainer check`.

The date is written in UTC (rule 1 of the
[admission policy](LICENSING.md#admission-policy)): `date -u +%F` on Linux and macOS,
`(Get-Date).ToUniversalTime().ToString("yyyy-MM-dd")` in PowerShell. All of this is done before
the pull request is opened, because `legal` fails while either field is missing or `pending`.

**7. Check everything.**

```bash
uv run -m scripts check    # fails on TODO, missing evidence, license mismatch, missing archive or
                           # maintainer check, and on generated files that are out of date
uv run --locked --only-group nox nox    # lint, types, docstrings, legal, markdown, tests, docs, package
```

A normal dataset needs no new tests: the contract, integrity, missing-value and
legal tests run for it automatically. Add a test only for something special about it.
