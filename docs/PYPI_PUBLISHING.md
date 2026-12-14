# Publish ImpactWeft to PyPI

ImpactWeft is published at [pypi.org/project/impactweft](https://pypi.org/project/impactweft/). The package uses PyPI Trusted Publishing; no PyPI password or long-lived API token is stored in GitHub.

## Publish a new release

The README and project metadata are packaged into each release. PyPI does not automatically mirror later GitHub README edits; publish a new version to refresh the PyPI description and its embedded images.

1. Update `project.version` in `pyproject.toml`.
2. Update `CHANGELOG.md` and run the local test/build checks.
3. Create and push a matching version tag, for example `v0.6.0`.
4. Confirm the test workflow passes for that commit.
5. Open **Actions → publish-pypi → Run workflow** and enter the exact tag.
6. Review and approve the protected `pypi` environment deployment.
7. Verify the new version, wheel, source distribution, and provenance on the PyPI project page.
8. In a clean environment, run `python -m pip install --no-cache-dir impactweft` and verify `impactweft --version`.

The workflow checks that the tag matches `project.version`, builds wheel and source distributions, runs `twine check`, then publishes with the PyPA Trusted Publishing action.

## Trusted Publisher configuration

The configured publisher must match these values:

| Field | Value |
|---|---|
| PyPI project | `impactweft` |
| GitHub owner | `timatym1` |
| Repository | `ImpactWeft` |
| Workflow | `publish-pypi.yml` |
| Environment | `pypi` |

Use the [PyPI pending publisher settings](https://pypi.org/manage/account/publishing/) and GitHub **Settings → Environments** to review the owner-side configuration.

Official references:
- [Create a project through OIDC](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
- [Use a Trusted Publisher](https://docs.pypi.org/trusted-publishers/using-a-publisher/)
