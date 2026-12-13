# Publication inspection

[workflow.yml](workflow.yml) is an inactive template outside `.github/workflows/`.
Use Linux with Bash, Git, gh, jq, standard coreutils, and `contents: read`.
Set `base-branch` to the remote branch you want to inspect, not a local working copy.

## Outputs and mock reports

Compare the mock reports for [partial publication](expected-success.json) and [a tag conflict](expected-conflict.json).
These are examples of the output contract, not observations of this repository or its active package versions.

Do not treat an API error as a missing release.
Inspection is advisory, not a reservation. Publication must repeat preflight and race checks.
This example does not authorize publication or prove production permissions.
See [Release safety](../../README.md#release-safety) before hosted validation or deployment.
