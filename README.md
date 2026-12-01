<!-- markdownlint-disable MD041 MD033 -->
<p align="center">
  <img src="octoprint_uptime/static/img/uptime.svg" alt="OctoPrint Uptime Logo" width="96" />
</p>
<h1 align="center">OctoPrint‑Uptime</h1>
<!-- markdownlint-enable MD041 MD033 -->

[![License](https://img.shields.io/github/license/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=gnu&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![OctoPrint](https://img.shields.io/badge/OctoPrint-1.10.0%2B-blue?style=flat-square&logo=octoprint&logoColor=white)](https://octoprint.org)
[![Latest Release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-Uptime?sort=semver&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Ajimaru/OctoPrint-Uptime/total?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Made with Love](https://img.shields.io/badge/made_with-❤️-ff69b4?style=flat-square)](https://github.com/Ajimaru/OctoPrint-Uptime)

### Effortlessly track your OctoPrint server's uptime, right from your navbar

[![47% Vibe_Coded](https://img.shields.io/badge/47%25-Vibe_Coded-ff69b4?style=flat-square&logo=githubcopilot&logoColor=white)](https://github.com/ai-ecoverse/vibe-coded-badge-action)

> [!NOTE]
> **About this project.** I built this for my own printer setup with AI, and if
> it helps others, even better. I have tested it to the best of my knowledge and
> ability, and every change is backed by an automated test suite, CI, and
> security scans (Bandit, CodeQL). Disclosed here per the OctoPrint plugin guidelines.
> Issues and PRs are welcome.

<!-- markdownlint-disable MD033-->
<strong>
  Lightweight OctoPrint plugin that displays both host system and OctoPrint process uptime in the navbar and exposes a small JSON API for tooling and integrations.<br />
</strong>
<br />
<img src="assets/img/uptime_navbar.png" alt="OctoPrint Uptime Navbar" width="666" />
<!-- markdownlint-enable MD033-->

## Highlights

- 🖥️ Navbar widget displaying system and OctoPrint uptime with configurable formats (full / dhm / dh / d / short)
- 🔒 Small read‑only API at `/api/plugin/octoprint_uptime` (OctoPrint auth enforced)
- ⚙️ Configurable polling interval and optional compact toggle mode
- 📚 Developer documentation at [ajimaru.github.io/OctoPrint-Uptime](https://ajimaru.github.io/OctoPrint-Uptime/) (architecture, API reference, contributing)

## Installation

### Via Plugin Manager (Recommended)

1. Open OctoPrint web interface
2. Navigate to **Settings** → **Plugin Manager**
3. Click **Get More...**
4. Click **Install from URL** and enter: `https://github.com/Ajimaru/OctoPrint-Uptime/releases/latest/download/OctoPrint-Uptime-latest.zip`

5. Click **Install**
6. Restart OctoPrint

### Manual Installation

<!-- markdownlint-disable MD033 -->
<details>
<summary>Manual pip install</summary>

`pip install https://github.com/Ajimaru/OctoPrint-Uptime/releases/latest/download/OctoPrint-Uptime-latest.zip`

The `releases/latest` URL always points to the newest stable release.

</details>
<!-- markdownlint-enable MD033 -->

## How It Works

The navbar widget polls the plugin API and displays both system and OctoPrint process uptime as formatted strings. The tooltip shows the calculated start datetimes for each enabled uptime type (localized).

### Note about uptime retrieval

The plugin determines system uptime from `/proc/uptime` on Linux, falling back to the Python library `psutil` (boot time). OctoPrint process uptime is determined from `/proc/self/stat` on Linux, falling back to the process creation time reported by `psutil`. `psutil` is installed automatically as a dependency.

The packaged dependency range is `psutil>=5.9.8,<8`, which keeps installs compatible with OctoPrint 1.10.x and newer OctoPrint versions.

If system uptime cannot be determined, the plugin API returns `uptime_available: false` along with a human‑readable `uptime_note`.

## Configuration

Configure the plugin in **Settings** → **OctoPrint Uptime**:

<!-- markdownlint-disable MD033 -->
<img src="assets/img/uptime_settings.png" alt="OctoPrint Uptime Settings" width="666" />
<br />
<details>
<summary>Settings Defaults</summary>

- `show_system_uptime`: `true` - Show system uptime in the OctoPrint navbar
- `show_octoprint_uptime`: `true` - Show OctoPrint uptime in the navbar
- `icon_only`: `false` - Show only the uptime icon in the navbar to save space (uptimes stay visible in the tooltip)
- `compact_display`: `false` - Toggle between system and OctoPrint uptime in the navbar
- `compact_toggle_interval_seconds`: `5` - Interval for toggling between system and OctoPrint uptime in seconds (validated and clamped between 5-60s)
- `display_format`: `full` - Display format for uptime (options: `full`, `dhm`, `dh`, `d`, `short`; `short` is a legacy alias that renders like `dh`)
- `poll_interval_seconds`: `5` - Polling interval in seconds (validated and clamped between 1-120s)
- `debug`: `false` - Enable debug logging for troubleshooting
- `debug_throttle_seconds`: `60` - Throttle debug logs to reduce log spam (validated and clamped between 1-120s)

</details>
<!-- markdownlint-enable MD033 -->

## FAQ

**Q: The uptime in the navbar is not updating. What can I do?**
A: Ensure that the `Polling interval` setting is set to a reasonable value (default is 5 seconds). Check the browser console for any errors related to the plugin API. Also, verify that the plugin is enabled in the OctoPrint settings.

**Q: How can I change the display format of the uptime?**
A: You can change the display format in the plugin settings under `Display format`. Options include
`full`, `dhm`, `dh`, `d`, and `short`.

**Q: How do I access the uptime API?**
A: The uptime API is available at `/api/plugin/octoprint_uptime`. You need to include your OctoPrint API key in the request headers for authentication.
Quick curl example:

```bash
curl -s -H "X-Api-Key: $API_KEY" http://localhost:5000/api/plugin/octoprint_uptime | jq
```

Example response:

```json
{
  "seconds": 93784.0,
  "uptime": "1d 2h 3m 4s",
  "uptime_dhm": "1d 2h 3m",
  "uptime_dh": "1d 2h",
  "uptime_d": "1d",
  "octoprint_seconds": 3665.0,
  "octoprint_uptime": "1h 1m 5s",
  "octoprint_uptime_dhm": "1h 1m",
  "octoprint_uptime_dh": "1h",
  "octoprint_uptime_d": "0d",
  "display_format": "full",
  "poll_interval_seconds": 5,
  "uptime_available": true
}
```

When uptime cannot be determined, `uptime_available` is `false` and an additional localized `uptime_note` explains why.

**Q: Which OSes are supported?**
A: Linux is tested and supported. Other OSes may work but are not officially supported. See details in [How It Works](#note-about-uptime-retrieval).

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines and instructions.

Please also follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## License

AGPLv3 - See [LICENSE](LICENSE) for details.

## Support

- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/Ajimaru/OctoPrint-Uptime/issues)
- 💬 **Discussion**: [GitHub Discussions](https://github.com/Ajimaru/OctoPrint-Uptime/discussions)

Note: For logs and troubleshooting, enable "debug logging" in the plugin settings.

## Credits

- **Original Request**: [Issue 4355](https://github.com/OctoPrint/OctoPrint/issues/4355) by [@Oxize](https://github.com/Oxize) (2021)
- **Development**: Built following [OctoPrint Plugin Guidelines](https://docs.octoprint.org/en/main/plugins/index.html)
- **Author and maintainer**: [Ajimaru](https://github.com/Ajimaru)

## 100% Badge Coverage

Summary: this project exposes many status and quality badges (CI, linting, coverage, releases, maintenance, etc.). The full badge set is available below; click to expand for details.

<!-- markdownlint-disable MD033 -->
<details>
<summary>Show all badges</summary>

### 🏗️ 1. Build & Test Status

[![CI](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/ci.yml?branch=main&label=CI&style=flat-square&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/ci.yml?query=branch%3Amain)
[![i18n](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/i18n.yml?branch=main&label=i18n&style=flat-square&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/i18n.yml?query=branch%3Amain)
[![Lint](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/lint.yml?branch=main&label=Lint&style=flat-square&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/lint.yml?query=branch%3Amain)
[![Docs workflow](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/docs.yml?branch=main&label=Docs&style=flat-square&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/docs.yml?query=branch%3Amain)
[![Bandit SARIF](https://img.shields.io/github/actions/workflow/status/Ajimaru/OctoPrint-Uptime/bandit-sarif.yml?branch=main&label=Bandit+SARIF&style=flat-square&logo=githubactions&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/actions/workflows/bandit-sarif.yml?query=branch%3Amain)

### 🧪 2. Code Quality & Formatting

[![Code style: black](https://img.shields.io/badge/code%20style-black-000000?style=flat-square&logo=black&logoColor=white)](https://github.com/psf/black)
[![Imports: isort](https://img.shields.io/badge/%20imports-isort-%231674b1?style=flat-square&labelColor=ef8336&logo=python&logoColor=white)](https://pycqa.github.io/isort/)
[![Code style: prettier](https://img.shields.io/badge/code_style-prettier-ff69b4?style=flat-square&logo=prettier&logoColor=white)](https://github.com/prettier/prettier)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?style=flat-square&logo=pre-commit&logoColor=white)](https://pre-commit.com/)
[![Codacy Badge](https://img.shields.io/badge/dynamic/json?style=flat-square&label=Codacy&query=%24.grade&url=https%3A%2F%2Fapp.codacy.com%2Fapi%2Fv3%2Fanalysis%2Fsummary%3FprojectUuid%3D1b946ed41ef2479fa1eb254e6eea9fb0&color=blue&logo=codacy&logoColor=white)](https://app.codacy.com/gh/Ajimaru/OctoPrint-Uptime/dashboard?utm_source=gh&utm_medium=referral&utm_content=&utm_campaign=Badge_grade)
[![Coverage](https://img.shields.io/badge/dynamic/json?style=flat-square&label=coverage&query=%24.totals.coverage&url=https%3A%2F%2Fcodecov.io%2Fapi%2Fv2%2Fgithub%2FAjimaru%2Frepos%2FOctoPrint-Uptime%2Fcommit%2F%3Fbranch%3Dmain%26page%3D1%26page_size%3D1&suffix=%25&color=brightgreen&logo=codecov&logoColor=white)](https://codecov.io/gh/Ajimaru/OctoPrint-Uptime)
[![Pylint Score](https://img.shields.io/badge/pylint-10.0-green?style=flat-square&logo=python&logoColor=white)](https://www.pylint.org/)
[![Bandit Security](https://img.shields.io/badge/bandit-security-green?style=flat-square&logo=python&logoColor=white)](https://bandit.readthedocs.io/en/latest/)
[![Depfu](https://img.shields.io/badge/dependencies-managed%20by%20Depfu-blue?style=flat-square)](https://depfu.com/repos/github/Ajimaru/OctoPrint-Uptime)
[![Depfu](https://badges.depfu.com/badges/4c4d586bd117970e7507b8111f73a465/count.svg)](https://depfu.com/github/Ajimaru/OctoPrint-Uptime?project_id=70412)
[![Known Vulnerabilities](https://snyk.io/test/github/Ajimaru/OctoPrint-Uptime/badge.svg)](https://snyk.io/test/github/Ajimaru/OctoPrint-Uptime)

### 🔄 3. CI/CD & Release

[![SemVer](https://img.shields.io/badge/semver-2.0.0-blue?style=flat-square&logo=semver&logoColor=white)](https://semver.org/)
[![Release Date](https://img.shields.io/github/release-date/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Latest Release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-Uptime?sort=semver&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/Ajimaru/OctoPrint-Uptime/total?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Pre‑Release](https://img.shields.io/github/v/release/Ajimaru/OctoPrint-Uptime?include_prereleases&label=pre-release&style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/releases)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![OctoPrint](https://img.shields.io/badge/OctoPrint-1.10.0%2B-blue?style=flat-square&logo=octoprint&logoColor=white)](https://octoprint.org)
[![Maintenance](https://img.shields.io/maintenance/yes/2026?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/graphs/commit-activity)

### 📊 4. Repository Activity

[![Open Issues](https://img.shields.io/github/issues/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/issues?q=is%3Aissue%20state%3Aopen)
[![Closed Issues](https://img.shields.io/github/issues-closed-raw/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/issues?q=is%3Aissue%20state%3Aclosed)
[![Open PRs](https://img.shields.io/github/issues-pr/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/pulls?q=is%3Apr+is%3Aopen)
[![Closed PRs](https://img.shields.io/github/issues-pr-closed/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/pulls?q=is%3Apr+is%3Aclosed)
[![Last Commit](https://img.shields.io/github/last-commit/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/commits/main)
[![Commit Activity (year)](https://img.shields.io/github/commit-activity/y/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/graphs/commit-activity)
[![Contributors](https://img.shields.io/github/contributors/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/graphs/contributors)

### 🧾 5. Metadata

![Code Size](https://img.shields.io/github/languages/code-size/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)
[![Security](https://img.shields.io/badge/security-policy-blue?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/blob/main/SECURITY.md)
[![Snyk](https://img.shields.io/badge/security-snyk-blueviolet?style=flat-square&logo=snyk&logoColor=white)](https://app.snyk.io)
![Languages Count](https://img.shields.io/github/languages/count/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)
![Top Language](https://img.shields.io/github/languages/top/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=github&logoColor=white)
[![License](https://img.shields.io/github/license/Ajimaru/OctoPrint-Uptime?style=flat-square&logo=gnu&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/blob/main/LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square&logo=github&logoColor=white)](https://github.com/Ajimaru/OctoPrint-Uptime/pulls)

</details>
<!-- markdownlint-enable MD033 -->

---

![Stars](https://img.shields.io/github/stars/Ajimaru/OctoPrint-Uptime?style=social&logo=github) ![Forks](https://img.shields.io/github/forks/Ajimaru/OctoPrint-Uptime?style=social&logo=github) ![Watchers](https://img.shields.io/github/watchers/Ajimaru/OctoPrint-Uptime?style=social&logo=github)

**Like this plugin?** ⭐ Star the repo and share it with the OctoPrint community!
