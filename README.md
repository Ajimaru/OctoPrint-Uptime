<!-- markdownlint-disable MD033 MD041 -->
<p align="center">
  <img src="octoprint_uptime/static/img/uptime.svg" alt="OctoPrint‑Uptime icon" width="96" />
</p>
<h1 align="center">OctoPrint‑Uptime</h1>
<!-- markdownlint-enable MD033 MD041 -->

[![License](https://img.shields.io/github/license/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=gnu&logoColor=white)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9--3.15-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org)
[![OctoPrint](https://img.shields.io/badge/OctoPrint-1.10.0%2B-blue?style=flat-square&logo=octoprint&logoColor=white)](https://octoprint.org)
[![Release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-Uptime?sort=semver&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases/latest)
[![Pre-release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-Uptime?include_prereleases&sort=semver&label=pre-release&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Downloads](https://img.shields.io/github/downloads/Ajimaru/OctoPrint-Uptime/total?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Made with Love](https://img.shields.io/badge/made_with-%E2%9D%A4%EF%B8%8F-ff69b4?style=flat-square)](https://github.com/Ajimaru/OctoPrint-Uptime)

**Shows how long your OctoPrint host and the OctoPrint process have been running, right in the navbar.**\
**A small JSON API makes the same values available to scripts and other tools.**

<!-- markdownlint-disable MD033 -->
<p align="center">
  <img src="assets/img/navbar.png" width="446" alt="Uptime in the OctoPrint navbar">
  <br>
  <em>Navbar – system and OctoPrint uptime at a glance</em>
</p>

<br>

<p align="center">
  <img src="assets/img/settings.png" width="560" alt="Uptime settings">
  <br>
  <em>Settings – choose what to show, the format and the polling interval</em>
</p>

<!-- markdownlint-enable MD033 -->

## Highlights

- 🖥️ **Two uptimes** – host system and OctoPrint process, side by side or in turn
- 🕒 **Start times on hover** – the tooltip shows when the host and OctoPrint started
- 🔤 **Display formats** – full, days/hours/minutes, days/hours or days only
- 🪶 **Icon-only mode** – saves navbar space, uptimes stay in the tooltip
- 🔌 **JSON API** – `/api/plugin/octoprint_uptime` for scripts and integrations

## About this project

> [!NOTE]
> I built this plugin for my own printer setup with the help
> of AI, and if it helps others, even better. I have tested it to the best of my
> knowledge and ability; every change runs through an automated test suite, CI and security
> scanning (CodeQL, secret scanning). Disclosed here per the OctoPrint plugin
> guidelines. Issues and discussions are welcome.

## Installation

In OctoPrint, open **Settings → Plugin Manager → Get More…**, paste this URL
under **… from URL**, click **Install** and restart OctoPrint:

```text
https://github.com/Ajimaru/OctoPrint-Uptime/releases/latest/download/OctoPrint-Uptime-latest.zip
```

The link always installs the newest stable release; updates then arrive through
OctoPrint's Software Update. Pre-releases and older versions are on the
[releases page](https://github.com/Ajimaru/OctoPrint-Uptime/releases).

## Documentation

Configuration, usage and development notes live in the **[wiki](https://github.com/Ajimaru/OctoPrint-Uptime/wiki)**:

- [Configuration](https://github.com/Ajimaru/OctoPrint-Uptime/wiki/Configuration) – every setting, display formats and combinations
- [User Guide](https://github.com/Ajimaru/OctoPrint-Uptime/wiki/User-Guide) – where the values come from and FAQ
- [Development Guide](https://github.com/Ajimaru/OctoPrint-Uptime/wiki/Development-Guide) – setup, architecture, API and code reference

## Code of Conduct

This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).

## License

AGPL-3.0-or-later – see [LICENSE](LICENSE).

## Support

- 🐛 [Issues](https://github.com/Ajimaru/OctoPrint-Uptime/issues) – bug reports and feature requests
- 💬 [Discussions](https://github.com/Ajimaru/OctoPrint-Uptime/discussions) – questions, ideas and show-and-tell

## 100% Badge Coverage

Every status and quality badge of this project, grouped by topic.

<!-- markdownlint-disable MD033 -->
<details>
<summary>Show all badges</summary>

### 🏗️ Build & Test

[![CI](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/ci.yml?branch=main&style=flat-square&label=CI&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/ci.yml?query=branch%3Amain)
[![CodeQL](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/codeql.yml?branch=main&style=flat-square&label=CodeQL&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/codeql.yml?query=branch%3Amain)
[![Release](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/release.yaml?style=flat-square&label=release&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/release.yaml)
[![Wiki sync](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/wiki-sync.yml?branch=main&style=flat-square&label=wiki&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/wiki-sync.yml?query=branch%3Amain)

### 🧪 Code Quality

[![Code style: Ruff](https://img.shields.io/badge/code%20style-ruff-261230?style=flat-square&logo=ruff&logoColor=D7FF64)](https://github.com/astral-sh/ruff)
[![Imports: isort](https://img.shields.io/badge/%20imports-isort-%231674b1?style=flat-square&labelColor=ef8336&logo=python&logoColor=white)](https://pycqa.github.io/isort/)
[![Code style: prettier](https://img.shields.io/badge/code_style-prettier-ff69b4?style=flat-square&logo=prettier&logoColor=white)](https://github.com/prettier/prettier)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?style=flat-square&logo=pre-commit&logoColor=white)](https://pre-commit.com/)
[![Codacy](https://img.shields.io/codacy/grade/1b946ed41ef2479fa1eb254e6eea9fb0/main?style=flat-square&logo=codacy&logoColor=white)](https://app.codacy.com/gh/Ajimaru/OctoPrint-Uptime/dashboard?branch=main)
[![Coverage](https://img.shields.io/codecov/c/github/Ajimaru/OctoPrint-Uptime/main?style=flat-square&logo=codecov&logoColor=white)](https://app.codecov.io/gh/Ajimaru/OctoPrint-Uptime/tree/main)

### 🔄 Release

[![Versioning: PEP 440](https://img.shields.io/badge/versioning-PEP%20440-blue?style=flat-square&logo=python&logoColor=white)](https://peps.python.org/pep-0440/)
[![Release date](https://img.shields.io/github/release-date/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Maintenance](https://img.shields.io/maintenance/yes/2026?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/graphs/commit-activity)

### 📊 Activity

[![Open issues](https://img.shields.io/github/issues/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/issues?q=is%3Aissue%20state%3Aopen)
[![Closed issues](https://img.shields.io/github/issues-closed-raw/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/issues?q=is%3Aissue%20state%3Aclosed)
[![Open PRs](https://img.shields.io/github/issues-pr/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/pulls?q=is%3Apr%20is%3Aopen)
[![Closed PRs](https://img.shields.io/github/issues-pr-closed/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/pulls?q=is%3Apr%20is%3Aclosed)
[![Last commit](https://img.shields.io/github/last-commit/Ajimaru/OctoPrint-Uptime/main?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/commits/main)
[![Commit activity](https://img.shields.io/github/commit-activity/y/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/graphs/commit-activity)
[![Contributors](https://img.shields.io/github/contributors/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/graphs/contributors)

### 🧾 Metadata

![Code size](https://img.shields.io/github/languages/code-size/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)
[![Security policy](https://img.shields.io/badge/security-policy-blue?style=flat-square&logo=github&logoColor=white)](SECURITY.md)
![Languages](https://img.shields.io/github/languages/count/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)
![Top language](https://img.shields.io/github/languages/top/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)

</details>
<!-- markdownlint-enable MD033 -->

---

![Stars](https://img.shields.io/github/stars/Ajimaru/OctoPrint-Uptime?style=social&logo=github)
![Forks](https://img.shields.io/github/forks/Ajimaru/OctoPrint-Uptime?style=social&logo=github)
![Watchers](https://img.shields.io/github/watchers/Ajimaru/OctoPrint-Uptime?style=social&logo=github)

**Like this plugin?** ⭐ Star the repo and share it with the OctoPrint community!
