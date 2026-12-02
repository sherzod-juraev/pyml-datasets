"""Configuration file for the Sphinx documentation builder."""

import inspect
import os
import subprocess
import sys
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import pyml_datasets

# --- Project Metadata --- #
# The name, the authors and the URLs of the repository and of the docs are written in
# pyproject.toml only. It is read here at every build, so the docs never show a value from an old
# install. The version is the exception: pyproject.toml takes it from pyml_datasets.__version__
# (``dynamic``), so it is read from the package.
_PYPROJECT = tomllib.loads(
    (Path(__file__).parents[2] / "pyproject.toml").read_text(encoding="utf-8")
)["project"]
_REPOSITORY_URL = _PYPROJECT["urls"]["Repository"]
_DOCUMENTATION_URL = _PYPROJECT["urls"]["Documentation"]

# --- Project Configurations --- #
project = _PYPROJECT["name"]
author = ", ".join(person["name"] for person in _PYPROJECT["authors"])
release = pyml_datasets.__version__
version = release
year = 2026
current_year = datetime.now(UTC).year
year_str = str(year) if current_year == year else f"{year}-{current_year}"
copyright = f"{year_str}, {author}"
source_suffix = {
    ".rst": "restructuredtext",
}

# --- RST Substitutions --- #
_HOME_DESCRIPTION = (
    "Classic tabular datasets in NPZ format for pyml — a machine learning library"
    " built from scratch"
)

rst_prolog = f"""
.. |home_description| replace:: {_HOME_DESCRIPTION}
"""


# --- Canonical URL --- #
_READTHEDOCS_CANONICAL_URL = os.environ.get("READTHEDOCS_CANONICAL_URL")
# A local build uses the latest version of the site, at the address of pyproject.toml.
_CANONICAL_URL = _READTHEDOCS_CANONICAL_URL or f"{_DOCUMENTATION_URL.rstrip('/')}/en/latest/"

# --- Program output --- #
# The command-output directive runs the commands of the docs and prints what they write, so the
# examples can never drift from the real output. The commands inherit this environment, which
# makes the output the same on every machine: the scripts of this Python are found first, the
# lines are 80 characters wide, there are no colors (a CI that sets FORCE_COLOR would put escape
# codes into the page) and the text is UTF-8 (a Windows pipe would draw the boxes with ASCII).
os.environ["PATH"] = os.pathsep.join([str(Path(sys.executable).parent), os.environ["PATH"]])
os.environ["COLUMNS"] = "80"
os.environ["NO_COLOR"] = "1"
os.environ.pop("FORCE_COLOR", None)
os.environ["PYTHONUTF8"] = "1"

# --- Extensions --- #
sys.path.insert(0, str(Path(__file__).parent / "_ext"))

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.intersphinx",
    "sphinx.ext.napoleon",
    "sphinx.ext.linkcode",
    "sphinx.ext.doctest",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "sphinx_design",
    "notfound.extension",
    "sphinxext.opengraph",
    "sphinx_sitemap",
    "sphinxcontrib.programoutput",
    "hide_empty_sidebar",
]

# --- Autodoc --- #
autodoc_default_options = {
    "member-order": "bysource",
    "undoc-members": False,
    "private-members": False,
    "autosummary": True,
}
autodoc_typehints_format = "short"
autosummary_generate = False

# --- Napoleon --- #
napoleon_numpy_docstring = True
napoleon_google_docstring = False
napoleon_include_init_with_doc = False
napoleon_use_rtype = False
napoleon_use_ivar = False
napoleon_custom_sections = [
    ("Attributes", "params_style"),
]

# --- Code Syntax & Styling --- #
toc_object_entries_show_parents = "hide"
pygments_style = "friendly"
default_role = "literal"
add_module_names = False

# --- Sphinx Autodoc Typehints --- #
typehints_fully_qualified = False
typehints_use_signature = True
typehints_use_signature_return = True
typehints_defaults = "comma"

# --- Source Code Links --- #
# The [source] link of an API page points to the file on GitHub, at the lines of the function or
# the class, and not to a copy of the code inside the site. Adapted from NumPy's
# doc/source/conf.py (BSD 3-Clause). Changed here:
# - A link always points to a commit and never to a version tag. NumPy pins only its development
#   docs to a commit and links a release to the tag of its version.
# - NumPy links its C extension types to C source files. There is no such code here.
# - NumPy's workaround for its `set_module` decorator is left out, pyml_datasets has no such
#   decorator.
# - An object counts as re-exported unless its module is pyml_datasets or inside it, and an object
#   without a module gets no link. NumPy tests only the start of the name.
# - A failed lookup is caught by the specific exception, not by `Exception`.
# - The URL of the repository is _REPOSITORY_URL, read from pyproject.toml at the top of this file.


