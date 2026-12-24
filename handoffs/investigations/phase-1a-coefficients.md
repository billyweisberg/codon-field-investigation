# R-007 · Does the coefficient rule select a unique ratio?

2026-12-24 UTC · Research lead to Codex · [D09](../../research/DECISION_LOG.md). Branch `research/phase-1a-coefficients` from main `90b2d0ce41d9b71af0d7be29f8e25912cfea033cf068b5f1cde52315ac7bf895`. Return to ChatGPT for review.

## First pass from primary sources

Read the [working agreement](../../AGENTS.md), current state and [session protocol](../../docs/SESSION_PROTOCOL.md). Preserve local work. Verify W4 against the [manifest](../../references/SOURCE_MANIFEST.md) and inventory. Use rendered sheets 5–8 (printed pp. 2–5), finite equations (4)–(7) and the relevant normalization and momentum statements. No private materials go into Git.

Write and commit investigations/R-007/independent-review.md before consulting prior derivations, the findings register, external critiques or the lead's comparison. The question is whether constraints justified independently of the target determine the frequency ratio. Report prior exposure honestly. This is an independent calculation, not a blind replication.

1. Identify the actual observable, domain, coefficient restrictions and units. Distinguish author statements from choices made to formulate a test. Locate any independent reason given for each weight.
2. Derive the finite origin field, ratio derivative and any separate polynomial constraint for general fixed real amplitudes. State the conditions for zero, one, multiple or unrestricted positive roots, including degenerate cases. Verify the printed special case.
3. Given an arbitrary admissible target ratio, construct weights satisfying the constraint or prove an obstruction. Compare changing only the final coefficient with preserving the printed sign pattern and imposing unit coefficient norm. Distinguish overall rescaling, fixed individual amplitudes and a physical field norm. Specify what must stay fixed as the trial ratio varies.
4. Check the nature of any extrema and sensitivity of a simple root to changes in the weights. Include an exact non-golden control and try to falsify your result. Do not infer intent from coefficient dependence.

## Second pass and stop

After committing the first pass, reconcile it with [R-006](../sessions/2026-12-24-origin-review.md), the existing findings and relevant prior work. Attribute any new objection and log which conclusions changed. A different target equation, a tie, or missing justification is a valid outcome. Keep the original derivation retrievable by commit.

Update evidence registers, tracker and state. Add a dated transfer with restart instructions. Run python3 -m unittest discover -s tests -v (all pass) and git diff --check origin/main...HEAD (clean). Check tracked paths for private material. Push to this branch and update its existing draft PR with the independent commit, verification and remaining questions. Check current CI. Stop before merge, equations (8) onward, simulations, cross-domain tests, outreach or publication.
