# Composable release Actions

These templates are inactive because they are outside `.github/workflows/`.
They use [changenote/action v0.6.0](https://github.com/changenote/action/releases/tag/v0.6.0) with the latest stable CLI from PyPI.
See the [structured settings example](../planning/README.md#linked-and-paused-packages) for package configuration.
For read-only reports, see the [inspection template](../inspect/README.md).

- [Root workflow](root.yml): start here for built-in publication.
- [Composed workflow](composed.yml): separate PR management from inspection and publication when you need independent jobs or manual retries.
  - Gate automatic publication on `publication-needed`. A completed batch still has a release commit.
- [Command-hook workflow](command-hooks.yml): use project-owned publication scripts.
  - Supply runtimes, dependencies, caches, and registry credentials.
  - The scripts must test and build the verified source before upload and handle retries safely.
- [External CI workflow](external-ci.yml): require CI on the inspected commit and publish Docker artifacts.
  - Use the first `releases` entry for Docker only in a single-package configuration.

For standalone jobs, use the same tools as preparation. Set `RUSTUP_TOOLCHAIN` explicitly if it must override a checked-in toolchain file.
The Action SHA does not pin the CLI. Different jobs and runs can resolve different CLI versions.
Use only the trusted `cli-path` from the same job. Never take it from contributor input or pass it between jobs.
Use project-owned scripts for registry uploads.

If policy requires exact-commit validation, approvals, or artifact jobs, add them before publication.
The external CI template requires caller-owned reusable `.github/workflows/ci.yml` and `.github/workflows/docker.yml` files with `workflow_call`.
CI accepts the string input `revision`; Docker accepts the string inputs `revision` and `version-tag`.
These reusable workflows and the command-hook scripts are project-specific prerequisites, not included runnable examples.
Local template checks validate workflow structure, not hosted CI results or publication readiness.
PRs created with `GITHUB_TOKEN` do not start PR workflows automatically.
A maintainer must configure branch rules, required checks, and any authorized App token.

## Validation and deployment

Run `uv run --no-project --with pyyaml python -m unittest discover -s scripts -p 'test_*.py' -v`.
These tests do not contact GitHub.
Neither this template migration nor local tests authorize workflow dispatch, tag pushes, GitHub Releases, registry uploads, or changes to historical release data.

Keep these files inactive until a maintainer selects and reviews a workflow.
Validate hosted tools, tokens, branch rules, and publication in an authorized disposable repository.
See [Release safety](../../README.md#release-safety) for restrictions and rollback.
