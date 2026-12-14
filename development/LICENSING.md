# Licensing and admission of datasets

> [!IMPORTANT]
> This is the strictest rule of the project. A dataset whose license is missing or unclear is not
> bundled, however well known it is.

## Admission policy

A dataset is bundled **only if** its source explicitly states one of:

- **CC0 1.0** (`CC0-1.0`), or
- **CC BY 4.0** (`CC-BY-4.0`).

Not accepted, however famous the dataset is:

- no license stated, or a license that cannot be found,
- non-commercial (NC), share-alike (SA), no-derivatives (ND), GPL-style licenses,
- "free for educational/research use" and similar statements: they are not licenses,
- an unclear origin: a copy on a forum, a competition, a book CD, a blog,
- a dataset that is a copy of a bigger one whose license is unknown.

Rules for a dataset that is accepted:

1. **Read the license at the original source** (not a mirror, not a library that bundles it),
   and write down in `legal/evidence/<name>.md`: the license, the address of the page,
   the date, who checked it and an archived copy of the page. The `Archive` is a Wayback
   Machine link to that same page. The maintainer opens the archived copy, reads the page
   in a browser and writes a name and the date in `Maintainer check`, for example
   `Sherzod, 2026-10-20`. `Checked by` says who read the page and how, and who wrote the
   file. The legal check fails while either of them is missing or `pending`.
   **Write every date in UTC, not in the local time of the computer.** The Wayback Machine, GitHub
   and the legal check all use UTC, and the day in UTC can be a day behind the local one: at
   01:00 in Tashkent (UTC+5) it is still the previous day in UTC. The number in an `Archive`
   link (`web/20261022201245/...` is 2026-10-22 20:12:45 UTC) shows the UTC day of the copy,
   so the date of `Maintainer check` is that day or a later one, never an earlier one. `Checked`
   and `verified_on` are written in UTC as well. The legal check rejects a `Maintainer check`
   that is dated before its archived copy or is still in the future in UTC.
2. **Credit and changes.** CC BY requires credit and a statement of changes. `creators`,
   `citation` and `changes` in `INFO` are that statement, and they end up in the notice, the
   docs and the data file. Cite the way the source asks, and list *every* change, also the
   boring ones (dtype, label shift, dropped column, categorical coding).
3. **Do not hide where the bytes came from.** `obtained_from` names the exact file or the
   library the recipe reads. If it is a copy in a library (for example scikit-learn), say so;
   the license is still the one of the original source.
4. **Do not change the data to fit.** Missing values stay as `NaN`, repeated rows stay.
   Values that the source does not document stay as they are, describe them in `notes`.
5. **Check for extra terms.** Some CC0/CC BY data packages add a request on top (a data use
   policy, a citation request). Put it in `notes`.

## Takedown and removal

If a license changes, or somebody reports that it is wrong, the dataset is removed from the next
version immediately and the history is cleaned if asked. Contact: <juraevsherzod9943@gmail.com>.

To remove a dataset:

1. Delete its module, recipe, data file, expected facts, documentation page and evidence file.
2. Run `uv run -m scripts gen`.
3. Release the removal: bump the version and add a `Removed` entry to the changelog, see
   [RELEASING.md](RELEASING.md).

> [!WARNING]
> If the reason is legal, deleting the files is not enough, because they stay in the history. Purge
> them with `git filter-repo --invert-paths --path pyml_datasets/data/NAME.npz ...` and replace the
> affected tags and releases.
