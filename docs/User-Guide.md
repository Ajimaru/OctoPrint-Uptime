<!-- markdownlint-disable MD033 -->

# User Guide

Uptime adds one entry to OctoPrint's navbar: how long the host system has been running and
how long OctoPrint itself has been running. Hovering it shows the start date and time of
both. Settings are described on the [Configuration](Configuration.md) page.

The interface follows OctoPrint's language setting; English and German are included.

<img src="../assets/img/navbar.png" width="446" alt="Uptime in the OctoPrint navbar">

## How it works

```mermaid
flowchart LR
    subgraph Host
        proc["/proc/uptime<br/>/proc/self/stat"]
        psutil["psutil<br/>(fallback)"]
    end
    subgraph Plugin
        api["GET /api/plugin/octoprint_uptime<br/>seconds + formatted variants"]
    end
    subgraph Browser
        vm["Navbar view model<br/>(polls every interval)"]
        nav["Navbar text<br/>and tooltip"]
    end
    proc --> api
    psutil --> api
    vm -- "poll" --> api
    api -- "JSON" --> vm --> nav
```

- **System uptime** comes from `/proc/uptime` on Linux and falls back to the boot time
  reported by `psutil`.
- **OctoPrint uptime** comes from the process start in `/proc/self/stat`, which is not
  affected by clock changes, and falls back to the process creation time from `psutil`.
- Implausible values (negative or more than about ten years) are discarded.
- The navbar asks the plugin API for fresh values at the polling interval and formats them
  in the chosen display format. Compact display switches between the two values without
  extra requests.
- If a request fails, the navbar shows **Error** and keeps polling, so it recovers on its
  own once the server answers again.

## When the uptime cannot be determined

If no source delivers a valid value, the API reports `uptime_available: false` and the
settings dialog shows a note explaining why. This can happen on systems without `/proc` when
`psutil` is not available. Linux is tested and supported; other systems may work through
`psutil`.

## FAQ

### The navbar is not updating

Check that the polling interval is reasonable (default 5 s), that at least one uptime type
is enabled, and look for errors from `/api/plugin/octoprint_uptime` in the browser's
developer tools. The navbar entry appears only after OctoPrint has finished starting up.

### Compact display does not alternate

Compact display only switches when both system and OctoPrint uptime are enabled; with only
one enabled it shows that one continuously. **Icon only** overrides compact display.

### Where do I get the values for my own tools?

Use the [API](Development-Guide.md#api) with an OctoPrint API key:

```bash
curl -s -H "X-Api-Key: $API_KEY" http://octopi.local/api/plugin/octoprint_uptime
```
