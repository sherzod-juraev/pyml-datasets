# Contributing

> [!NOTE]
> pyml-datasets is a personal, educational project, and contributions are not actively sought.
> An issue or a pull request may be answered slowly or not at all.

The code is open source under the [MIT License](LICENSE), so it may be forked, modified and
developed independently. The datasets keep their own licenses, see
[LICENSING.md](development/LICENSING.md) before copying any of them.

Everyone who takes part in the project is expected to follow the
[Code of Conduct](CODE_OF_CONDUCT.md). A security problem is reported privately, as described
in the [Security Policy](SECURITY.md), not in a public issue.

This file covers the first steps and the rules for commits and versions. The detailed guides are
listed in [development/README.md](development/README.md).

## Quick start

The project is managed with [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/sherzod-juraev/pyml-datasets.git
cd pyml-datasets
uv run --locked --only-group nox nox
```

The last command installs only Nox, at the version pinned in `uv.lock`, and runs every default
session in isolated virtual environments, the same way as the CI. See
[SETUP.md](development/SETUP.md#nox-sessions).

## Issues, branches and pull requests

1. Every piece of work starts as an issue, opened from one of the templates.
2. The branch is created from `main` in the *Development* panel of the issue. Its name has the
   kind of the work, the number of the issue and a short description, for example
   `dataset/120-seeds` or `docs/102-development-guides`.
3. The work goes into `main` through a pull request whose text starts with `Closes #N`. It is
   merged with a merge commit, not squashed, and the branch is deleted after the merge.

> [!IMPORTANT]
> `main` accepts a pull request only when all checks pass and every commit has a verified
> signature. There is no long-lived development branch.

## Commits and versions

- Commits follow [Conventional Commits](https://www.conventionalcommits.org/) and are signed.
- `__version__` in `pyml_datasets/__init__.py` is the single source of truth for the version.

The kind of change decides the version and the section of the changelog:

| Change                                                   | Version | Changelog          |
|:---------------------------------------------------------|:--------|:-------------------|
| A new dataset                                            | MINOR   | `Added`            |
| A new feature of the package or of its command           | MINOR   | `Added`            |
| Changed requirements of the package                      | MINOR   | `Changed`          |
| A removed dataset or a new data format (breaking)        | MINOR   | `Removed`, `Changed` |
| A bug fix in the installed package                       | PATCH   | `Fixed`            |
| Tests, tooling, CI, documentation, evidence files        | none    | none               |

The changelog describes released versions only. The steps of a release are in
[RELEASING.md](development/RELEASING.md).
