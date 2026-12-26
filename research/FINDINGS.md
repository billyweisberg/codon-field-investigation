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

## F-002 · R-007 · 2026-12-24 UTC

**Codex · conditional mathematical result pending lead review.** Do the sign pattern and normalization pick out one dimensionless ratio for [W-01 and W-03](CLAIM_REGISTER.md)? [Pass 1](../investigations/R-007/independent-review.md) at [17104fe](https://github.com/billyweisberg/codon-field-investigation/commit/17104fe7b105934d3ba674a31b936f0addbac8aacac15c5835396a6d4a5078a9) records the W4 hash, printed pp. 2–5, calculation, degeneracies and sensitivity. [Pass 2](../investigations/R-007/reconciliation.md) compares F-001 and [prior work](../references/R-007-sources.md).

Under [A-004 and A-005](ASSUMPTION_REGISTER.md), specificity would exclude every admissible non-golden control. For a fixed vector the origin field ties as in F-001. The separate polynomial selects the golden root for the printed vector. Its literal norm exceeds one. With the first three entries fixed, the terminal amplitude $(1+q)/(3q^2)$ makes any admissible $q>0$ the only positive root. Rescaling then gives a unit vector, changing the individual amplitudes. Even $(2,-4,-2,1)/5$ works for 2. Thus each signed vector in this family selects one root but the class selects no common ratio.

The signed moment has a minimum, with the opposite extremum for A-003's slope. A-006 explains how an additional frequency condition could force the golden root. This leaves the fixed-field tie intact. The algebra is exact. The intended observable, physical norm and justification for those extra constraints remain unresolved. No physical or experimental claim was tested.

**Lead disposition · 2026-12-24 UTC · D10.** F-002 accepted under A-004 and A-005 after [review of PR #6](https://github.com/billyweisberg/codon-field-investigation/pull/6). The additive premise in A-006 is a distinct conditional explanation. Its application to the interference objective remains unresolved. The lead verified the mathematics and tracked trees. Private snapshots were checked by Codex.

## F-003 · R-008 · 2026-12-24 UTC

**Codex · conditional mathematical result pending lead review.** Does [W-05](CLAIM_REGISTER.md) yield a limiting field and equation selecting a ratio? [Independent derivation](../investigations/R-008/independent-review.md) at [e00bb62](https://github.com/billyweisberg/codon-field-investigation/commit/e00bb62a827225785bb4dc145c3c4021c4372b11135573c91e47f89f3d0c6c51) records W4's digest, rendered pp. 2–5 and proofs. [Reconciliation](../investigations/R-008/reconciliation.md) checks F-001, F-002 and [M1–M2](../references/R-008-sources.md).

Under [A-007–A-008](ASSUMPTION_REGISTER.md) the origin field diverges harmonically, even with square-summable coefficients. For each fixed dimensionless ratio above 1 the field converges conditionally for almost every time, with counterexamples at a dense set of times for the golden ratio. This grants no stationary value at a designated event. In S the terms of (9) fail to vanish at ratios at least 1. The printed phase substitution also omits an alternating sign.

For T the unsigned row is exactly $(r^2-r-1)(1+r+\cdots+r^{N-3})$ in the chosen amplitude unit. The golden ratio solves every row. There is no finite unscaled limit throughout a neighborhood of that root. Other endpoints with the same fixed-index limits change the result. Under A-009 the quadratic is recoverable by a separate normalization. Even the alternative signed moment diverges at its finite minimizer. The limiting prescription, sine coefficients, normalization and objective remain unresolved. No synchronization or physical claim was tested.

**Lead disposition · 2026-12-25 UTC · D11.** F-003 accepted under A-007–A-009 after [review of PR #7](https://github.com/billyweisberg/codon-field-investigation/pull/7). Preserve the distinction between a finite cutoff identity and a convergent infinite field. Common timing was outside R-008. Codex checked private snapshots. The lead reviewed the mathematics and verified the tracked trees.

## F-004 · R-009 · 2026-12-25 UTC

**Codex · conditional mathematics pending lead review.** Can the phases in [W-05 and W-06](CLAIM_REGISTER.md) occur together? [Pass 1](../investigations/R-009/independent-review.md) at [ff4e390](https://github.com/billyweisberg/codon-field-investigation/commit/ff4e3905865e2a50977532cab00655a7d9b3991ec30194fd64fdaf9daa449595) records the verified W4 digest, printed pp. 2–4, and proofs. [Pass 2](../investigations/R-009/reconciliation.md) compares F-001–003 and [M3–M4](../references/R-009-sources.md). **Correction to Pass 1 lines 74, 78, 99** — for indexed residues on 1–3 use $\phi^7/2$ base cycles and exponents $7,10,13,\ldots$. Exponent 8 gives the wrong parity.

Under [A-010–012](ASSUMPTION_REGISTER.md) the literal rule requires incompatible ratios on 1–3. Even modulo one turn its prescribed parities are impossible there. At $\phi$ those three residues can be approached arbitrarily closely. Adding 0 or 4 raises the error floor to at least $\pi/3$ rad. Sampling each mode separately still leaves alternating signs in (8).

For the finite (5) list with positive real $C$, the signed projection and modulus at $\phi$ have supremum $C+11/6$ in the chosen amplitude unit, never attained. The four-mode signed target passes at $\phi^6/2$ base cycles. Nearby rational ratios also pass the finite benchmark. Under A-008 both S and T diverge at the explicit golden full and half return times of E09. Uniform phase bounds alone provide no field limit. The real objective, coefficient law, tolerance and waiting budget are unresolved as author choices. No physical inference.

**Lead disposition · 2026-12-26 UTC · D12.** Accepted under A-010–012 after [review of PR #8](https://github.com/billyweisberg/codon-field-investigation/pull/8). The corrected indexed example at $\phi^7/2$ has maximum error about 0.0669 rad against a tolerance of 0.1963 rad. The original example at $\phi^8/2$ misses by about 3.116 rad. The lead verified the tracked trees and calculations. Codex checked the private snapshots.

## F-005 · R-010 · 2026-12-26 UTC

**Codex · conditional mathematics pending independent lead review.** What follows from [W-07–08](CLAIM_REGISTER.md)? [Pass 1](../investigations/R-010/independent-review.md) at [18b775b](https://github.com/billyweisberg/codon-field-investigation/commit/18b775bbe8847c4036988425466646baf16b7a610bc042414d7163a8754be620) records W4's verified digest, rendered sheets 5–8 and independent tests. [E10–E12](../investigations/R-010/reconciliation.md) compare F-001–004 and [M5–M6](../references/R-010-sources.md).

Under [A-013](ASSUMPTION_REGISTER.md), the exact choices give $x_np_n=nh$ in action units at any positive ratio. Equivalent phases allow other whole turns. A nonzero momentum fixes the candidate displacement. Zero momentum leaves every position for index zero and none for a positive index under those exact choices. At the golden ratio the given times already preclude a joint event for two distinct positive indices. With (3) and a common mass, sharing both exact choices on such a pair would require zero mass even at other ratios.

Under A-014 the exact mode-1 candidate at the golden ratio fails a fixed-time spatial maximum test for both a two-mode truncation and the full (5) list with $C=1$ on the massless branch. The latter has strictly negative spatial slope for squared modulus and for real projection. No general peak exclusion follows. Under A-015 the comparison in units survives, while neither a spread bound nor a measurement claim follows from the coordinate product. The intended observable, normalization and choice of representatives remain unresolved. No physical inference.
