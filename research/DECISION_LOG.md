# Decision log

D01–D06 are dated 2026-12-24 UTC. Append later decisions with their rationale and any superseded ID.

| ID | Decision | Basis and consequence |
|---|---|---|
| D01 | Maintain an ignored standalone shallow checkout and record its exact Git object IDs. | Parent and upstream use different Git object formats. Avoid importing roughly 1 GiB of upstream data, preserve upstream provenance and permit independent restoration. |
| D02 | Keep downloaded Winter pages and PDF local. | The pages link directly to a research download. No general redistribution terms were identified. Preserve hashes and source URLs in Git. |
| D03 | Keep paper, code, output and citation versions separate. | Header strings, README labels and output metadata differ. Use file identities and record-specific DOIs. |
| D04 | Preserve the cache as received. | Missing salmon input, absent accession manifest and an extra viral control are observations. Do not substitute records, create an upstream manifest or silently change a cohort. |
| D05 | Use only standard-library Python for project checks. | Upstream packages are unpinned. No need to install or execute them for inventory. The PDF inspection tools were external to the project environment. |
| D06 | Stop at human review. | Neither scientific reproduction nor model development is authorized by Phase 0. No inference from shared language or apparent geometry. |

## D07 · 2026-12-24 UTC · Phase 0 review and Phase 0.1 scope

The owner commissioned the lead’s [workflow brief](../handoffs/investigations/phase-0-1-research-workflow.md) after the [inventory](https://github.com/billyweisberg/codon-field-investigation/pull/1) and [backlog](https://github.com/billyweisberg/codon-field-investigation/pull/2) merged. This closes the inventory review in D06 for workflow purposes only. Preserve the [original report](../reports/PHASE_00_INITIALIZATION.md) and D01–D06. The missing Paper III input and accession manifest still limit replay. No scientific claim has been independently validated.

Phase 0.1 permits continuity records, review and reporting procedures and offline checks. Stop at an open PR for independent lead review. Phase 1A and all scientific work remain proposals requiring a separate owner decision.

## D08 · 2026-12-24 UTC · Begin Phase 1A

The owner directed the lead to merge [#3](https://github.com/billyweisberg/codon-field-investigation/pull/3) and [#4](https://github.com/billyweisberg/codon-field-investigation/pull/4) and begin Phase 1A. Both merged and passed CI on main. This advances D07 to a page-level mathematical audit. Start with [R-006](../handoffs/investigations/phase-1a-origin.md) because the finite claim can be checked without assumptions about convergence. No outreach, public posting or genomic analysis.

## D09 · 2026-12-24 UTC · Review accepted and R-007 opened

The owner directed the lead to merge [PR #5](https://github.com/billyweisberg/codon-field-investigation/pull/5) and proceed with [coefficient specificity](../handoffs/investigations/phase-1a-coefficients.md). Preserve a primary-source calculation before comparison with prior work. A separate literature scan may identify questions, without setting the expected answer. Wider scaling claims are deferred.

## D10 · 2026-12-24 UTC · Accept R-007 and open R-008

The owner directed the lead to merge [PR #6](https://github.com/billyweisberg/codon-field-investigation/pull/6) and proceed with [R-008](../handoffs/investigations/phase-1a-convergence.md). Finish the mathematical assessment of the infinite extension before assuming a limiting equation exists in a later synchronization study. Preserve an independent first pass and a separate reconciliation. No broader work is authorized.

## D11 · 2026-12-25 UTC · Accept R-008 and open R-009

The owner directed the lead to merge [PR #7](https://github.com/billyweisberg/codon-field-investigation/pull/7) and proceed with [R-009](../handoffs/investigations/phase-1a-synchronization.md). Test the stated timing rule at a common event. Distinguish exact conditions from approximations and any additional hypotheses. Continue the two-pass process. No broader investigation is authorized.

## D12 · 2026-12-26 UTC · Accept R-009 and draft the first Friday report

The owner accepted the lead recommendation. [PR #8](https://github.com/billyweisberg/codon-field-investigation/pull/8) merged at [8c068f8a4285c2fc3b28db978b94eb71a759799c77d4ddefa35bf0a68a2dbfc5](https://github.com/billyweisberg/codon-field-investigation/commit/8c068f8a4285c2fc3b28db978b94eb71a759799c77d4ddefa35bf0a68a2dbfc5). Preserve the corrected example in [F-004](FINDINGS.md). Submit the [first report](../reports/weekly/2026-12-26.md) for owner review with this merge as the inclusive cutoff. Further investigation, including equation (10), requires a scope decision. FUT-011 is a deferred question. No public post authorized.

## D13 · 2026-12-26 UTC · Record the roadmap and commission R-010

The owner approved the [sequence](RESEARCH_PLAN.md). [PR #9](https://github.com/billyweisberg/codon-field-investigation/pull/9) merged at `a237310f6c69a7227399792400a4bc3a5387c969a8acfc6fa891e4f539c7fe74`. Its first report ends at `8c068f8a4285c2fc3b28db978b94eb71a759799c77d4ddefa35bf0a68a2dbfc5`. Introduce the [larger inquiry](RESEARCH_VISION.md) on X before building the curator, subject to separate approval of exact copy. Keep unpublished work private.

The next authorized mathematical audit covers W4 §4.1, equations (10)–(11), in two passes. Review R-010 before issuing R-011. Pause after the R-011 synthesis to design and test the curator. No simulations, genome execution, experiments, public posting or outreach under this decision.
