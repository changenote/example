# pnpm and Bun releases

Compare the [pnpm](pnpm/fixture/) and [Bun](bun/fixture/) workspaces.
Look at how each lockfile represents local dependencies and package versions.
Verification must not run lifecycle scripts or pnpm hooks, or create `node_modules`.
All dependencies are local workspace links, so these tests need no registry access or populated dependency cache.

## Verify with a local CLI build

Use pnpm 12.21.0, Bun 1.4.4, uv, and a CLI build with pnpm and Bun support.
Other package-manager versions must accept the flags below and read the fixture lockfile formats.
The repository's older pinned CI CLI does not include this support; this verifier is a separate opt-in check.

With sibling `changenote` and `example` checkouts, run from the `example` root:

```sh
cargo build --locked --manifest-path ../changenote/Cargo.toml -p changenote
uv run --no-project python scripts/verify_package_managers.py --cli ../changenote/target/debug/changenote
```

The verifier runs `version` only in temporary copies. For a manual offline check, run the matching command in a disposable copy of the workspace:

```sh
pnpm install --lockfile-only --ignore-scripts --ignore-pnpmfile --offline --frozen-lockfile
bun install --lockfile-only --ignore-scripts --offline --frozen-lockfile
```

These fixtures do not prove Action staging, cache preparation, or hosted publication support.

Keep one Node.js lockfile per owning directory. Migrate binary `bun.lockb` files to text `bun.lock` before versioning.
