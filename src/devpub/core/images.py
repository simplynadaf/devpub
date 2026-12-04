"""Rewrite relative markdown image paths to GitHub raw URLs before pushing."""

import re
import subprocess
from pathlib import Path, PurePosixPath

# Matches ![alt](src) and ![alt](src "title"). Group 2 is the src.
_IMAGE_RE = re.compile(r'(!\[[^\]]*\]\()\s*([^)\s]+)((?:\s+"[^"]*")?\s*\))')

_ABSOLUTE_PREFIXES = ("http://", "https://", "//", "data:", "/")
_REMOTE_RE = re.compile(
    r"github\.com[:/](?P<owner>[^/]+)/(?P<repo>[^/]+?)(?:\.git)?/?$"
)


def _git(args: list[str], cwd: Path) -> str | None:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip()


def github_raw_base(article_path: Path, branch: str = "main") -> tuple[str, Path] | None:
    """Return (raw base URL, repo root) for the repo that contains the article.

    Returns None when the article is not in a git repo or the origin remote
    is not a GitHub URL.
    """
    cwd = article_path.parent if article_path.parent.exists() else Path.cwd()
    root = _git(["rev-parse", "--show-toplevel"], cwd)
    remote = _git(["remote", "get-url", "origin"], cwd)
    if not root or not remote:
        return None
    match = _REMOTE_RE.search(remote)
    if not match:
        return None
    base = (
        f"https://raw.githubusercontent.com/"
        f"{match['owner']}/{match['repo']}/{branch}"
    )
    return base, Path(root)


def rewrite_relative_image_paths(body: str, article_path: Path) -> str:
    """Rewrite relative image paths in markdown to raw.githubusercontent.com URLs.

    Absolute URLs (http, https, protocol-relative, data:, root-relative) are
    left unchanged. If the repo or remote cannot be determined, the body is
    returned unchanged.
    """
    base_info = github_raw_base(article_path)
    if base_info is None:
        return body
    base, repo_root = base_info

    article_dir = article_path.resolve().parent

    def _replace(match: re.Match) -> str:
        src = match.group(2)
        if src.startswith(_ABSOLUTE_PREFIXES):
            return match.group(0)
        resolved = (article_dir / src).resolve()
        try:
            rel = resolved.relative_to(repo_root.resolve())
        except ValueError:
            # Points outside the repo; leave it for the author to fix.
            return match.group(0)
        url = f"{base}/{PurePosixPath(rel).as_posix()}"
        return f"{match.group(1)}{url}{match.group(3)}"

    return _IMAGE_RE.sub(_replace, body)
