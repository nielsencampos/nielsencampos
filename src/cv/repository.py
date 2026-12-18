"""Where the repository lives on GitHub, for the links to its releases. Never written in the
repository: GitHub Actions says it (GITHUB_REPOSITORY), and on a computer it comes from the origin
remote, so a resume made from the template needs no change. site/settings.mjs does the same."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path

# What a template with no remote links to, as site/settings.mjs does.
PLACEHOLDER = "owner/repository"
_SLUG = re.compile(r"([^/:]+/[^/]+?)(?:\.git)?/?\s*$")


def slug(where: Path) -> str:
    """owner/repository, from GITHUB_REPOSITORY or the origin remote of the repository at where."""
    if found := os.environ.get("GITHUB_REPOSITORY"):
        return found
    try:
        url = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            cwd=where,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return PLACEHOLDER
    match = _SLUG.search(url)
    return match.group(1) if match else PLACEHOLDER


def latest_download(repository: str, asset: str) -> str:
    """An asset of the latest release: GitHub redirects this to the newest version of it."""
    return f"https://github.com/{repository}/releases/latest/download/{asset}"


def home(repository: str) -> str:
    """The repository on GitHub."""
    return f"https://github.com/{repository}"


def pages(repository: str) -> str:
    """Its GitHub Pages site, as site/settings.mjs builds it: a project site at
    owner.github.io/repository/, or the user site when the repository is owner.github.io."""
    owner, name = repository.split("/", 1)
    host = f"{owner.lower()}.github.io"
    return f"https://{host}/" if name.lower() == host else f"https://{host}/{name}/"


def blob(repository: str, path: str) -> str:
    """A file of the repository on GitHub, on its default branch (HEAD), whatever it is named."""
    return f"https://github.com/{repository}/blob/HEAD/{path}"
