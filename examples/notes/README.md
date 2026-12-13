# Note Examples

Copy only the `fixture/` directory. Keep the expected output separate for comparison.

| Fixture | What to try |
| --- | --- |
| [patch](patch/) | A single fix |
| [major](major/) | A breaking change with migration steps |
| [shared](shared/) | One bump for multiple packages |
| [empty](empty/) | No pending notes |
| [highest](highest/) | Different bumps for one package |
| [mixed](mixed/) | Different bumps in one note |
| [multiline](multiline/) | A nested list and fenced code |

## Inspect existing notes

From the repository root:

```sh
work=$(mktemp -d)
cp -R examples/notes/highest/fixture/. "$work/"
changenote --root "$work" status
changenote --root "$work" status --include-note-bumps
```

Compare the default output with [expected-status.json](highest/expected-status.json). Use the second command to compare each note's bump with the package bump.

## Create a mixed-bump note

This changes only the temporary fixture:

```sh
work=$(mktemp -d)
cp -R examples/notes/mixed/fixture/. "$work/"
rm "$work/.changenote/shared.md"
changenote --root "$work" add shared --minor pkg-python --patch pkg-node -m "Update shared API"
changenote --root "$work" status
```

Compare the output with [expected-status.json](mixed/expected-status.json).
To give more packages the same bump, repeat the corresponding option. Do not combine mixed-bump options with `--package` or `--bump`.

To add another note with a shared bump:

```sh
changenote --root "$work" add another -p pkg-python -p pkg-node --bump patch -m "Fix shared output"
```

That last command adds another note, so the plan no longer equals the original mixed fixture's expected JSON.

## Create a shared-bump note

This changes only the temporary fixture:

```sh
work=$(mktemp -d)
cp -R examples/notes/shared/fixture/. "$work/"
rm "$work/.changenote/shared.md"
changenote --root "$work" add shared -p pkg-python -p pkg-node --bump patch -m "Fix shared output"
changenote --root "$work" status
```

Compare the output with [expected-status.json](shared/expected-status.json).

## Inspect a breaking change

```sh
work=$(mktemp -d)
cp -R examples/notes/major/fixture/. "$work/"
changenote --root "$work" status
```

Compare [the migration instructions](major/fixture/.changenote/breaking.md) with [expected-status.json](major/expected-status.json).

## Inspect an empty plan

```sh
work=$(mktemp -d)
cp -R examples/notes/empty/fixture/. "$work/"
changenote --root "$work" status
```

Compare the output with [expected-status.json](empty/expected-status.json).

## Generated changelog excerpts

Use the expected changelogs as examples of release output, not `status` output. Compare the [Python](mixed/expected-pkg-python-CHANGELOG.md) and [Node.js](mixed/expected-pkg-node-CHANGELOG.md) headings for the same note.
