# Security Policy

## Scope

ImpactWeft is a local static dependency-analysis tool. It is not a vulnerability scanner, secret scanner, or security audit. Do not interpret its dependency-impact reports as security findings.

## Supported versions

| Version | Support |
|---|---|
| Latest release | Security fixes where applicable |
| Older releases | Upgrade to the latest release |

## Reporting a vulnerability

Please do not publish suspected vulnerabilities in a public issue.

Use GitHub's **Report a vulnerability** flow on this repository if private vulnerability reporting is enabled. If that option is unavailable, contact the repository maintainer through their GitHub profile and include:

- A concise description of the issue and potential impact.
- Affected version, commit, and environment.
- Reproduction steps or a minimal proof of concept.
- Any suggested mitigation, if known.

Avoid including real secrets, personal data, or private repository contents in the report.

## Security design notes

- Scanned project code is not executed.
- Project dependencies are not installed.
- Git integration is intended to be read-only and must not invoke hooks.
- Repository contents are treated as untrusted input.
