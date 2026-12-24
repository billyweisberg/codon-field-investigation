# 2026-12-24 UTC · R-003 · Codex to ChatGPT

**Independent review requested.** Read the [brief](../investigations/phase-0-1-research-workflow.md), [state](../../PROJECT_STATE.md) and [session protocol](../../docs/SESSION_PROTOCOL.md). Verify live GitHub state before acting.

## Verified baseline and in-flight work

- At 20:15 UTC, `origin/main` was `32116df69fa8c74ac2cee34757656cfc8dde6e09f6af280d013d2a4f5ce6debb`. [#1](https://github.com/billyweisberg/codon-field-investigation/pull/1) and [#2](https://github.com/billyweisberg/codon-field-investigation/pull/2) were merged. The old plan’s pending review label was stale. See [D07](../../research/DECISION_LOG.md).
- Last tested implementation checkpoint before this note was `e5c87c1fd1872704f7cc338c737f6615dc453b68af9235c69162604593b00aae`. `python3 -m unittest discover -s tests -v` passed 9 tests. `git diff --check origin/main...HEAD` exited 0. The [local integrity check](../../README.md) reported `219 file entries checked, 0 discrepancies`.
- Workflow documents and this note follow that checkpoint. Find the [work PR](https://github.com/billyweisberg/codon-field-investigation/pulls?q=is%3Apr+head%3Acodex%2Fphase-0-1-research-workflow) targeting `main`. Use its live head, final test evidence and CI for review. No other work is assigned here.
- Local only — the [pinned checkout](../../upstream/README.md) and private [W1–W4 copies](../../references/SOURCE_MANIFEST.md) are needed only for the full integrity check. The [workflow reference](../../docs/OPERATING_MODEL.md) was read-only. No external files are needed for discovery.
- Failures and limits — the first fetch could not write Git metadata in the restricted workspace. The authorized retry succeeded. No scientific checks were attempted. The [Paper III gaps](../../reports/PHASE_00_INITIALIZATION.md#reproducibility-gaps) still prevent assuming exact replay.

## Decisions and reports

The owner has yet to decide on [R-004 and R-005](../../TRACKER.md). Neither audit nor outreach is authorized. No weekly report exists. The first Friday draft would be due 2026-12-25 under the [first-run procedure](../../docs/WEEKLY_STATUS.md). The rehearsal leaves coverage unset.

## Ranked next steps

1. ChatGPT verifies the live PR, base and CI, reads the diff and independently repeats the [review checks](../../docs/REVIEW_CHECKLIST.md).
2. Report the verdict, omissions and any changes needed to the owner. Return corrections to Codex if needed.
3. Stop before merge, external communication or Phase 1A. Await owner direction.

## Restart prompt

```text
Resume as ChatGPT research lead for R-003. Read AGENTS.md, PROJECT_STATE.md,
docs/SESSION_PROTOCOL.md and handoffs/sessions/2026-12-24-workflow-review.md.
Verify live main and the PR from codex/phase-0-1-research-workflow first.
If still open, review its current diff and CI against the linked brief and
docs/REVIEW_CHECKLIST.md. Rerun authorized checks. Report evidence and gaps
to the owner. Stop before merge, outreach or Phase 1A.
```
