# Publish ImpactWeft to PyPI

ImpactWeft is published at [pypi.org/project/impactweft](https://pypi.org/project/impactweft/). The package uses PyPI Trusted Publishing; no PyPI password or long-lived API token is stored in GitHub.

## Release a new version

The GitHub release workflow creates a release and matching tag after the `tests` workflow succeeds on `main`. PyPI publication is a separate, manually approved step.

1. Update `project.version` in `pyproject.toml`.
2. Update `CHANGELOG.md` and `RELEASE_NOTES.md`; ensure the README describes only released behavior.
3. Run the local test/build checks and open a pull request.
4. Merge only after the Python test matrix and impact workflow pass.
5. Confirm the `release` workflow created the matching GitHub release and tag (for example, `v0.6.1`).
6. Open **Actions → publish-pypi → Run workflow** and enter the exact tag.
7. Review and approve the protected `pypi` environment deployment.
8. Verify the new version, wheel, source distribution, and provenance on the PyPI project page.
9. In a clean environment, run `python -m pip install --no-cache-dir impactweft` and verify `impactweft --version`.

The publishing workflow checks that the selected tag matches `project.version`, builds wheel and source distributions, runs `twine check`, and publishes with the PyPA Trusted Publishing action.

Never reuse a version already uploaded to PyPI. PyPI releases are immutable; increment the version for every new publication.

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

## Official references

- [Create a project through OIDC](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/)
- [Use a Trusted Publisher](https://docs.pypi.org/trusted-publishers/using-a-publisher/)
