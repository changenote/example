# Release planning examples

Use [CLI v0.18.0](../../README.md#verify-all-examples) or later. Run commands from the example repository root and copy fixtures before use.

## Note provenance

```sh
work=$(mktemp -d)
cp -R examples/planning/provenance/fixture/. "$work/"
changenote --root "$work" status --include-note-paths --include-note-bumps
```

Compare the output with [expected-details.json](provenance/expected-details.json). Use `note_paths` to distinguish notes with identical summaries.

## Automatic names

Copy the same fixture, then remove only its copied notes:

```sh
work=$(mktemp -d)
cp -R examples/planning/provenance/fixture/. "$work/"
rm -- "$work/.changenote/a.md" "$work/.changenote/z.md"
changenote --root "$work" add --patch pkg-node -m "Fix output"
changenote --root "$work" status --include-note-paths
```

Compare the path printed by `add` with `note_paths`. Do not expect a particular ID or creation-time order.

## Fixed version groups

The [equal](fixed-equal/fixture/.changenote/config.json) and [unequal](fixed-unequal/fixture/.changenote/config.json) version examples use `release.version_groups` with `"mode": "fixed"`. One note releases both packages.

```sh
group=$(mktemp -d)
cp -R examples/planning/fixed-unequal/fixture/. "$group/"
changenote --root "$group" status
changenote --root "$group" status --include-note-paths --include-note-bumps
```

Compare the [default plan](fixed-unequal/expected-status.json) with the [detailed plan](fixed-unequal/expected-details.json). Check how far a lower-version member moves relative to its requested bump.

Use `fixed_group.source_note_paths` to explain the Python package's [changelog entry](fixed-unequal/expected-pkg-python-CHANGELOG.md). Repeat the comparison with the [equal-version fixture](fixed-equal/).

## Linked and paused packages

The [structured configuration](linked-paused/fixture/.changenote/config.json) links `sdk` and `tools` but pauses releases of `tools`.
Both packages have a pending note. Compare the release plan with the detailed preview:

```sh
work=$(mktemp -d)
cp -R examples/planning/linked-paused/fixture/. "$work/"
changenote --root "$work" status
changenote --root "$work" status --include-note-paths --include-note-bumps --include-note-sections
```

The [plan](linked-paused/expected-status.json) includes only `sdk`. Its patch starts from the higher linked version, `tools` at `1.2.0`, so `sdk` moves from `1.0.0` to `1.2.1`.
The [tools note](linked-paused/fixture/.changenote/tools.md) stays pending because `release.paused_packages` lists `tools`.

Use the [detailed preview](linked-paused/expected-details.json) to check the baseline and the **Fixes** section.
The native generator groups the [SDK note](linked-paused/fixture/.changenote/sdk.md) by `$type: fix`, independently of its patch bump.
The SDK uses `VERSION` as its primary source and lists `package.json` in `additional_version_files`. Both files must start at the same version.

The same fixture shows how [file patterns](../check/README.md#filter-package-changes) affect PR coverage without changing this plan.
