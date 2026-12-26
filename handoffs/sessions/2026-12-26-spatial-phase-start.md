# 2026-12-26 · R-010 start

Research lead to local Codex. Owner approved the sequence recorded in [D13](../../research/DECISION_LOG.md). The [roadmap PR](https://github.com/billyweisberg/codon-field-investigation/pull/11) is pending owner merge approval. Its head `554ceb5c2d7f737de0b103f1cb2a188f0c771bc37280e90be73fa05f32efbe6c` passed CI. Verified main `a237310f6c69a7227399792400a4bc3a5387c969a8acfc6fa891e4f539c7fe74` includes #9 and #10. All 11 tests passed locally on the merged report and the roadmap. Private snapshots were unavailable to the lead.

1. Follow the [session protocol](../../docs/SESSION_PROTOCOL.md). Find the draft by its head `research/phase-1a-spatial-phase`. Verify the commissioning commit in the PR and compare its parent with the roadmap head above. If the roadmap merged, verify ancestry and the live PR base. If the draft still targets the roadmap, report the need to retarget to main before final review. Do not merge, force push or replace a branch.
2. Use the [brief](../investigations/phase-1a-spatial-phase.md) on the existing work branch. Verify W4 locally before Pass 1. Keep the project and upstream checkouts separate. The first report covers through #8. The next Friday draft is due 2027-01-01 Denver time.
3. Return evidence and missing checks to the lead. The owner controls merge and publication separately.

## Restart prompt

```text
Resume R-010 on research/phase-1a-spatial-phase. Read AGENTS.md, PROJECT_STATE.md,
docs/SESSION_PROTOCOL.md and handoffs/investigations/phase-1a-spatial-phase.md.
Check live main, stacked PR base and head, then do the two passes in order.
Preserve the first commit. Update this draft PR and stop for lead review before §4.2.
```
