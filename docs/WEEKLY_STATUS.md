# Friday draft procedure

The research lead prepares a draft for the owner on Friday. No scheduling, posting or external tracker updates. A rehearsal changes no records.

1. Follow the [session protocol](SESSION_PROTOCOL.md). Check [state](../PROJECT_STATE.md) against the last actual [weekly record](../reports/weekly/README.md). Freeze the fetched `origin/main` commit as `end`. Use the previous report’s full covered SHA as `start`. If records disagree or ancestry fails, reconcile history before claiming coverage.
2. Review the **entire** interval, including missed Fridays. Use the actual draft date and identify missed weeks. Never backdate or use a rolling seven-day window.

```sh
end=$(git rev-parse origin/main)
# First run only, with no prior report. Include history from the root.
git log --first-parent --reverse --format='%H %s' "$end"
# Later runs only, with start set to the prior covered commit.
git merge-base --is-ancestor "$start" "$end" &&
  git log --first-parent --reverse --format='%H %s' "$start..$end"
```

3. Match the commits to merged PRs targeting main. Read the diffs and underlying evidence. Include direct changes and squash merges, count each change once and flag reversions. Check the [tracker](../TRACKER.md), [findings](../research/FINDINGS.md) and [decisions](../research/DECISION_LOG.md). If nothing landed, say so.
4. List open PRs and their latest check results separately at drafting time. Use the [template](templates/weekly-update.md). Link every substantive item to a PR, commit or specific record. Keep pending work out of completed work. Describe inventory limits separately from scientific findings.
5. For an actual draft, save the [weekly record](../reports/weekly/README.md) and update state in the same change with its link, real date and full `end` SHA. Coverage stops at that commit even if main moves. The next run uses the last merged record. A dry run, empty template or pending report never advances coverage.

## After owner review

Keep this report as the technical record. For an X update, follow the [public writing rules](PUBLIC_WRITING.md) and [private review](templates/public-review.md). Write separately outside Git. A report never doubles as approved social copy. Record published links and corrections separately from the coverage cutoff.
