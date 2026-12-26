# Assumption register

Use one stable `A-###` ID per premise in approved work. Link relevant [claims](CLAIM_REGISTER.md), [hypotheses](HYPOTHESIS_REGISTER.md) and [findings](FINDINGS.md). Never supply a missing premise on an author’s behalf.

| Field | Record |
|---|---|
| Origin | Author-stated, local choice or unresolved requirement. Give the [source](../references/SOURCE_MANIFEST.md), revision and page or line, or link the local decision. |
| Scope | Exact premise, domain, units, boundary conditions, uncertainty and affected claims or steps. |
| Sensitivity | What changes if the premise fails? Preserve contrary evidence and alternative readings. |
| Status | Open, supported within stated limits, disputed or superseded. Give date, basis and successor ID where applicable. |

## Future equation records

Only after approval, keep equation records with their investigation under `investigations/<work-id>/`. Assign a stable local ID and link premise IDs. Use three separate fields.

1. **Source notation** — Give the exact source revision, rendered page, printed equation label or line and symbol definitions. Preserve original notation, units and visible ambiguities within rights limits. Mark illegible or missing text.
2. **Alternative readings** — Attribute each suspected error or proposed correction, give its rationale and effect, and leave uncertainty explicit. Preserve the source field unchanged.
3. **Independent derivation** — Identify the local author, premises, chosen reading, steps, checks and failures. Link any local finding. Leave unattempted work marked as such.

## A-001 · R-006 · 2026-12-24

Local reading of W-01. Hold the four coefficients, including C, fixed while varying the frequency ratio. Revisit if the source prescribes ratio-dependent normalization. See [derivation and limits](../investigations/R-006/origin.md).

