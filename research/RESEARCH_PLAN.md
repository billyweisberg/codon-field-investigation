# Research plan

**Phase 1A active.** [D08](DECISION_LOG.md) authorizes a page-level mathematical audit.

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

R-006 through [R-009](../investigations/R-009/reconciliation.md) are complete. [D13](DECISION_LOG.md) sets the following order. See the [research vision](RESEARCH_VISION.md) for longer-term questions.

## Milestones and stopping points

1. **Finish the initial Winter audit.** Commission R-010 on equations (10)–(11). After independent review, scope R-011 on the general node positions in §4.2. Close with a synthesis of R-006–011 that lists results, assumptions, corrections, gaps and claims outside this audit. Stop scientific investigations there.
2. **Document the journey.** In parallel, prepare the introduction to the larger project before building the tool. Keep exact copy outside Git. Use the [public writing process](../docs/PUBLIC_WRITING.md) for every release. Share the investigation and engineering decisions as they unfold, including failed checks and corrections. Only the owner can approve each post. Keep [weekly coverage](../docs/WEEKLY_STATUS.md) separate.
3. **Design and build the research curator.** After the synthesis, give the software its own project and engineering workflow. The research lead sets evidence requirements and Codex leads implementation. First prove a reader can trace a single claim back to the exact source, including conflicting versions.
4. **Test it on real material.** Complete the [curator pilot](CURATOR_PILOT.md). Document failures and review the resulting records before choosing a research direction.
5. **Choose and restart.** Rank questions by evidence quality, ability to distinguish alternatives and cost. Have the owner select the next investigation. Resume only with a bounded brief. No new comparative or experimental work during the pause.
