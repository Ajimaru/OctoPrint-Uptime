# Security Policy

## Supported versions

Security fixes are provided for the latest released version. Please make sure
you are running the most recent release before reporting an issue.

## Security model

How Uptime handles data:

- **Read-only.** The plugin reads the host's uptime from `/proc/uptime` (or
  through psutil) and OctoPrint's own uptime. It opens no network connections,
  runs no external commands and stores no credentials.
- **API.** The uptime API requires a logged-in OctoPrint user.

## Reporting a vulnerability

**Please do not open a public GitHub issue for security vulnerabilities.**

Report it privately through GitHub's
[private vulnerability reporting](https://github.com/Ajimaru/OctoPrint-Uptime/security/advisories/new)
or by email to **ajimaru_gdr [at] pm [dot] me**. Include:

- A description of the vulnerability and its potential impact.
- Steps to reproduce or a proof-of-concept (if safe to share).
- Any suggested mitigations you are aware of.

You will receive an acknowledgement of your report, followed by a status update
once it has been reviewed. If the issue is confirmed, a patch and coordinated
disclosure will follow as quickly as possible.

## Scope

Issues in scope for this project:

- Vulnerabilities in the plugin's backend (Python), templates and frontend
  assets.
- Authentication or authorization bypasses in the plugin's API endpoint.
- Information disclosure beyond the uptime values.

Out of scope:

- Vulnerabilities in OctoPrint itself — please report those to the
  [OctoPrint project](https://github.com/OctoPrint/OctoPrint/security).
- Upstream dependencies not shipped in this repository — please report those
  to their maintainers.
