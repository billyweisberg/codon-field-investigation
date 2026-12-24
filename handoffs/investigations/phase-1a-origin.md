# R-006 · Independent check of the finite origin argument

2026-12-24 UTC. Owner authorized Phase 1A in [D08](../../research/DECISION_LOG.md). ChatGPT leads and reviews. Codex checks the source and derivation independently. Branch research/phase-1a-origin starts from a744e6652cdcceb1ae0d116e12b73337163dd1e161f7ab6460563dd7b80b6509.

**Question.** Do equations (4)–(7) identify a preferred frequency ratio for the field at the origin? Record what would support, contradict or leave the claim undecidable.

1. Preserve local edits. Fetch this branch and check the live PR. Verify the private W4 PDF against the [manifest](../../references/SOURCE_MANIFEST.md) and files.tsv. Inspect rendered sheets 5–8, printed pages 2–5. Keep the PDF local. Report any discrepancy before relying on that copy.
2. Before reading the lead's derivation, write down your own reading and calculation. Track units, which quantities vary, any cancellation or limit, the frequency domain, amplitude normalization and whether the authors specify a real objective. Compare evaluation before and after differentiation. Consider the strongest alternative interpretation.
3. Compare with [the lead note](../../investigations/R-006/origin.md). Record agreement, differences and page references in investigations/R-006/independent-review.md. Preserve the original reading. Update state, tracker, assumptions and findings as appropriate. If evidence is inaccessible, record the gap.
4. Run python3 -m unittest discover -s tests -v and git diff --check origin/main...HEAD. Expect all tests passing and no whitespace errors. Push to this branch, refresh the PR evidence and check the new head's CI. Return the SHA, results and unresolved questions to the lead.

Stop before merge. No simulations, upstream execution, DNA comparison, outreach or public posting. Equations (8) onward require a separate brief.
