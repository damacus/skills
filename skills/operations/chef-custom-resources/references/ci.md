# Cookbook PR checks

Use Swamp first, including for a single PR. One coordinator watches
up to 20 reviewed heads per batch. From the trusted
[meta checkout](https://github.com/sous-chefs/meta) when it includes
`workflows/workflow-cookbook-ci.yaml`, validate the workflow and pass
each full reviewed SHA. Replace the example before running.

```sh
swamp workflow validate cookbook-ci &&
  swamp workflow run cookbook-ci --json \
    --input 'prs:json=["nfs#185@bbcceef3bc13229da545f0120b13cbb9fee45212"]' \
    > .swamp/cookbook-report.json &&
  jq -ce '.jobs[].steps[].outputs.stdout | fromjson' .swamp/cookbook-report.json
```

Check workflow success first. Read each step's `outputs.stdout` as JSON.
Swamp success means the report ran. Only `passed` means GitHub reported
passing checks and a successful PR run of `ci.yml` at the reviewed head.
It grants no approval.

- For `pending`, resubmit only outstanding refs to Swamp. Its five-minute
  event window expiring is normal. Keep the same watcher for long matrices.
  Return retried jobs to Swamp. Stop watching superseded heads.
- For `head-changed`, inspect the new diff and renew review.
- For `failed`, isolate the first failing job with `gh pr checks`.
  While a run is active, use the skill's `bin/gh-ci-job-logs` with the run
  URL. If logs are unavailable, use `gh run view --job ID --log` after
  completion. Retry only confirmed transient failures once the run finishes.
  Reproduce code failures on the affected platform.
- Leave excluded, closed and merged PRs alone. Treat missing reports,
  API errors and ambiguous results as unverified.

Do not use `gh pr checks --watch`, `gh run watch`, timed status loops
or parallel agent watchers. One-off reads for diagnosis and final
verification are fine. If Swamp or its workflow is unavailable, record
the error and run `ruby scripts/pr-check.rb 'cookbook#number@sha'`
from meta. Without the helper, use `gh pr checks` and
`gh event listen` for check-suite completion or head changes. Recheck
after events and timeouts because a suite can finish before the whole
matrix or while the listener is disconnected.

Before an authorised merge, check the live head, base, required checks,
full CI workflow, unresolved threads and review decision. Match the
reviewed SHA at merge time. Never infer release approval from green CI.
When releases are held, confirm the release PRs remain open with
auto-merge disabled and published versions unchanged.
