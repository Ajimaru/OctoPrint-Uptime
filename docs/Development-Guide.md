# Development Guide

How Uptime is built and how to work on it. Function-level documentation generated from the
docstrings and JSDoc comments is on the [Code Reference][code-reference] page.

## Setup

```bash
git clone https://github.com/Ajimaru/OctoPrint-Uptime.git
cd OctoPrint-Uptime
python -m venv .venv && source .venv/bin/activate
python -m pip install -e ".[develop]"
python -m pip install OctoPrint                     # optional: only to run the plugin locally (octoprint serve); the tests don't need it
pre-commit install

pytest                                             # tests
pytest --cov=octoprint_uptime --cov-report=html    # with coverage report
pre-commit run --all-files
```

`pre-commit run --all-files` reports `don't commit to branch` as **Failed** while `main`,
`master`, `dev` or `testing` is checked out: the `no-commit-to-branch` hook blocks direct
commits to those branches on purpose. Work on a feature branch, or skip that hook for a
one-off check: `SKIP=no-commit-to-branch pre-commit run --all-files`.

Python lines are limited to 90 characters, comments, docstrings and strings included
(`ruff.toml`, `.flake8` and `.editorconfig` agree). The `ruff-check` hook and CI reject
longer lines, and `ruff format` does not wrap comments or strings, so break those by hand:
long strings by implicit concatenation, long dict values in parentheses. `# noqa: E501` is
only for what cannot be broken, such as URLs, long regexes or hex test data.

Every module, public class, function and method needs a docstring, and every named
JavaScript function, class and method a JSDoc block: they are what the
[Code Reference][code-reference] shows. The `check-code-docs` hook and CI reject code
without them; anonymous callbacks passed as object properties (`success:`, `read:`, ...)
are exempt. Check the whole plugin with `python .github/scripts/check_code_docs.py`.

CI runs the tests on OctoPrint 1.x and 2.x with every supported Python version (3.9–3.15).

## Project layout

| Path                                    | Responsibility                                                                          |
| --------------------------------------- | --------------------------------------------------------------------------------------- |
| `octoprint_uptime/plugin.py`            | Plugin class, uptime sources, formatting helpers, settings validation, simple API.     |
| `octoprint_uptime/__init__.py`          | Package entry point; re-exports the plugin class and the `format_uptime*` helpers.      |
| `octoprint_uptime/static/js/uptime.js`  | Navbar view model: polling, formatting choice, compact toggle, tooltip, save validation. |
| `octoprint_uptime/static/js/settings_help.js` | The "?" icons with help texts in the settings (`help()` macro in the template).          |
| `octoprint_uptime/templates/`           | Navbar anchor and settings dialog.                                                      |
| `tests/plugin_test.py`                  | pytest suite; OctoPrint and Flask are mocked where needed.                              |
| `translations/`                         | Babel catalogs.                                                                         |

`octoprint_uptime/__init__.py` avoids importing OctoPrint or Flask at import time, so the
package can be unit-tested without an OctoPrint runtime.

## Architecture

```mermaid
classDiagram
    class OctoprintUptimePlugin {
      +get_assets()
      +get_settings_defaults()
      +on_api_get()
      +on_settings_save()
    }
    class AssetPlugin
    class SettingsPlugin
    class SimpleApiPlugin
    class TemplatePlugin

    OctoprintUptimePlugin --|> AssetPlugin
    OctoprintUptimePlugin --|> SettingsPlugin
    OctoprintUptimePlugin --|> SimpleApiPlugin
    OctoprintUptimePlugin --|> TemplatePlugin
```

```mermaid
sequenceDiagram
    participant VM as Navbar view model
    participant API as Plugin API
    participant OS as /proc or psutil
    Note over VM: onStartupComplete starts polling
    loop every poll interval
        VM->>API: GET /api/plugin/octoprint_uptime
        API->>OS: read system and process uptime
        API-->>VM: seconds, formatted variants, poll_interval_seconds
        VM->>VM: render navbar text and tooltip
    end
```

