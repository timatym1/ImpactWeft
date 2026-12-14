# Publish ImpactWeft to PyPI

ImpactWeft uses PyPI Trusted Publishing. No PyPI password or long-lived API token is stored in GitHub.

## One-time owner setup

You must be signed in to the PyPI account that will own the project.

1. Open [PyPI pending publisher setup](https://pypi.org/manage/account/publishing/).
2. Add a GitHub Actions publisher with these exact values:

   | Field | Value |
   |---|---|
   | PyPI project name | `impactweft` |
   | Owner | `timatym1` |
   | Repository | `ImpactWeft` |
   | Workflow name | `publish-pypi.yml` |
   | Environment | `pypi` |

3. In GitHub, open **Settings → Environments** for this repository and create an environment named `pypi`.
4. Add required reviewers to the `pypi` environment so publishing needs a deliberate approval. Do not allow administrators to bypass protection if your repository policy supports that option.
5. Save the pending publisher in PyPI. A pending publisher does not reserve the project name; it creates the project only when the first trusted upload succeeds.

Official PyPI docs:
- [Create a project through OIDC](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
- [Use a Trusted Publisher](https://docs.pypi.org/trusted-publishers/using-a-publisher/)

## Publish a verified release

1. Confirm the release tag exists and its GitHub Actions test workflow passed.
2. Open **Actions → publish-pypi → Run workflow**.
3. Enter the exact release tag, for example `v0.5.0`.
4. Review and approve the `pypi` environment deployment.
5. Confirm the package page and uploaded files at [pypi.org/project/impactweft](https://pypi.org/project/impactweft/).

The workflow checks that the tag matches `project.version` in `pyproject.toml`, builds wheel and source distributions, runs `twine check`, then publishes with the PyPA Trusted Publishing action.

## Current state

- Package metadata and the GitHub Actions publisher workflow are prepared.
- The GitHub Release `v0.5.0` exists.
- PyPI account ownership, project-name availability, pending publisher registration, and the first upload must be confirmed by the account owner.
- Do not announce a PyPI release until the package page exists and a clean install has been verified.
