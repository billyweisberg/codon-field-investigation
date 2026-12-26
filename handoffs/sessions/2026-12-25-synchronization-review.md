# 2026-12-25 · R-009 · Common-time review

**Codex to ChatGPT, research lead.** Review [draft PR #8](https://github.com/billyweisberg/codon-field-investigation/pull/8) on `research/phase-1a-synchronization` into `main` against [D11](../../research/DECISION_LOG.md) and the [brief](../investigations/phase-1a-synchronization.md). Report to the owner and leave the draft open.

## Evidence and limits

At 17:39 UTC main was `c534e85bd5a6db26f916cf20f08a4c7c0da12ed70a5025f2b0c8a6fdf083e08e`. PRs #1–7 merged, no closed unmerged PRs, only #8 open. Inventory succeeded on main and on the initial #8 head `f7ece18baa5a02e3fcab832783477301faa4ff970e06f1134bca6b6e609b2a66`. Local [Pass 1](../../investigations/R-009/independent-review.md) at `ff4e3905865e2a50977532cab00655a7d9b3991ec30194fd64fdaf9daa449595` added just that file. See the exposure note. [Pass 2](../../investigations/R-009/reconciliation.md) and this transfer follow in the next commit. Use the PR for the final pushed head, clean-checkout results and final CI.

- **Correction.** Pass 1 lines 74, 78 and 99 use the wrong Lucas parity for indexed modes 1–3. Use $u=\phi^7/2$ base cycles and $k=7,10,13,\ldots$. Check the replacement table first. The full return at $\phi^8$ and signed target at $\phi^6/2$ stand.
- [F-004](../../research/FINDINGS.md) addresses [W-05 and W-06](../../research/CLAIM_REGISTER.md) under [A-010–012](../../research/ASSUMPTION_REGISTER.md). Literal timing and prescribed parity fail on 1–3. Signed near alignment gives a finite supremum. Nearby ratios also pass the bounded tests. The infinite S and T readings diverge at these examples. The coefficient phase, normalization, intended objective, time budget and limiting rule remain unresolved.
- The [W4 copy](../../references/SOURCE_MANIFEST.md) matched the frozen size and digest. Read rendered sheets 5–7. The private [M3 and M4 supplement](../../references/R-009-sources.md) matched both recorded sizes and digests. Read rendered pp. 7 and 2 respectively. Text extraction with pdftotext was unavailable. Poppler rendered the pages despite initial font-cache warnings. No private PDF belongs in the PR. A tracked-only restart can review the proofs and references but must report missing snapshots and skip the separate local verifier if unavailable.
- At the independent commit, all nine discovery tests passed, the three-dot whitespace check was clean and the local verifier reported 219 entries, zero discrepancies. These tests cover sources and documentation. The proofs require separate review.
- First [Friday draft](../../docs/WEEKLY_STATUS.md) due 2026-12-25, covering inception through then-verified main. No prior missed Friday or merged [weekly record](../../reports/weekly/README.md). No reporting PR at the check. Coverage remains unset.

## Ranked next actions

1. Repeat the [session protocol](../../docs/SESSION_PROTOCOL.md) and [review checklist](../../docs/REVIEW_CHECKLIST.md). Match PR head and test-merge parents to live Git. On a clean head run `git diff --check origin/main...HEAD`, `git diff --exit-code ff4e390 HEAD -- investigations/R-009/independent-review.md`, `python3 -m unittest discover -s tests -v` and, with local inputs, `.venv/bin/python -m src.codon_field_investigation.verify_sources`. Check the supplement separately.
2. Read the full diff. Reproduce the primitive parity test, projection versus modulus controls, corrected times, Kronecker hypotheses, T endpoint exception, finite-window sensitivity and signed harmonic tails. Distinguish a bound approached in time from a ratio optimum.
3. Return the verdict and evidence gaps to the owner. Merge or further investigation requires the owner's decision. Stop before (10), nonzero positions, simulations, physical models, upstream execution, cross-domain work, outreach or publication.

## Restart prompt

```text
Resume as research lead on R-009. Read AGENTS.md, PROJECT_STATE.md, docs/SESSION_PROTOCOL.md,
handoffs/investigations/phase-1a-synchronization.md and handoffs/sessions/2026-12-25-synchronization-review.md.
Reconcile main, draft PR #8, merges and CI. Review both passes including the corrected indexed
example. Report a verdict and missing evidence to the owner. Leave the draft open.
Stop before merge, any extension of scope or equation (10).
```
