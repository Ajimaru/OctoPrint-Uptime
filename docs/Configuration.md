<!-- markdownlint-disable MD033 -->

# Configuration

The settings are under **OctoPrint Settings → Uptime** and take effect after saving; the
navbar picks them up on its next poll, without a page reload.

The options are on the **Settings** tab, the **Info** tab links to this wiki.

<img src="../assets/img/settings.png" width="640" alt="Uptime settings">

## Settings

| Setting                     | Key                               | Default | Range    | Description                                                                                   |
| --------------------------- | --------------------------------- | ------- | -------- | --------------------------------------------------------------------------------------------- |
| Show system uptime          | `show_system_uptime`              | on      | —        | Show how long the host has been running.                                                      |
| Show OctoPrint uptime       | `show_octoprint_uptime`           | on      | —        | Show how long the OctoPrint process has been running.                                         |
| Icon only                   | `icon_only`                       | off     | —        | Show only the icon; the uptimes move into the tooltip. Takes precedence over compact display. |
| Compact display             | `compact_display`                 | off     | —        | Alternate between system and OctoPrint uptime instead of showing both.                        |
| Compact toggle interval (s) | `compact_toggle_interval_seconds` | `5`     | 5–60 s   | How often compact display switches.                                                           |
| Display format              | `display_format`                  | `full`  | see below | Which units the navbar shows.                                                                |
| Polling interval (s)        | `poll_interval_seconds`           | `5`     | 1–120 s  | How often the navbar asks the server for fresh values.                                        |
| Debug                       | `debug`                           | off     | —        | Write throttled debug entries, such as API access, to `octoprint.log`.                         |
| Debug throttle (s)          | `debug_throttle_seconds`          | `60`    | 1–120 s  | Minimum time between two debug entries.                                                       |

Out-of-range values are rejected when you save in the browser and clamped by the server;
values that are not whole numbers fall back to the default.

## Display formats

| Format  | Shows                       | Example (93784 s) |
| ------- | --------------------------- | ----------------- |
| `full`  | Days, hours, minutes, seconds | `1d 2h 3m 4s`   |
| `dhm`   | Days, hours, minutes        | `1d 2h 3m`        |
| `dh`    | Days, hours                 | `1d 2h`           |
| `d`     | Days                        | `1d`              |
| `short` | Legacy alias of `dh`        | `1d 2h`           |

Leading zero units are left out, so one minute and one second shows as `1m 1s`; the `d`
format always shows days, even `0d`.

## Combinations

| System | OctoPrint | Compact | Icon only | Navbar shows                                         |
| ------ | --------- | ------- | --------- | ---------------------------------------------------- |
| on     | on        | off     | off       | Both uptimes side by side                            |
| on     | on        | on      | off       | System and OctoPrint uptime in turn                  |
| on/off | on/off    | any     | on        | Only the icon; uptimes and start times in the tooltip |
| one on | one off   | any     | off       | The enabled uptime only                              |
| off    | off       | any     | any       | Nothing; the entry is hidden                         |

Next: the [User Guide](User-Guide.md) explains where the values come from.
