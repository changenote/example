# PR Note Checks

Run `changenote check --since <ref>` at the Git repository root with a clean tree and enough history to find the merge base.

## Local examples

Use a disposable Git repository. Run from this repository root. The commit commands use your existing Git identity; they do not change it.

```sh
work=$(mktemp -d)
cp -R examples/notes/patch/fixture/. "$work/"
cd "$work"
git init -b main
git add -- .changenote packages
git commit -m "test: initial fixture"
git branch base
changenote check --since base
```

Expected exit: `0`. Treat the initial patch note as an old pending note, not a PR note.

```sh
printf 'Documentation change\n' > packages/pkg-python/README.md
git add -- packages/pkg-python/README.md
git commit -m "docs: describe package"
changenote check --since base
```

Expected exit: `1`. The old note does not cover this PR.

```sh
changenote check --since base --skip-release --reason "Documentation only"
```

Expected exit: `0`. Use this exemption only when repository review policy permits it.

```sh
changenote add new --patch pkg-python -m "Update package documentation"
git add -- .changenote/new.md
git commit -m "test: add PR note"
changenote check --since base
```

Expected exit: `0`.

## Filter package changes

Start again from the example repository root. The [structured configuration](../planning/linked-paused/fixture/.changenote/config.json) sets `check.base_ref` to `base`.
The `check.file_patterns` setting includes `src/**` but excludes `src/generated/**` relative to each package directory.

```sh
work=$(mktemp -d)
cp -R examples/planning/linked-paused/fixture/. "$work/"
cd "$work"
git init -b main
git add -- .changenote packages
git commit -m "test: initial fixture"
git branch base
mkdir -p packages/sdk/src/generated
printf 'export default 1;\n' > packages/sdk/src/generated/data.js
git add -- packages/sdk/src/generated/data.js
git commit -m "test: update generated file"
changenote check --coverage package
```

The check passes. Now change a file outside the excluded directory:

```sh
printf 'export const retries = 3;\n' > packages/sdk/src/index.js
git add -- packages/sdk/src/index.js
git commit -m "fix: limit retries"
changenote check --coverage package
```

Expect exit `1` and `"uncovered_packages": ["sdk"]`. The SDK note already existed on `base`.
Use `--since` to override the configured base for one check.

## Limits and failure cases

- A passing PR-level check is not proof that every changed package has a note.
- Fetch full history and the base ref in CI. See the [core CI example](https://github.com/changenote/changenote/blob/main/docs/checks.md) for a workflow with a pinned CLI.
- Define how documentation-only PRs and generated Release PRs are exempted before making the job required. The [example verifier](../../scripts/verify_examples.py) does not impose a note policy on this repository.
