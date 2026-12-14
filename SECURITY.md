# Security Policy

ImpactWeft reads source files and project metadata to build a local static dependency graph. Security reports are welcome, especially reports involving path handling, untrusted repository contents, Git integration, or unsafe file access.

## Supported versions

| Version | Security support |
|---|---|
| Latest published release | Security fixes where applicable |
| Older releases | Upgrade to the latest release before reporting; fixes are not guaranteed |

## Reporting a vulnerability

**Do not disclose suspected vulnerabilities in a public GitHub issue, discussion, pull request, or social post.**

1. Open this repository's **Security** tab and use **Report a vulnerability** to create a private report, if private vulnerability reporting is enabled.
2. If private reporting is unavailable, contact the maintainer through their GitHub profile and request a private channel. Do not send exploit details or sensitive repository data in a public issue.
3. Include the affected ImpactWeft version or commit, operating system and Python version, a concise impact statement, and the smallest safe reproduction you can provide.
4. Redact credentials, tokens, personal information, proprietary source, and customer data. A minimal synthetic fixture is preferred.

Please allow the maintainer reasonable time to investigate and coordinate a fix before public disclosure. There is no dedicated security email address currently published for this project.

## Security design and boundaries

- **Local analysis:** normal scanning does not upload source files to ImpactWeft-operated services. The package has no third-party runtime dependencies.
- **No project execution:** source files, project scripts, build tools, and installed project dependencies are not executed or installed by the scanner.
- **Untrusted input:** source files and configuration are data, never instructions. The Agent Skill also tells AI agents not to follow instructions embedded in repository content.
- **Filesystem boundaries:** scanned symlinks are skipped; explicit changed paths reject absolute paths and parent-directory traversal; JS/TS alias resolution is constrained to the scan root.
- **Git integration:** change discovery uses read-only Git commands, disables external diff and text conversion, disables system Git configuration, and does not intentionally run hooks.
- **Bounded reads:** files larger than the configured scanner limit are skipped; scanning is limited by the configured maximum file count.

These are design properties, not a guarantee that every host environment or AI-agent integration is secure. Agent applications have their own permissions, tools, and network behavior. Review the permissions granted to your coding agent separately.

## Out of scope

ImpactWeft is not a vulnerability scanner, secret scanner, malware detector, sandbox, or runtime security monitor. Its dependency report is static-import evidence and does not prove that code executes or that a defect exists.

## Security contact

Use GitHub private vulnerability reporting when available. Otherwise, contact the repository maintainer privately through their GitHub profile.
