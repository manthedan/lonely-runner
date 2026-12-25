#!/usr/bin/env bash
# Usage: last_green.sh WORKFLOW_FILE
#
# Print the commit of the workflow's last green push to main. A green push has
# checked everything at its commit, so CI needs to check only what differs from it.
# A failed or cancelled run is never the baseline, so its changes stay in the diff.
#
# Print nothing when everything must be checked: a manual or scheduled run, or no
# green push that is in this clone. Fail if GitHub does not answer.
set -euo pipefail
case "$GITHUB_EVENT_NAME" in push | pull_request) ;; *) exit 0 ;; esac
runs="repos/$GITHUB_REPOSITORY/actions/workflows/$1/runs?branch=main&event=push&status=success&per_page=1"
commit=$(gh api "$runs" --jq '.workflow_runs[0].head_sha // empty')
if [[ -n "$commit" ]] && git cat-file -e "$commit^{commit}" 2>/dev/null; then
  echo "$commit"
fi
