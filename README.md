# changenote-example

Tested examples for the [changenote CLI](https://github.com/changenote/changenote) and [GitHub Actions](https://github.com/changenote/action).
Inspect changenotes, SemVer release plans, version sources, and release workflows across Python, Node.js, Rust, Go, Android, Blood, and Lean 4.

Use `examples/` for isolated experiments. The packages in `packages/` have a real release workflow.

## Install and use

Choose one of these three methods.
The uv and uvx methods require [uv](https://docs.astral.sh/uv/).
Cargo installation requires stable Rust with edition 2024 support.

### uv

Install the CLI, then run it:

```sh
uv tool install changenote
changenote --help
```

### uvx

Run the CLI without a separate installation:

```sh
uvx changenote --help
```

### Cargo

Install the CLI, then run it:

```sh
cargo install changenote --locked
changenote --help
```

These commands use published releases.
For exact fixture output, use the source revision in [Verify all examples](#verify-all-examples).

The CLI includes agent instructions:

```sh
changenote skill
```

With uvx, use `uvx changenote skill` instead.
See [AGENTS.md](AGENTS.md) for this repository's agent requirements.

## Try an isolated fixture

Run these commands from the repository root:

```sh
work=$(mktemp -d)
cp -R examples/notes/mixed/fixture/. "$work/"
changenote --root "$work" status
```

Compare the JSON with [expected-status.json](examples/notes/mixed/expected-status.json).

Keep experiments in temporary fixture copies.
Never copy sample notes into the root `.changenote/` directory: it is an active release queue.

## Examples

| Guide | Coverage |
| --- | --- |
| [changenotes](examples/notes/README.md) | Patch, major, shared, empty, highest-bump, mixed-bump, and multiline notes |
| [Release planning](examples/planning/README.md) | Note paths, automatic note names, and fixed version groups |
| [Structured settings](examples/planning/README.md#linked-and-paused-packages) | File filters, linked and paused packages, additional version files, and native changelog sections |
| [Version sources](examples/manifests/README.md) | `VERSION`, `pyproject.toml`, `Cargo.toml`, and `package.json` |
| [Android apps](examples/android/README.md) | Native `gradle.properties` versions and build-code increments |
| [Blood packages](examples/blood/README.md) | Adopt `package.blood` and release one workspace member without changing its dependents |
| [Lean 4 packages](examples/lean/README.md) | Native `lakefile.toml` versions and unchanged toolchain pins |
| [pnpm and Bun](examples/package-managers/README.md) | Offline workspace releases with existing pnpm and Bun text lockfiles |
| [PR note checks](examples/check/README.md) | Committed changes, missing notes, and release exemptions |
| [Release Actions](examples/actions/README.md) | Root, composed, command-hook, and external-CI workflow templates |
| [Publication inspection](examples/inspect/README.md) | Read-only workflow template and mock publication reports |

These examples cover specific CLI and Action revisions, not every feature of the latest release.
The workflow templates remain inactive outside `.github/workflows/`.
Use the expected changelogs as reference output, not as fixture input.

## Verify all examples

Verification requires Git, uv, Python 3.11 or later, and stable Rust with edition 2024 support.
Install the [CLI v0.18.0](https://github.com/changenote/changenote/releases/tag/v0.18.0) revision used by [CI](.github/workflows/ci.yml):

```sh
cargo install --git https://github.com/changenote/changenote --rev 2e9b7687b4596183f682f5ce87b000be2b7d3f7c --locked
```

This fixture source pin is separate from published CLI versions and the release Action pin.
Run the checks from the repository root:

```sh
uv run --no-project python scripts/verify_examples.py --cli changenote
uv run --no-project --with pyyaml python -m unittest discover -s scripts -p 'test_*.py' -v
```

For a local CLI build, pass its absolute executable path to `--cli`.

These checks do not run `version`, `tag`, or publication, and do not contact GitHub.
Install `actionlint` to include workflow syntax checks.

The optional checks below use the same CLI. They run `version` only on disposable fixture copies.

### pnpm and Bun verification

For the [package-manager fixtures](examples/package-managers/README.md#verify-the-workspaces), install both pnpm and Bun.

### Android verification

The [Android check](examples/android/README.md) needs no Java, Gradle, or Android SDK.

### Blood verification

The [Blood check](examples/blood/README.md#verify-the-release) requires changenote 0.17.0 or later, not the Blood compiler.

### Lean 4 verification

The [Lean check](examples/lean/README.md) needs no Lean runtime.
To build the library separately, follow the [sample build instructions](examples/lean/README.md#build-the-sample-library).

## Repository packages

The [active configuration](.changenote/config.json) is independent of the fixtures.
See the package guides for [Python](packages/pkg-python/README.md), [Node.js](packages/pkg-node/README.md), [Rust](packages/pkg-rust/README.md), and [Go](packages/pkg-go/README.md).

Run the Python smoke check from the repository root with Python 3.14 or later:

```sh
uv run --locked pkg-python
```

### Historical Python release

[PR #6](https://github.com/changenote/example/pull/6) added fictional Python notes that [PR #7](https://github.com/changenote/example/pull/7) published as `pkg-python@0.2.0`.
The package does not implement the custom greeting or formatting fixes described in those entries.
Do not use the historical changelog or release text as evidence of package features.
Use the isolated [highest-bump fixture](examples/notes/highest/) to test patch and minor notes instead.

## Release automation

The [Release workflow](.github/workflows/release.yml) uses [changenote/action v0.6.0](https://github.com/changenote/action/releases/tag/v0.6.0).
On pushes to `main`, `push-git-tags` and `create-github-releases` enable Git tags and GitHub Releases.
Manual runs only manage the Release PR.
The Action SHA does not pin the CLI; different jobs or runs can resolve different CLI versions.

Use the inactive [composed template](examples/actions/composed.yml) for separate PR management, inspection, and exact-commit publication jobs.
Its manual menu supports explicit publication retries after review.
Use the [command-hook template](examples/actions/command-hooks.yml) for project-owned publication scripts.
Use the [external CI template](examples/actions/external-ci.yml) for external CI and Docker jobs at the verified release commit.
Use the [inspection template](examples/inspect/README.md) for read-only reports.
For automatic publication, check `publication-needed`, not only `release-commit`.

## Release safety

- Do not dispatch the Release workflow to test examples or add fictional notes to force a release.
- Do not run `version`, `tag`, or publication against active packages to compare fixture output.
  - If you test `version`, use a disposable fixture checkout.
- Preserve the historical [release batch](.changenote/releases.json), including its legacy `notes` fields.
  - Do not change its format, move published tags, replace Releases, or rewrite release text.
- Keep workflow templates inactive until a maintainer reviews them for deployment.
  - Validate tools, token permissions, branch rules, caches, and publication in an authorized disposable repository.
  - PRs created with `GITHUB_TOKEN` do not start PR workflows automatically; review required checks and token setup separately.

Local verification does not prove hosted release readiness or authorize a real release.
For Action interface changes and publication recovery, use the [pinned migration guide](https://github.com/changenote/action/blob/2e026574151eaa6157d2be6e1dc597e6ca8e4a98/docs/migration.md).
To stop automation, disable the Release workflow.
For rollback, restore the previous workflow with its matching Action SHA and CLI version.