**Status after the independent check** — Supported as a conditional reading of [W4](../references/SOURCE_MANIFEST.md), printed pp. 2–4. The finite list is explicit, its normalization unresolved. A common constant rescaling leaves [F-001](FINDINGS.md) unchanged. A ratio-dependent list requires a new derivative. See [normalization](../investigations/R-006/independent-review.md#normalization-and-decision-test).

## A-002 · R-006 · 2026-12-24

Local comparison domain for [W-01](CLAIM_REGISTER.md) and [F-001](FINDINGS.md). Compare positive dimensionless ratios at the same event, with fixed positive base angular frequency, mass held constant and finite phases. W4 pp. 2 and 5 motivate two readings. Vary momenta according to (3) where real, or hold them fixed as a formal derivative. Enforcing both conditions can remove the freedom to compare ratios. Supported for the [conditional test](../investigations/R-006/independent-review.md#test-family-and-domain). W4 does not define an optimization interval here.

## A-003 · R-006 · 2026-12-24

Local alternative for [F-001](FINDINGS.md). Use real fixed coefficients and W4's phase convention on pp. 2–3 to compare the initial time derivative of the imaginary part at zero position (field units per time). A global sign reversal reverses that extremum while preserving the field magnitude. This [alternative objective](../investigations/R-006/independent-review.md#what-the-polynomial-can-measure) is illustrative. Its relevance to the authors' interference criterion is unresolved.

## A-004 · R-007 · Fixed real vectors · 2026-12-24

Local extension of A-001 and A-002 for [W-01 and W-03](CLAIM_REGISTER.md). Use four finite real amplitudes in common units and a dimensionless positive trial ratio. Keep each vector fixed within a comparison. Treat the sum in [W4](../references/SOURCE_MANIFEST.md) printed p. 3 (5) at zero position and time as a separate constraint. [Pass 1](../investigations/R-007/independent-review.md) counts roots before any restriction to real momenta or increasing frequencies. Supported conditionally for [F-002](FINDINGS.md). If the ratio is prescribed there is no variation. Complex weights would require simultaneous real and imaginary constraints.

## A-005 · R-007 · Normalization · 2026-12-24

Local tests of W-03 motivated by W4 printed pp. 2–4. Compare literal weights, positive rescaling and unit Euclidean norm in a common amplitude unit. Preserve the negative, negative, positive signs for indices 1–3 in the inverse test. The unit condition fails with both first negative amplitudes fixed as printed. Relaxing magnitudes restores every positive target. Its application to these four modes and any relation to a field norm are unresolved. Varying weights within a comparison invalidates the fixed-weight derivative in [F-002](FINDINGS.md).

## A-006 · R-007 · Additive frequencies · 2026-12-24

Local alternative motivated by [W-04 and K-01](CLAIM_REGISTER.md). Require three successive positive frequencies in geometric progression to obey an unweighted sum in the same units. To recover the printed relative amplitudes also identify the whole polynomial with the normalized frequency residual up to positive scale. [Pass 2](../investigations/R-007/reconciliation.md) shows what each premise buys. Sharing one root is weaker. Neither added premise is established for W4 by [F-002](FINDINGS.md).

## A-007 · R-008 · Fields and phases · 2026-12-24

Local test of [W-05](CLAIM_REGISTER.md) at zero position under A-002, using [W4](../references/SOURCE_MANIFEST.md) printed pp. 2–5. Hold the base angular frequency positive and each row of amplitudes fixed in common units while varying the positive dimensionless ratio at fixed time. Compare the complex exponential with $B_n=-i$ in (8), its real component with $B_n=0$, and the unresolved general case. The stated indexed phase gives alternating signs for finite sine coefficients. A shared time is not assumed. Ratio-dependent amplitudes add derivative terms. [F-003](FINDINGS.md) is conditional on the choice of field.

## A-008 · R-008 · Meaning of the endpoint · 2026-12-24

Local readings of §3.1, W4 p. 3. [Pass 1 §2](../investigations/R-008/independent-review.md) defines S as the ordinary negative interior continued indefinitely and T as complete rows through index $N\ge4$ with final pair $0,1/N$. Hold ratio and time fixed before taking the cutoff limit. U, V and general endpoint perturbations test the sensitivity to the penultimate limit, changed second weight and decay rate. [F-003](FINDINGS.md) supports a conditional identity for T. The author's intended limiting procedure remains open.

## A-009 · R-008 · Alternative constraint · 2026-12-24

Extend A-006 locally by adding equally weighted residuals of consecutive frequency triplets in base-frequency units before taking any limit. This reproduces T's polynomial. Dividing by a positive geometric sum is an additional normalization of the constraint, independent of the coefficient norm in [W-03](CLAIM_REGISTER.md). [Pass 2 E06](../investigations/R-008/reconciliation.md) tests this reading and A-003's finite slope. No evidence here identifies either objective with an infinite interference maximum.

## A-010 · R-009 · Event and clock · 2026-12-25 UTC

Local test of [W-05 and W-06](CLAIM_REGISTER.md) from W4 printed pp. 2–4, (4)–(9). At zero position all active modes share one time in seconds and a fixed positive base angular frequency in rad/s. The positive trial ratio is dimensionless. [Pass 1](../investigations/R-009/independent-review.md) uses $u=\omega_o t/(2\pi)$ in base cycles. Zero time is separate. A literal all-index requirement includes 0, a ratio-weighted test drops it and the field keeps it iff $C\ne0$. Independent samples at different times do not test this premise. Conditional for [F-004](FINDINGS.md), subject to A-002's domain caveat.

## A-011 · R-009 · Signed finite observables · 2026-12-25 UTC

Local alternatives under A-001 and A-007. Hold finite amplitudes fixed in common field units. Use the real projection or magnitude of the (4) sum, with squared magnitude in squared units. A positive real $C$ gives signs $+,-,-,+$ for (5). Its phase is unspecified by W4. Changing or omitting it changes the target. A global rotation preserves modulus but can change the projection. [E08](../investigations/R-009/reconciliation.md) treats the different §3.1 weights under A-008 separately. Conditional mathematics only. The intended observable and norm remain unresolved.

## A-012 · R-009 · Approximate synchronization · 2026-12-25 UTC

Local analytic benchmark for [F-004](FINDINGS.md). Test modes 1–3 with and without 0, maximum circular distance at most $\pi/16$ rad in $1\le u\le64$, comparing $\phi,3/2,2,\sqrt2$ with the same base frequency and upper frequency cap. Distinguish full return, indexed residues and sign compensation. The occupied spans differ. This is a feasibility criterion with no experimental calibration or claim to equal bandwidth. [Pass 2](../investigations/R-009/reconciliation.md) corrects one witness under the same settings. Changing the phase pattern, window, mode set or tolerance can change feasibility. Arbitrarily late recurrence and uniform bounds require separate proofs.

## A-013 · R-010 · Indexed and shared phases · 2026-12-26 UTC

[W-07–08](CLAIM_REGISTER.md), W4 printed pp. 2–5, (2)–(5), after (9) and §4.1. At fixed positive dimensionless ratio and positive base angular frequency in rad/s, read (10) as a real phase on the line, with real momentum and time. Retain both printed representatives for (11). Whole turns and a single shared position and time for all active indices are separate tests. Use A-002 to distinguish free fixed momenta from a common fixed mass on (3) with (4)'s real branch. Require no division by zero momentum. [E10–E11](../investigations/R-010/reconciliation.md) show how changing the representatives or dropping a time condition changes the inference. Conditional for [F-005](FINDINGS.md).

## A-014 · R-010 · Spatial peak test · 2026-12-26 UTC

Local extension of A-001 and A-011. At the candidate time vary position alone on the line. Use squared modulus in squared amplitude units, with real projection checked separately in E11. Pass 1 uses modes 1 and 2. [Pass 2](../investigations/R-010/reconciliation.md) takes all of (5), choosing $C=1$ in a common amplitude unit. Use zero mass for an exact control on (4), then continuity near that value. The choices test sufficiency under [W-07](CLAIM_REGISTER.md). Other constants, masses, domains or observables can change the result. The intended objective remains open.

## A-015 · R-010 · Uncertainty benchmark · 2026-12-26 UTC

Local comparison for [W-08 and M-06](CLAIM_REGISTER.md). Use canonical position and momentum on the real line in one normalized Schwartz state with the usual complex inner product. Center each observable in that state and take its standard deviation in the observable's units. [E12](../investigations/R-010/reconciliation.md) gives a sufficient domain for the proof. Other domains require checking boundary and operator conditions. Instrument errors require their own protocol. No such state, identification of spreads or measurement rule is inferred from (11).
