import subprocess
from pathlib import Path

import pytest

from devpub.core.images import github_raw_base, rewrite_relative_image_paths


@pytest.fixture
def repo(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "remote", "add", "origin",
         "https://github.com/user/repo.git"],
        check=True,
    )
    articles = tmp_path / "articles"
    articles.mkdir()
    return tmp_path, articles / "post.md"


def test_relative_path_becomes_raw_url(repo):
    root, article = repo
    body = "![diagram](./images/diagram.png)"
    out = rewrite_relative_image_paths(body, article)
    assert out == (
        "![diagram](https://raw.githubusercontent.com/user/repo/main/"
        "articles/images/diagram.png)"
    )


def test_parent_dir_path_resolves_to_repo_root(repo):
    root, article = repo
    out = rewrite_relative_image_paths("![x](../assets/a.png)", article)
    assert "/user/repo/main/assets/a.png)" in out


def test_absolute_urls_are_untouched(repo):
    _, article = repo
    body = (
        "![a](https://example.com/a.png) ![b](http://x/b.png) "
        "![c](//cdn/c.png) ![d](data:image/png;base64,AAA) ![e](/root.png)"
    )
    assert rewrite_relative_image_paths(body, article) == body


def test_title_is_preserved(repo):
    _, article = repo
    out = rewrite_relative_image_paths('![a](img.png "Caption")', article)
    assert out == (
        '![a](https://raw.githubusercontent.com/user/repo/main/'
        'articles/img.png "Caption")'
    )


def test_path_escaping_repo_is_left_alone(repo):
    _, article = repo
    body = "![a](../../../etc/x.png)"
    assert rewrite_relative_image_paths(body, article) == body


def test_non_github_remote_returns_body_unchanged(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "remote", "add", "origin",
         "https://gitlab.com/user/repo.git"],
        check=True,
    )
    article = tmp_path / "post.md"
    body = "![a](a.png)"
    assert github_raw_base(article) is None
    assert rewrite_relative_image_paths(body, article) == body


def test_ssh_remote_is_parsed(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "remote", "add", "origin",
         "git@github.com:user/repo.git"],
        check=True,
    )
    out = rewrite_relative_image_paths("![a](a.png)", tmp_path / "post.md")
    assert out == "![a](https://raw.githubusercontent.com/user/repo/main/a.png)"


def test_no_git_repo_returns_body_unchanged(tmp_path):
    body = "![a](a.png)"
    assert rewrite_relative_image_paths(body, tmp_path / "post.md") == body
