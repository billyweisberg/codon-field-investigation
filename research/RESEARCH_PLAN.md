# Research plan

**Phase 0 inventory reviewed. Phase 0.1 is limited to workflow and session continuity.** See [D07](DECISION_LOG.md), [current state](../PROJECT_STATE.md) and [work tracker](../TRACKER.md).

The project asks whether the two programmes have any precise mathematical or empirical relationship. Neither programme's correctness is a starting premise. A conclusion that the proposed comparison is undefined or unsupported is useful.

## Phase 0 scope and exit record

| Work | Evidence |
|---|---|
| Set up isolated Python workspace and separate upstream checkout | [README](../README.md) and [checkout pin](../upstream/README.md) |
| Identify primary texts, versions, software, inputs and supplied outputs | [Manifest](../references/SOURCE_MANIFEST.md) and [inventory](../references/files.tsv) |
| Record reproducibility gaps, computational costs and decision points | [Report](../reports/PHASE_00_INITIALIZATION.md) and [decision log](DECISION_LOG.md) |
| Preserve distinctions between claims and potential tests | [Claims](CLAIM_REGISTER.md), [questions](RESEARCH_QUESTIONS.md) and [hypotheses](HYPOTHESIS_REGISTER.md) |

This phase excludes scientific tests, fitting, reproductions, inference and synthesis. Reading saved counts and timing metadata is part of inventory.

## Phase 0.1 exit

Follow the [workflow brief](../handoffs/investigations/phase-0-1-research-workflow.md). Demonstrate a restart using tracked files and live PRs, rehearse Friday reporting without recording coverage and verify offline checks. Stop for independent lead review. The historical report describes the earlier review boundary.

## Proposed sequence subject to owner approval

1. Audit each text separately. Locate exact definitions, equations, units, domains, boundary conditions and version-specific qualifications. Keep the original and any proposed correction side by side with attribution.
2. Resolve provenance discrepancies first. Compare the papers, deposited code and stored configurations. Document evidence that remains unavailable.
3. Decide which individual claims admit checks. Separate deductive questions from data-dependent ones. Specify failure criteria and costs before considering any computation.
4. Consider comparison only if both sides supply compatible observables and independently motivated assumptions. Record any choices of units, encoding, scale and degrees of freedom. Stop if essential terms are undefined or a comparison depends on arbitrary choices.
5. Any empirical study would require a separate approved protocol, explicit nulls, controls, held-out evaluation, uncertainty and multiple-comparison handling. Treat physical mechanisms as separate questions requiring relevant experimental evidence.

Phase 1A would be a page-level audit of Winter’s mathematics. It remains a proposal. No scientific audit has begun.
