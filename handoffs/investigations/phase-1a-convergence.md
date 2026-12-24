# R-008 · Does the finite wave construction have a well-defined infinite limit?

2026-12-24 UTC · Phase 1A · [D10](../../research/DECISION_LOG.md). ChatGPT is lead and reviewer. Codex performs the independent calculation on `research/phase-1a-convergence` from main `798e16ef5cf76f8b9c16aef3c01d0058e290da48f6b3c9237b97783af0cd6eb9`.

**Decision.** Can equations (8)–(9) support the infinite extension as printed, under a stated interpretation, or only with additional premises? Identify which expressions a later synchronization audit can legitimately use. An undefined prescription, a counterexample or a conditional result is acceptable.

## Pass 1 · Source and independent calculation

Read [AGENTS.md](../../AGENTS.md), [state](../../PROJECT_STATE.md), [tracker](../../TRACKER.md) and [session protocol](../../docs/SESSION_PROTOCOL.md). Verify live branch and PR before working. Preserve local edits and ignored inputs. Check W4 against the [manifest](../../references/SOURCE_MANIFEST.md) and [inventory](../../references/files.tsv). Use the rendered PDF sheets 5–8, printed pages 2–5, with §3.1 on printed page 3 as the focus. Stop source-dependent conclusions if the pinned copy is unavailable or differs.

Write and commit investigations/R-008/independent-review.md **before** reading earlier analyses, findings, backlog, secondary literature or critiques. Record prior exposure. Preserve that commit and file unchanged during Pass 2.

1. Record the notation and locations of (4), (5), (8), (9) and the adjacent coefficient prescription. Identify undefined symbols, limits, index ranges and normalization. Separate author statements from each local interpretation. Do not silently correct signs, indices or factors.
2. Distinguish an ordinary series of fixed coefficients from a family of finite sums with a moving cutoff. If terminal indices are ambiguous, specify each defensible finite family, starting index, last terms and order of limits explicitly. Test whether a pointwise limit of coefficients determines the limit of the sums.
3. At zero position, evaluate the field, its actual ratio derivative and each printed expression separately. Compare zero time with fixed nonzero time. State the domain, units, phase conventions and any dependence of coefficients on the ratio. Check the golden ratio explicitly, alongside relevant boundary or control cases. Separate convergence at one event from general convergence.
4. Give proofs or counterexamples for ordinary, absolute and relevant uniform convergence. Check necessary term conditions before invoking stronger tests. Distinguish coefficient square summability from convergence of a field at a point. State sufficient conditions for differentiating term by term and whether they hold. A failed sufficient test alone does not settle differentiability.
5. Track evaluation at a special phase, time limits, the cutoff limit and differentiation as separate operations. Check the algebra of (8) to (9) under the stated phase substitution. Reserve the existence of a common synchronization time for R-009.
6. Determine whether the proposed ratio solves a defined limiting equation. Distinguish a root of a finite expression, a limit of roots and a root of a limiting function. If rescaling or a summation convention is necessary, label it as an additional assumption and explain what it changes. Include an exact control with known behavior.

## Pass 2 · Reconciliation and evidence

After committing Pass 1, compare it with R-006, R-007 and relevant mathematical references. Seek the strongest supporting reading and contrary evidence. In investigations/R-008/reconciliation.md link the first commit and record what changed, unresolved alternatives and scope. Give precise theorem references and check their hypotheses. Follow the source policy in AGENTS.md. Keep any new source supplement separate from the frozen inventory.

Update the appropriate claim, premise and finding records, [state](../../PROJECT_STATE.md) and [tracker](../../TRACKER.md). Add a dated review transfer and restart prompt. Record omissions, current weekly coverage and pending decisions. Do not publish a report.

## Checks and stop

Run `python3 -m unittest discover -s tests -v` (all pass), `git diff --check origin/main...HEAD` (clean) and the README snapshot verifier where available (219 entries, zero discrepancies). Confirm the first-pass file is unchanged since its commit. Inspect all changed paths for private material. Push to the existing branch, refresh its draft PR with the exact head, first-pass SHA, evidence and limitations, and verify CI. Return to ChatGPT for review.

Leave the PR open. No merge, numerical simulation, upstream execution, Planck or genomic comparison, physical inference, outreach or publication. Stop before a full synchronization audit or equation (10).
