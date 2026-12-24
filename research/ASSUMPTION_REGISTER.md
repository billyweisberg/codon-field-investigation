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
