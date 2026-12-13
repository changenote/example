# Lean 4 package releases

Use the [sample configuration](fixture/.changenote/config.json) to try versioning a Lean package without changing an active package.
The fixture requires a CLI build with `lakefile.toml` support.
The older CLI source pin in this repository's CI does not include that support.
Keep this check separate until a reviewed compatible revision is available.

## Inspect the release plan

With sibling `changenote` and `example` checkouts, run from the `example` root:

```sh
cargo build --locked --manifest-path ../changenote/Cargo.toml -p changenote
cli="$(cd ../changenote && pwd)/target/debug/changenote"
work=$(mktemp -d)
cp -R examples/lean/fixture/. "$work/"
"$cli" --root "$work" status
```

Compare the result with [expected-status.json](expected-status.json).

## Verify release writes

Run the separate verifier with the same local build:

```sh
uv run --no-project python scripts/verify_lean.py \
  --cli ../changenote/target/debug/changenote
```

The verifier requires Python 3.11 or later and a compatible CLI; it needs
no Lean runtime or network access.
Compare [lakefile.toml](fixture/lakefile.toml) with the [expected output](expected-lakefile.toml).
Only the temporary copy receives `version` writes.

## Build the sample library

With the [pinned toolchain](fixture/lean-toolchain) installed through elan, build only a temporary copy:

```sh
work=$(mktemp -d)
cp -R examples/lean/fixture/. "$work/"
(cd "$work" && lake build)
```

If the pinned toolchain is not installed, elan can download it.

## Version-source limits

- Specify the package version explicitly in `lakefile.toml` rather than relying on Lake's implicit `0.0.0`.
- `lean-toolchain` selects the compiler, not the package release version.
- `lake-manifest.json` records dependencies. Its `version` identifies the
  manifest format, not the package release.
- The single-package `v<version>` tags match Lake's default `versionTags`.
  For monorepos, select compatible tag prefixes and Lake tag patterns separately.

This example does not verify Reservoir indexing or hosted publication.
See the [Lean 4 release guide](https://github.com/changenote/changenote/blob/main/docs/lean.md)
for configuration and tag details.
