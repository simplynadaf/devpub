<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner.svg">
  <img alt="devpub - Write in your editor. Publish to Dev.to. Track what works." src="assets/banner.svg" width="100%">
</picture>

<br><br>

**The Dev.to CLI that uses 98% of the API. Competitors use 20%.**

[![PyPI](https://img.shields.io/pypi/v/devpub.svg)](https://pypi.org/project/devpub/)
[![CI](https://github.com/simplynadaf/devpub/actions/workflows/test.yml/badge.svg)](https://github.com/simplynadaf/devpub/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Status: Beta](https://img.shields.io/badge/status-beta-orange.svg)]()
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/simplynadaf/devpub/pulls)

<br>

[🚀 Getting Started](#-quick-start) | [📖 Commands](#-commands) | [⚙️ Configuration](#%EF%B8%8F-configuration) | [🤝 Contributing](#-contributing)

<br>

[![Watch the Demo](https://img.youtube.com/vi/u8H2BITfYjc/maxresdefault.jpg)](https://youtu.be/u8H2BITfYjc)

📺 **[Watch the full demo on YouTube](https://youtu.be/u8H2BITfYjc)** | 📝 **[Read the article series on Dev.to](https://dev.to/sarvar_04/series/43439)**

</div>

---

devpub is a command-line tool for developers who write on [Dev.to](https://dev.to). Write articles in your favorite editor, version control them with Git, publish with one command, and track analytics, all from the terminal.

It uses 98% of the Dev.to API surface, including endpoints no other tool touches: semantic search, ML-powered content concepts, and full analytics.

## 🆕 What's New

### v0.4.1: image fix (hotfix)

- **Images with relative paths now show up on Dev.to.** Before, `devpub push` sent
  paths such as `![diagram](./images/diagram.png)` as written, and Dev.to could not
  load them. `push` now rewrites them to `raw.githubusercontent.com` links based on
  your `origin` remote. Your local files keep their relative paths.
- Thanks to [@simplynadaf](https://github.com/simplynadaf) for reporting this in
  [#6](https://github.com/simplynadaf/devpub/issues/6).
- Full notes: [v0.4.1 release](https://github.com/simplynadaf/devpub/releases/tag/v0.4.1)
  and [CHANGELOG](CHANGELOG.md).

> Images are rewritten to links on the `main` branch, so commit and push your image
> files before you publish. Markdown `![alt](src)` images are covered. HTML `<img>`
> tags are not changed yet.

### v0.4.0: article comments

- `devpub comments <article_id>` shows threaded comments for one of your articles
  in the terminal. Use `--page` and `--limit` to page through them.

## 🏆 Why devpub?

Existing Dev.to tools are either abandoned, broken, or only cover basic publishing. devpub is different:

| Feature | devpub | devto-cli | slinkity | dev-to-git |
|---------|--------|-----------|----------|------------|
| Publish from CLI | ✅ | ✅ | ❌ | ❌ |
| Pull articles to local | ✅ | ❌ | ❌ | ✅ |
| Terminal analytics | ✅ | ❌ | ❌ | ❌ |
| Semantic search | ✅ | ❌ | ❌ | ❌ |
| Trend discovery | ✅ | ❌ | ❌ | ❌ |
| Article validation | ✅ | ❌ | ❌ | ❌ |
| Rate limiting | ✅ | ❌ | N/A | ❌ |
| Actively maintained | ✅ | ❌ (2y stale) | ❌ | ❌ (3y stale) |

## 📦 Installation

```bash
pip install devpub
```

**From source:**

```bash
git clone https://github.com/simplynadaf/devpub.git
cd devpub
pip install -e .
```

**Requirements:** Python 3.10 or higher.

## 🚀 Quick Start

```bash
# 1. Set your API key (get it at https://dev.to/settings/extensions)
export DEVPUB_API_KEY=your_key_here

# 2. Initialize a project
devpub init

# 3. Create your first article
devpub new "My Article Title"

# 4. Edit the article in your editor, then publish
devpub push -f articles/my-article-title.md

# 5. Check how it's performing
devpub stats
```

## 📖 Commands

### ✍️ Writing

| Command | Description |
|---------|-------------|
| `devpub init` | Initialize a devpub project (creates `.devpub/` config and `articles/` directory) |
| `devpub new "Title"` | Create a new article from a template |
| `devpub new "Title" -t tutorial` | Use a specific template (default, til, tutorial, comparison, experience) |
| `devpub validate` | Check articles for issues before publishing |
| `devpub validate -f path.md` | Validate a specific file |

### 🚀 Publishing

| Command | Description |
|---------|-------------|
| `devpub push -f article.md` | Publish or update a specific article |
| `devpub push --all` | Push all articles in your project |
| `devpub push --dry-run` | Preview what would be published |
| `devpub pull` | Download your published articles from Dev.to |
| `devpub pull --all` | Include drafts |
| `devpub status` | Show sync state (local vs Dev.to) |
| `devpub upload cover.png` | Upload images and get their Dev.to URLs |
| `devpub upload *.png --markdown` | Print ready-to-paste Markdown image tags |

### 📊 Analytics

| Command | Description |
|---------|-------------|
| `devpub stats` | Lifetime totals (views, reactions, comments, followers) |
| `devpub stats --referrers` | Traffic sources |
| `devpub stats --followers` | Follower engagement |
| `devpub dashboard` | Complete analytics with top articles table |

### 🔍 Discovery

| Command | Description |
|---------|-------------|
| `devpub trends` | Trending topics on Dev.to right now |
| `devpub search "query"` | Keyword search for articles |
| `devpub search "query" --semantic` | AI-powered search by meaning (not just keywords) |
| `devpub comments <article_id>` | Read the threaded comments on an article (read-only) |

### 🔧 Utilities

| Command | Description |
|---------|-------------|
| `devpub whoami` | Show your Dev.to profile |
| `devpub doctor` | Check API connectivity and config |
| `devpub --version` | Show version |

## ⚙️ Configuration

devpub looks for your API key in this order:

1. Environment variable: `DEVPUB_API_KEY` or `DEVTO_API_KEY`
2. Project-level: `.devpub/.env`
3. Global: `~/.devpub/.env`

🔑 Get your API key at: https://dev.to/settings/extensions

### 🖼️ Image uploads

`devpub upload` is the one command your API key cannot power: the Forem API V1 has
no image endpoint, so devpub posts to the same session-authenticated endpoint the
web editor uses. That needs two extra values:

```bash
DEVPUB_SESSION_COOKIE=...   # the _Devto_Forem_Session cookie
DEVPUB_CSRF_TOKEN=...       # content of <meta name="csrf-token">
```

Both are visible in DevTools on https://dev.to/new while logged in. Run
`devpub upload` once without them and it prints where to click.

> ⚠️ These are login credentials, not a scoped key. Keep them in `.devpub/.env`
> (gitignored by `devpub init`) and expect to re-copy them when they expire --
> uploads start failing with a 401 or 403 when they do.

### 📁 Project Structure

After `devpub init`, your project looks like:

```
my-blog/
  .devpub/
    .env          # Your API key (gitignored)
    config.yml    # Project settings
  articles/
    my-post.md   # Your articles with frontmatter
```

### 📝 Article Frontmatter

```yaml
---
title: "Your Article Title"
published: false
description: "Brief description for SEO"
tags: python, tutorial, beginners
cover_image: https://example.com/image.png
series: "My Series Name"
canonical_url: https://myblog.com/original-post
---

Your article content in Markdown...
```

## 🧪 Project Status

**devpub is in beta.** Core functionality works and is tested against the live Dev.to API, but:

- ⚠️ The API surface is large and some edge cases may not be handled
- ⚠️ Error messages could be more specific in some situations
- ⚠️ Performance for accounts with 500+ articles could be improved

We follow [semantic versioning](https://semver.org/). Until v1.0, minor versions may include breaking changes (documented in CHANGELOG.md).

## 🤝 Contributing

We welcome contributions of all kinds! See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

**Quick version:**

```bash
git clone https://github.com/simplynadaf/devpub.git
cd devpub
pip install -e ".[dev]"
pytest
```

### Ways to contribute

- 🐛 **Report bugs** -- open an [issue](https://github.com/simplynadaf/devpub/issues/new?template=bug_report.md)
- 💡 **Request features** -- open an [issue](https://github.com/simplynadaf/devpub/issues/new?template=feature_request.md)
- 🔧 **Fix bugs** -- check [good first issues](https://github.com/simplynadaf/devpub/labels/good%20first%20issue)
- 📝 **Improve docs** -- README, docstrings, examples
- ✅ **Add tests** -- especially for edge cases

### Before submitting a PR

1. Fork the repo and create a branch
2. Make your changes
3. Run `pytest` and `ruff check src/ tests/`
4. Open a PR with a clear description

## 🔒 Security

If you discover a security vulnerability, please report it responsibly. See [SECURITY.md](SECURITY.md) for details. Do not open a public issue for security vulnerabilities.

## 📄 License

[MIT](LICENSE) -- use it however you want.

## 🙏 Acknowledgments

- Built on the [Forem API](https://developers.forem.com/api/v1) that powers Dev.to
- CLI powered by [Click](https://click.palletsprojects.com/)
- Terminal output by [Rich](https://github.com/Textualize/rich)
- HTTP by [httpx](https://www.python-httpx.org/)

---

<div align="center">

Made with ❤️ by [Sarvar Nadaf](https://sarvarnadaf.com)

⭐ If devpub saves you time, consider giving it a star!

</div>