- **Polling** starts in `onStartupComplete`, not in the constructor, so the settings are
  loaded before the first read. The settings are re-resolved on every call
  (`getPluginSettings()`), which avoids stale references.
- The poll interval comes from the API response (`poll_interval_seconds`), then the local
  setting, then the built-in 5 s. Polling continues while both uptimes are hidden, so
  changing the settings brings the entry back without a reload.
- **Formatting:** the API always returns every variant (`full`, `dhm`, `dh`, `d`);
  `display_format` only selects which one the navbar shows. The formatters truncate to whole
  seconds and leave out leading zero units.
- **Settings validation** happens twice: the view model wraps `settingsViewModel.save()` and
  rejects out-of-range values with a notification; `on_settings_save` clamps them on the
  server.
- **Debug logging** is throttled by `debug_throttle_seconds` so frequent polls do not flood
  the log.

## API

`GET /api/plugin/octoprint_uptime` returns both uptimes. It needs an authenticated
OctoPrint session or API key.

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

When the uptime cannot be determined, `uptime_available` is `false` and a localized
`uptime_note` explains why. A refused permission check returns `error` plus
`uptime_available: false`.

From the frontend use OctoPrint's helper:

```js
OctoPrint.simpleApiGet("octoprint_uptime").done(function (data) {
    // data.uptime, data.octoprint_uptime, ...
});
```

Other plugins in the same environment can reuse the formatters:

```python
from octoprint_uptime import format_uptime

format_uptime(3600)  # "1h 0m 0s"
```

## Translations

English and German are included; the interface follows OctoPrint's language setting.

- Templates mark text with `{{ _("…") }}`, the JavaScript with `gettext()`. Sentences with
  values use placeholders, `_.sprintf(gettext("… %(name)s …"), {name: …})`, never concatenated
  pieces. In templates a literal `%` is written `%%`.
- `gettext` only exists once OctoPrint has started: call it inside functions or getters, never
  while a script loads.
- The view model calls gettext through `localize()`; `babel.cfg` lists it as a keyword. An `en`
  catalog exists as well.
- Strings OctoPrint itself translates (Save, Cancel, …) take OctoPrint's German wording. All
  catalogs are merged at runtime, so a different translation would also change OctoPrint's own
  interface.
- The catalogs are `translations/messages.pot` and
  `translations/<locale>/LC_MESSAGES/messages.po` with its compiled `.mo`. Both files are copied
  to `octoprint_uptime/translations/`: templates read the `.mo`, the JavaScript strings come
  from the `.po`. `translations/README.txt` has the pybabel commands.
- The Translations job of the CI workflow fails when `messages.pot` or a catalog no longer
  matches the sources.

## Releases

The version lives only in `pyproject.toml`. Pushing a tag `vX.Y.Z` that matches it runs
`release.yaml`, which builds wheel, sdist and the plugin zip and creates a draft release;
publish it by hand. Tags with `a`, `b`, `rc` or `dev` become pre-releases.

## Documentation and wiki sync

`docs/` is the source of this wiki: every `docs/*.md` file is a wiki page and the filename is
the page name. The `wiki-sync` workflow copies them to the wiki on every push to the release
or the development branch that touches the docs, the screenshots or the code, and regenerates
the [Code Reference][code-reference] from the docstrings and JSDoc comments,
leaving out the `test/` and `tests/` folders. Edits made directly in the wiki are
overwritten by the next sync; change the file under `docs/` instead, and link another page as
`Page.md`: the sync turns that into a wiki link. `Home`, `_Sidebar` and `_Footer` live only
in the wiki. Preview the generated pages locally with:

```bash
python .github/scripts/build_wiki.py /tmp/wiki-preview
```

[code-reference]: https://github.com/Ajimaru/OctoPrint-Uptime/wiki/Code-Reference
