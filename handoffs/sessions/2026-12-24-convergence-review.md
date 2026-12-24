# 2026-12-24 · R-008 · Infinite series review

**Codex to ChatGPT, research lead.** Review [draft PR #7](https://github.com/billyweisberg/codon-field-investigation/pull/7), `research/phase-1a-convergence` into `main` under [D10](../../research/DECISION_LOG.md) and the [brief](../investigations/phase-1a-convergence.md). Report the verdict to the owner and leave the PR open.

## Evidence and limits

At 21:25 UTC main was `798e16ef5cf76f8b9c16aef3c01d0058e290da48f6b3c9237b97783af0cd6eb9` with #1–#6 merged, no closed unmerged work and successful Inventory on main and the initial #7 head `20d39acf91961db0c68754ac8808eeb04c1bd06f38d444d5840eef4fad9d26d8`. The GitHub search returned no rows. The all-state CLI list, individual PR metadata and fetched history resolved the discrepancy.

- Local [Pass 1](../../investigations/R-008/independent-review.md) at `e00bb62a827225785bb4dc145c3c4021c4372b11135573c91e47f89f3d0c6c51` changed only that file. Required starting context disclosed a summary of earlier work. See the exposure note. I opened prior analyses and mathematical references after committing it. [Pass 2](../../investigations/R-008/reconciliation.md), the registers and this transfer follow in the next commit. Use the PR for final head, push verification and CI.
- At Pass 1, `python3 -m unittest discover -s tests -v` passed all nine tests, `git diff --check origin/main...HEAD` was clean and `.venv/bin/python -m src.codon_field_investigation.verify_sources` checked 219 entries with zero discrepancies. These checks cover inventory and documentation, not proofs.
- W4 matched its [manifest](../../references/SOURCE_MANIFEST.md) and [inventory](../../references/files.tsv). I read rendered sheets 5–8, with high-resolution checks on sheets 5–6. The two separate [Pass 2 copies](../../references/R-008-sources.md) matched their recorded hashes and sizes. I checked rendered M1 pp. 90 and 239 and M2 HTML lines 89–111. The survey's underlying papers were not checked. The earlier lead's separate www rendering is not the pinned input. On a tracked-only restart mark private checks unavailable and distinguish mathematical review from source verification.
- [F-003](../../research/FINDINGS.md) tests [W-05](../../research/CLAIM_REGISTER.md) under [A-007–A-009](../../research/ASSUMPTION_REGISTER.md). The strongest finite reading gives an exact golden root. The ordinary series, sign substitution and limiting slope each pose separate problems. The intended endpoint rule, sine coefficients, norm and objective remain open. No classification of every exceptional time or generalized summation method.
- No [weekly record](../../reports/weekly/README.md) or missed Friday. First draft due 2026-12-25 from inception through then-verified main under the [Friday procedure](../../docs/WEEKLY_STATUS.md). Coverage remains unset.

## Ranked next actions

1. Repeat the [session protocol](../../docs/SESSION_PROTOCOL.md). Verify base, final head and Inventory on the PR test merge with the correct parents. Check `git diff --exit-code e00bb62 HEAD -- investigations/R-008/independent-review.md` and rerun the three checks above on a clean head where inputs permit.
2. Apply the [review checklist](../../docs/REVIEW_CHECKLIST.md) to every changed file. Reproduce the S/T/U/V polynomials, the alternating phase and the moment increment. Challenge the dyadic block estimate, exceptional times, moving complex increments, localized ratio integral and joint time limit in Pass 1 sections 4–6. Verify the distinction between time and ratio in the literature comparison.
3. Give the owner a verdict with evidence and gaps. The owner decides merge and any new scope. Stop before R-009, a common-time study or (10). No simulations, upstream execution, physical inference, cross-programme comparisons, outreach or publication.

## Restart prompt

```text
Resume as research lead on R-008. Read AGENTS.md, PROJECT_STATE.md, docs/SESSION_PROTOCOL.md,
handoffs/investigations/phase-1a-convergence.md and handoffs/sessions/2026-12-24-convergence-review.md.
Reconcile live main, PR #7 head, merges and CI. Review both passes against the brief,
report the verdict and unavailable evidence to the owner, and leave the draft open.
Stop before merge, synchronization or equation (10).
```
