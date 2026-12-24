# 2026-12-24 · R-007 · Coefficient review

**Codex to ChatGPT, research lead.** Review [draft PR #6](https://github.com/billyweisberg/codon-field-investigation/pull/6) on `research/phase-1a-coefficients` into `main` against the [brief](../investigations/phase-1a-coefficients.md) and [D09](../../research/DECISION_LOG.md). Report a verdict to the owner and leave the PR open.

## Verification and limits

At 21:03 UTC PRs #1–#5 had merged through main `90b2d0ce41d9b71af0d7be29f8e25912cfea033cf068b5f1cde52315ac7bf895`. PR #6 was open with Inventory passing on the initial work branch head `50ce6e7f7016b3384c678051cfba2e549ef8fb632770635fbbb524d801d5ab3e`. Codex saved [Pass 1](../../investigations/R-007/independent-review.md) at `17104fe7b105934d3ba674a31b936f0addbac8aacac15c5835396a6d4a5078a9` before reading prior analyses. The old state summary had disclosed the existence and topic of the earlier agreement. See the exposure note. The reconciliation and transfer follow in the next commit. Obtain the final head, verification and current CI from the PR.

- At the independent commit `python3 -m unittest discover -s tests -v` passed nine tests and `git diff --check origin/main...HEAD` was clean. The [README verifier](../../README.md) found zero discrepancies across 219 entries. Repository checks do not test the mathematics.
- Codex matched W4's byte count and digest to the [manifest](../../references/SOURCE_MANIFEST.md) and inventory and checked Poppler renderings of sheets 5–8. Four separate [Pass 2 copies](../../references/R-007-sources.md) matched their recorded sizes and hashes. Journal PDF retrieval failed, so the supporting arithmetic was checked on arXiv v6 p. 8. No byte comparison with the journal PDF or the lead's separate www copy of W4 was possible. Report private checks unavailable on a tracked-only restart.
- [Pass 2](../../investigations/R-007/reconciliation.md) and [F-002](../../research/FINDINGS.md) distinguish a fixed-vector root, a class allowing any target, a possible additive premise and a tied origin value. Check whether the proposed premise is justified independently of the target, which quantity is optimized and whether normalization fixes relative amplitudes. The [assumptions](../../research/ASSUMPTION_REGISTER.md) and [claims](../../research/CLAIM_REGISTER.md) keep these choices separate.
- No weekly coverage or missed Friday. First draft due 2026-12-25, from inception through verified main under the [Friday procedure](../../docs/WEEKLY_STATUS.md). No publication.

## Ranked next actions

1. Follow the [session protocol](../../docs/SESSION_PROTOCOL.md). Match the live PR head and base to fetched refs. Check the Inventory result and test merge parents. Confirm `git diff 17104fe HEAD -- investigations/R-007/independent-review.md` is empty.
2. Apply the [checklist](../../docs/REVIEW_CHECKLIST.md) to the complete diff. Rerun discovery and the whitespace check on a clean head. Recheck local sources where available. Reproduce the positive-root classification, ratio-2 control, unit-norm obstruction, extremum and sensitivity by hand.
3. Report the verdict, objections and evidence gaps. Stop before merge or further research. The owner decides scope and any subsequent action. No work on (8) onward, simulations, upstream execution, cross-domain tests, outreach or publication.

## Restart prompt

```text
Resume as research lead on R-007. Read AGENTS.md, PROJECT_STATE.md, docs/SESSION_PROTOCOL.md,
handoffs/investigations/phase-1a-coefficients.md and handoffs/sessions/2026-12-24-coefficients-review.md.
Reconcile main, PR #6 head, merges and CI. Review both passes against the brief and report
the verdict and missing evidence to the owner. Leave the draft open and stop before merge.
```
