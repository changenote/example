# Blood package releases

Use changenote [0.17.0](https://github.com/changenote/changenote/releases/tag/v0.17.0) or later.
The CLI reads `package.blood` without running Blood. The older CLI revision in
[this repository's CI](../../.github/workflows/ci.yml) does not support this format.

Run the examples from the `example` repository root.

## Try one package

Copy only the [root package](fixture/package.blood) and its source.
`init` uses the existing version without changing the manifest or creating `VERSION`.

```sh
single=$(mktemp -d)
cp -R examples/blood/fixture/package.blood examples/blood/fixture/src "$single/"
changenote --root "$single" init --name demo --version-file package.blood
changenote --root "$single" add greeting --minor demo -m "Add a greeting."
changenote --root "$single" status
```

The plan takes `demo` from `0.1.0` to `0.2.0` with tag `v0.2.0`.

## Inspect a workspace

The [configuration](fixture/.changenote/config.json) lists `demo`, `cli`, and
`helper` explicitly. Changenote does not discover members from
[workspace.blood](fixture/workspace.blood). Its `toolchain` selects the compiler,
not a package release version.

```sh
work=$(mktemp -d)
cp -R examples/blood/fixture/. "$work/"
changenote --root "$work" status
```

Compare the output with [expected-status.json](expected-status.json).
The [sample changenote](fixture/.changenote/sample.md) requests a minor release
only for `helper`. Its tag is `changenote/helper@v0.2.0`.
The [CLI package](fixture/apps/cli/package.blood) depends on `helper` but stays
at `0.1.0`. Changenote does not update dependency declarations or `package.lock`.

## Verify the release

With uv and Python 3.11 or later, run the verifier with CLI 0.17.0
without changing your installed CLI:

```sh
uv run --no-project --with changenote==0.17.0 python scripts/verify_blood.py --cli changenote
```

The verifier runs `version` only in a temporary copy. It compares the
[helper manifest](fixture/pkg/helper/package.blood) with the
[expected output](expected-package.blood), checks the changelog and removal
of the changenote, and verifies that a second run changes nothing.

To test the sample code separately, use the workspace copy above with
Blood 0.0.22 installed:

```sh
(
  cd "$work" || exit 1
  export BLOOD_OFFLINE=1 BLOOD_TOOLCHAIN_AUTO=0
  blood check && blood test
)
```

See the [Blood release guide](https://github.com/changenote/changenote/blob/main/docs/blood.md)
for version groups, additional outputs, and custom tags.
