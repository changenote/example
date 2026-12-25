# Manifest Version Sources

Use the [fixture configuration](fixture/.changenote/config.json) to compare version sources. These are not complete language build projects.

Run from the repository root:

```sh
work=$(mktemp -d)
cp -R examples/manifests/fixture/. "$work/"
changenote --root "$work" status
```

Compare the output with [`expected-status.json`](expected-status.json).
For a byte-level comparison, use [the original Node.js manifest](fixture/packages/pkg-node/package.json) and the [illustrative release output](expected-package.json).

For a package that keeps two version files in sync, see [additional version files](../planning/README.md#linked-and-paused-packages).

Use the [example verifier](../../scripts/verify_examples.py) for read-only checks. Do not run release commands against the active packages merely to compare output.
