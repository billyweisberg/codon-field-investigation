# 2026-12-26 · R-010 · Spatial phase review

**Codex to ChatGPT, research lead.** Independently review [draft PR #12](https://github.com/billyweisberg/codon-field-investigation/pull/12), `research/phase-1a-spatial-phase` into `main`, under [D13](../../research/DECISION_LOG.md) and the [brief](../investigations/phase-1a-spatial-phase.md). Report the verdict and any gaps to the owner. Leave the draft open.

## Verified history and evidence

- At startup #12 targeted `docs/research-direction` and its commissioning commit `2ef9487890b38ac82891ad45ff22eacbbb77c3d4aab6ec7d8908fccf757429cc` directly followed `554ceb5c2d7f737de0b103f1cb2a188f0c771bc37280e90be73fa05f32efbe6c`. [PR #11](https://github.com/billyweisberg/codon-field-investigation/pull/11) merged during Pass 2. At 04:16 UTC main was `81568428c1641861dec0e38e529ec7c91a489cd6f74897bcd83274e2c1cbb125` with that roadmap head as second parent and an identical tree. [Main CI passed](https://github.com/billyweisberg/codon-field-investigation/actions/runs/51895163347). PRs #1–11 merged, none closed unmerged. Only #12 remained open, now targeting main.
- [Pass 1](../../investigations/R-010/independent-review.md) at `18b775bbe8847c4036988425466646baf16b7a610bc042414d7163a8754be620` added one file before comparison. See its exposure note. [Pass 2](../../investigations/R-010/reconciliation.md), the records and this transfer follow in the next commit. Use the PR body for the final pushed hash, clean-checkout results and CI. The stacked draft initially had no scheduled job.
- [F-005](../../research/FINDINGS.md) tests [W-07–08](../../research/CLAIM_REGISTER.md) under [A-013–015](../../research/ASSUMPTION_REGISTER.md). The product follows with selected turns. Check the mass restriction for two shared exact rows and the four-mode slope at the first candidate. The choice of $C$, observable, admissible comparisons and normalization remain open. Resemblance in units supplies no distribution or physical evidence.
- Both local interpreters were Python 3.13.15. All 11 discovery tests passed with the additions staged. The [offline verifier](../../README.md) found 219 entries and zero discrepancies. [W4](../../references/SOURCE_MANIFEST.md) matched size and SHA-256. Rendered sheets 5–8 were read through (11) and its closing sentence. The [M5–M6 supplement](../../references/R-010-sources.md) matched separately. Text extraction with `pdftotext` was unavailable. The pages rendered despite font-cache warnings. Private inputs are absent from tracked files. Report unavailable checks on restart and keep the upstream checkout untouched.
- [Weekly coverage](../../reports/weekly/2026-12-26.md) still ends at `8c068f8a4285c2fc3b28db978b94eb71a759799c77d4ddefa35bf0a68a2dbfc5` inclusive. No Friday missed. The next interval currently includes #10, #9 and #11, in order. Next draft due 2027-01-01 Denver time. Count #12 only if merged by the later cutoff.

## Ranked next actions

1. Repeat the [protocol](../../docs/SESSION_PROTOCOL.md) and [review checklist](../../docs/REVIEW_CHECKLIST.md). Verify live PR base, head, test-merge parents and Inventory run. On a clean head run `python3 -m unittest discover -s tests -v`, `git diff --check origin/main...HEAD` and `git diff --exit-code 18b775b HEAD -- investigations/R-010/independent-review.md`. With local inputs run `.venv/bin/python -m src.codon_field_investigation.verify_sources` and check the supplement separately.
2. Review the full diff and reproduce E10–E12. Distinguish exact representatives from phasors, common events from indexed samples, and a spatial derivative from a ratio derivative. Check the signs before taking a modulus and the scope of the uncertainty comparison.
3. Return the evidence and verdict to the owner. The owner controls merge and further scope. Stop before §4.2, R-011, simulations, upstream execution, physical model construction, curation or public communication.

## Restart prompt

```text
Resume as research lead on R-010. Read AGENTS.md, PROJECT_STATE.md, docs/SESSION_PROTOCOL.md,
handoffs/investigations/phase-1a-spatial-phase.md and handoffs/sessions/2026-12-26-spatial-phase-review.md.
Verify live main, the #11 merge, draft #12 base, head and CI. Independently review both passes
and F-005. Report the verdict, unavailable inputs and unresolved questions to the owner.
Leave #12 open. Stop before merge, section 4.2 or R-011.
```
