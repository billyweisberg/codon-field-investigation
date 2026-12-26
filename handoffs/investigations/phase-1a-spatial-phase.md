# R-010 · What follows from the spatial phase condition?

2026-12-26 UTC · [D13](../../research/DECISION_LOG.md) · Owner requested the next Winter audit. ChatGPT leads and reviews. Local Codex implements on `research/phase-1a-spatial-phase`. Starting parent [roadmap](https://github.com/billyweisberg/codon-field-investigation/pull/11) at `554ceb5c2d7f737de0b103f1cb2a188f0c771bc37280e90be73fa05f32efbe6c`. Main at commissioning was `a237310f6c69a7227399792400a4bc3a5387c969a8acfc6fa891e4f539c7fe74`. See [restart](../sessions/2026-12-26-spatial-phase-start.md) for the stacked branch.

**Decision.** Which results, if any, in §4.1 can R-011 use when examining positions of interference peaks? Separate an algebraic consequence of the stated conditions, a joint event in the field and a physical uncertainty statement. An underdetermined result is acceptable.

## Pass 1 · Primary source only

Read [AGENTS](../../AGENTS.md), [state](../../PROJECT_STATE.md) and [session protocol](../../docs/SESSION_PROTOCOL.md). Verify the branch, live PRs, main, parent and local changes. Preserve ignored files. Check W4 against the [manifest](../../references/SOURCE_MANIFEST.md) and [inventory](../../references/files.tsv), including size and digest. Report a mismatch or missing copy before relying on it. Read rendered sheets 5–8, printed pp. 2–5, through (11), including the text immediately before §4.1. Use earlier pages for definitions. Keep the printed notation alongside any local changes.

Write `investigations/R-010/independent-review.md`. Record prior exposure. Commit only that file before reading prior derivations, the findings, weekly report, critiques or comparison literature.

1. Transcribe (10) and (11), the substituted time, the temporal and spatial signs and the authors’ precise claim about Heisenberg. Identify units, index range, domain, what varies and which assumptions about momentum are retained. Distinguish a real phase from a complex exponent.
2. Derive or challenge each step independently. Check dimensions, factors of two, signs, zero index, zero momentum and the distinction between exact equality and equality modulo a turn. Avoid division by a quantity that might vanish.
3. Ask what is required for multiple active modes to share one position and time. Distinguish individual indexed events from a common event. For a finite example, define the observable, keep signs and compare the claimed result to an independent bound or counterexample. Check whether any conclusion specifically requires the golden ratio. Separate free momenta from constraints actually supplied by the paper. Do not import an unstated model.
4. State what evidence would establish a maximum and what would be required for an uncertainty statement. Preserve any narrower reading the wording supports. Identify unsupported inferences without attributing them to the authors.

## Pass 2 · Reconciliation

After the first commit, compare R-006–009 and appropriate primary or textbook references. Record new sources separately in `references/R-010-sources.md` with stable version, locator, access date and digest for any saved copy. Keep private materials outside Git. Write `investigations/R-010/reconciliation.md` with the first commit link, strongest alternative interpretation, limitations, any corrections and a concise list of premises safe to carry forward. Keep Pass 1 unchanged.

Update the claims, assumptions, findings, tracker and state. Leave a dated review transfer and restart prompt. Record any weekly coverage due without advancing it. Update this draft PR with both commits, changed paths, evidence, gaps and checks.

## Verification and boundary

- Run `python3 -m unittest discover -s tests -v` (11 tests at commissioning). Run `git diff --check origin/<current-PR-base>...HEAD` using the actual base and `git diff --exit-code <first-pass-sha> HEAD -- investigations/R-010/independent-review.md`. Expect no differences from either check.
- With local inputs run `.venv/bin/python -m src.codon_field_investigation.verify_sources` from the parent repository. Expect 219 entries and zero discrepancies. Report missing inputs. Verify final CI when targeting main. A stacked PR can have no scheduled job.
- Return to ChatGPT for independent review. Stop before §4.2, R-011, simulations, upstream execution, physical model construction, curation implementation, public communication or merge.
