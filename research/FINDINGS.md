# Findings

Earlier provenance observations remain at [P-01–P-03](CLAIM_REGISTER.md) and in the [inventory report](../reports/PHASE_00_INITIALIZATION.md). Reference them by ID without duplicating or reclassifying them.

Use one stable `F-###` ID per local observation. Keep [attributed claims](CLAIM_REGISTER.md), [assumptions](ASSUMPTION_REGISTER.md) and [hypotheses](HYPOTHESIS_REGISTER.md) in their own registers.

- **Identity** — Date, work ID, observer, question and class. Label provenance or software observations separately from any later mathematical, computational or experimental result.
- **Evidence** — Source ID, revision, page or line, local commit or artifact, method, relevant register IDs and links to the underlying record.
- **Outcome** — Expected and observed result, units, uncertainty and scope. Distinguish a negative result from an inconclusive or blocked check.
- **Limits** — Contradictions, alternative readings, failed attempts, missing inputs and what remains untested. Link later corrections without erasing earlier results.

## F-001 · R-006 · 2026-12-24

Preliminary mathematical result by ChatGPT under A-001. The four-term field at zero position and time is invariant under changes of the frequency ratio. The positive polynomial root alone does not establish a preferred ratio. Pending source confirmation and independent review. See [derivation and limits](../investigations/R-006/origin.md).

**Independent check by Codex, 2026-12-24 UTC · pending lead review.** I verified [W4](../references/SOURCE_MANIFEST.md) by size and SHA-256 and checked printed pp. 2–5. The [independent derivation](../investigations/R-006/independent-review.md) records the exact digest, page locators, calculation before comparison and qualifications. The separate www rendering has no verified digest here.

For [W-01](CLAIM_REGISTER.md) under [A-001 and A-002](ASSUMPTION_REGISTER.md), a preferred ratio would have to outperform another admissible ratio. Instead the origin field is exactly $C-7/6$ in the chosen field units for all ratios. Its ratio derivative vanishes even though the sum in (5) generally does not. The factor $-i\omega_o t$ vanishes at the event.

Extending the quotient to zero time yields (7). Its positive root minimizes the signed frequency moment. Under A-003 it maximizes the initial time derivative of the field's imaginary part. Neither result selects an origin field value. The negative result is algebraic, with uncertainty in the intended objective and normalization. It does not resolve other observables or any physical claim.

**Lead disposition · 2026-12-24 UTC · D09.** Accepted under A-001 and A-002 in [PR #5](https://github.com/billyweisberg/codon-field-investigation/pull/5). The E03 moment interpretation requires zero position and zero time or the continued quotient there. Zero position alone leaves time-dependent phases. Codex checked the pinned PDF. The lead verified the derivation and tracked trees, without access to the private snapshot.
