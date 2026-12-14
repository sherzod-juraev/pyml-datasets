# Security Policy

## Supported versions

Only the latest release of pyml-datasets gets security fixes.

## Reporting a vulnerability

> [!WARNING]
> A security problem must **not** be reported in a public issue.

It is reported through the private reporting of GitHub:
[report a vulnerability](https://github.com/sherzod-juraev/pyml-datasets/security/advisories/new).
The same form is reached from the security tab of the repository with **Report a vulnerability**.
A report should describe the problem, the affected version and, if possible, how to reproduce it.

pyml-datasets is a personal project with one maintainer, so an answer may take time, but every
report is read and answered.

## What is and is not a security issue

The data files are read with NumPy's `allow_pickle=False`, so loading a dataset never runs
code from the file. A report is welcome if a data file, its hash or the build and release
process can be used to put wrong or harmful content in front of users.

Like NumPy, this library is not meant to be exposed directly to untrusted users: a person who can
already run Python code in the process does not need a vulnerability here. Such cases are reported
as regular bugs.
