"""Verify the Blood workspace release only in a disposable copy."""

import argparse
import json
import shutil
import tempfile
from pathlib import Path

import verify_examples


def verify(binary):
    folder = verify_examples.ROOT / "examples/blood"
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp) / "fixture"
        shutil.copytree(folder / "fixture", work)

        def run(command):
            result = verify_examples.command([str(binary), command], work)
            return json.loads(result.stdout)

        before = verify_examples.snapshot(work)
        plan = json.loads((folder / "expected-status.json").read_text())
        assert run("status") == plan
        assert run("doctor")["passed"]
        assert verify_examples.snapshot(work) == before, "Preview changed files"

        manifest = "pkg/helper/package.blood"
        expected = before.copy()
        del expected[".changenote/sample.md"]
        expected[manifest] = (folder / "expected-package.blood").read_bytes()
        assert expected[manifest] == before[manifest].replace(
            b'version: "0.1.0"', b'version: "0.2.0"', 1
        )
        expected["pkg/helper/CHANGELOG.md"] = (
            b"## 0.2.0\n\n### Minor Changes\n\n- Add the double function.\n\n"
        )

        assert run("version") == plan
        assert verify_examples.snapshot(work) == expected, "Unexpected release files"
        assert run("status") == []
        assert run("version") == []
        assert verify_examples.snapshot(work) == expected, "Empty release changed files"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", required=True, help="CLI with package.blood support")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization to enable verification checks")
    executable = shutil.which(args.cli)
    if executable is None:
        parser.error("CLI executable was not found")
    before = verify_examples.snapshot(verify_examples.ROOT)
    verify(Path(executable).resolve())
    assert verify_examples.snapshot(verify_examples.ROOT) == before, (
        "Verifier changed the example repository"
    )
    print("Verified the Blood workspace in a temporary copy; only helper was released.")


if __name__ == "__main__":
    main()
