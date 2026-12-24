# Research plan

**Status · Phase 0 complete, awaiting human review.**

The project asks whether the two programmes have any precise mathematical or empirical relationship. Neither programme's correctness is a starting premise. A conclusion that the proposed comparison is undefined or unsupported is useful.

## Phase 0 scope and exit record

| Work | Evidence |
|---|---|
| Set up isolated Python workspace and separate upstream checkout | [README](../README.md) and [checkout pin](../upstream/README.md) |
| Identify primary texts, versions, software, inputs and supplied outputs | [Manifest](../references/SOURCE_MANIFEST.md) and [inventory](../references/files.tsv) |
| Record reproducibility gaps, computational costs and decision points | [Report](../reports/PHASE_00_INITIALIZATION.md) and [decision log](DECISION_LOG.md) |
| Preserve distinctions between claims and potential tests | [Claims](CLAIM_REGISTER.md), [questions](RESEARCH_QUESTIONS.md) and [hypotheses](HYPOTHESIS_REGISTER.md) |

This phase excludes scientific tests, fitting, reproductions, inference and synthesis. Reading saved counts and timing metadata is part of inventory.

## Proposed sequence after review

1. Audit each text separately. Locate exact definitions, equations, units, domains, boundary conditions and version-specific qualifications. Keep the original and any proposed correction side by side with attribution.
2. Resolve provenance discrepancies first. Compare the papers, deposited code and stored configurations. Document evidence that remains unavailable.
3. Decide which individual claims admit checks. Separate deductive questions from data-dependent ones. Specify failure criteria and costs before considering any computation.
4. Consider comparison only if both sides supply compatible observables and independently motivated assumptions. Record any choices of units, encoding, scale and degrees of freedom. Stop if essential terms are undefined or a comparison depends on arbitrary choices.
5. Any empirical study would require a separate approved protocol, explicit nulls, controls, held-out evaluation, uncertainty and multiple-comparison handling. Treat physical mechanisms as separate questions requiring relevant experimental evidence.

These are proposals for review. No subsequent phase has started.
