"""OctoPrint-Uptime plugin package.

Displays host system and OctoPrint process uptime in the navbar and exposes
a small JSON API returning both raw seconds and formatted variants.
This module avoids importing OctoPrint/Flask at import-time so it can be
packaged and unit-tested without the OctoPrint runtime present.
"""

from .plugin import (
    VERSION,
    OctoprintUptimePlugin,
    format_uptime,
    format_uptime_d,
    format_uptime_dh,
    format_uptime_dhm,
)

# Backwards-compatible alias expected by tests
UptimePlugin = OctoprintUptimePlugin

# Public API
__all__ = [
    "VERSION",
    "OctoprintUptimePlugin",
    "UptimePlugin",
    "format_uptime",
    "format_uptime_d",
    "format_uptime_dh",
    "format_uptime_dhm",
]

# Plugin registration for OctoPrint
__plugin_name__ = "OctoPrint-Uptime"
__plugin_version__ = VERSION
__plugin_description__ = (
    "Adds system uptime to the navbar and exposes a small uptime API."
)
__plugin_author__ = "Ajimaru"
__plugin_url__ = "https://github.com/Ajimaru/OctoPrint-Uptime"
__plugin_license__ = "AGPLv3"
__plugin_pythoncompat__ = ">=3.9,<3.16"
__plugin_implementation__ = OctoprintUptimePlugin()

# Without this hook OctoPrint's Software Update plugin never asks the plugin for
# its update information, so installs would never be offered a new release.
__plugin_hooks__ = {
    "octoprint.plugin.softwareupdate.check_config": (
        __plugin_implementation__.get_update_information
    ),
}
