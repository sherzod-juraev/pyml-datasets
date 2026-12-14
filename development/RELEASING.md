# Releasing

A release is a pull request that carries the version bump, so there is no separate release
branch. A change that does not bump the version (see
[Commits and versions](../CONTRIBUTING.md#commits-and-versions)) is merged without a release.

1. Run `uv run --locked --only-group nox nox` on the branch, and make sure the CI is green. Run
   `uv run -m scripts legal` and read its warnings, for example about a license that was checked
   more than a year ago. Check that `uv lock --check` passes.

2. Bump `__version__` in `pyml_datasets/__init__.py`.

3. Add the entry of the version to `docs/source/changelog.rst`.

4. Open a pull request into `main`, check that the CI is green, merge it and delete the branch.

5. Update the local `main`, then create and push the signed tag:

   ```bash
   git switch main
   git pull
   git tag -s vX.Y.Z -m "pyml-datasets X.Y.Z"
   git push origin vX.Y.Z
   ```

6. Create the GitHub release of the tag, see [Release notes](#release-notes).

7. Check that the Read the Docs build is green.

## Changelog

`docs/source/changelog.rst` has one section for every released version, the newest first. A
change without a release has no entry.

- The headings are `Added`, `Changed`, `Removed` and `Fixed`, only those that have entries.
- One bullet says one change, written for the user of the package and not as a commit message.
- A breaking change is marked as **breaking**.
- The sections of past releases are not edited, except for typos.

## Release notes

- **Title:** `pyml-datasets X.Y.Z`.
- **Text:** the headings and the bullets of the changelog section, in Markdown.
- A release with a new dataset ends with the line "The package now has N datasets: X
  classification and Y regression."

> [!NOTE]
> pyml-datasets is not published on PyPI, so the release notes have no `pip install` line.