def _source_ref() -> str:
    """Return the commit that the [source] links point to.

    Read the Docs gives the commit of the build. A local build asks git. The line numbers in the
    links stay valid because a commit never changes, unlike `main` or the tag of an old release.
    The last resort is `main`.
    """
    ref = os.environ.get("READTHEDOCS_GIT_COMMIT_HASH")
    if ref:
        return ref
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=Path(__file__).parent, text=True
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "main"


# Computed once, not for every object of the API.
_SOURCE_REF = _source_ref()


def linkcode_resolve(domain: str, info: dict[str, str]) -> str | None:
    """Return the GitHub URL of the Python object that `info` names, or None for no link."""
    if domain != "py":
        return None

    obj = sys.modules.get(info["module"])
    for part in info["fullname"].split("."):
        obj = getattr(obj, part, None)
    if obj is None:
        return None

    # A decorated function would resolve to the source of the decorator.
    obj = inspect.unwrap(obj)

    # An object that pyml_datasets re-exports from another library has no source in this
    # repository.
    module = inspect.getmodule(obj)
    if module is None or not (
        module.__name__ == "pyml_datasets" or module.__name__.startswith("pyml_datasets.")
    ):
        return None

    try:
        path = inspect.getsourcefile(obj)
        lines, start = inspect.getsourcelines(obj)
    except (TypeError, OSError):
        return None
    if path is None:
        return None

    relative = os.path.relpath(path, start=Path(pyml_datasets.__file__).parent).replace(os.sep, "/")
    return (
        f"{_REPOSITORY_URL}/blob/{_SOURCE_REF}/pyml_datasets/{relative}"
        f"#L{start}-L{start + len(lines) - 1}"
    )


# --- Intersphinx --- #
intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
}

# --- Design --- #
# Every card uses the card-header and card-footer directives, so the deprecated
# ^^^ and +++ separators are not scanned for.
sd_card_legacy_separators = False

# --- CopyButton --- #
copybutton_prompt_text = r">>> |\$ "
copybutton_prompt_is_regexp = True
copybutton_only_copy_prompt_lines = True
# The output of a command has blank lines, for example above the caption of a table. They are not
# part of the command, so they must not be copied after it.
copybutton_copy_empty_lines = False

# --- OpenGraph --- #
ogp_site_url = _CANONICAL_URL
ogp_image = "_static/og-image.png"
ogp_description_length = 200
ogp_type = "website"
ogp_custom_meta_tags = [
    '<meta property="og:image:width" content="1200" />',
    '<meta property="og:image:height" content="630" />',
]

# --- Sphinx Sitemap --- #
html_baseurl = _CANONICAL_URL
sitemap_url_scheme = "{link}"
sitemap_excludes = [
    "search.html",
    "genindex.html",
]

# --- Sphinx Linkcheck --- #
linkcheck_allowed_redirects = {
    r"https://doi\.org/.*": r".*",
}
linkcheck_ignore = [
    # The address that the UCI page of the superconductivity dataset gives for the original
    # data. The host no longer resolves, but the text quotes the UCI page as it is.
    r"http://supercon\.nims\.go\.jp/index_en\.html",
]

# --- Options For Html Output --- #
templates_path = [
    "_templates",
]
html_extra_path = [
    "_extra",
]
exclude_patterns = []

# --- Theme & Branding --- #
html_theme = "pydata_sphinx_theme"
html_title = "pyml-datasets"
html_context = {
    "default_mode": "light",
}
html_domain_indices = False
html_last_updated_fmt = "%b %d, %Y"
html_copy_source = False

# --- Theme Customizations --- #
html_theme_options = {
    "logo": {
        "image_light": "../../assets/branding/logo.svg",
        "image_dark": "../../assets/branding/logo-dark.svg",
        "text": "",
    },
    "github_url": _REPOSITORY_URL,
    "show_prev_next": True,
    "navigation_with_keys": True,
    "collapse_navigation": True,
    "show_nav_level": False,
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
}

# --- CSS Files --- #
html_static_path = [
    "_static",
    # The logos and the social preview image live in assets/branding, which the README
    # also uses. Sphinx copies the files of this folder to _static.
    "../../assets/branding",
]
html_css_files = [
    "css/header.css",
    "css/cards.css",
    "css/left_sidebar.css",
    "css/right_sidebar.css",
    "css/breadcrumb.css",
    "css/footer_nav.css",
    "css/code_blocks.css",
    "css/fonts.css",
    "css/tabs.css",
]
