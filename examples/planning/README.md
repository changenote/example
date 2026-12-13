# Release planning examples

Use the CLI revision pinned in the root README. Run commands from the example repository root and copy fixtures before use.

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

```sh
group=$(mktemp -d)
cp -R examples/planning/fixed-unequal/fixture/. "$group/"
changenote --root "$group" status
changenote --root "$group" status --include-note-paths --include-note-bumps
```

Compare the [default plan](fixed-unequal/expected-status.json) with the [detailed plan](fixed-unequal/expected-details.json). Check how far a lower-version member moves relative to its requested bump.

Use `fixed_group.source_note_paths` to explain the Python package's [changelog entry](fixed-unequal/expected-pkg-python-CHANGELOG.md). Repeat the comparison with the [equal-version fixture](fixed-equal/).
