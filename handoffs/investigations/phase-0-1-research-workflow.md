# Phase 0.1 — Research workflow and session continuity

Issued 2026-12-24. This is the implementation brief. Keep it with the implementation in one PR to main. The handoff branch starts at 32116df69fa8c74ac2cee34757656cfc8dde6e09f6af280d013d2a4f5ce6debb.

## Outcome and responsibilities

A new session should be able to tell what is known, what remains uncertain, who owns the next action and where to stop, using only the repository and live PRs.

- The project owner sets priorities, resolves scope questions and authorizes new scientific work and external communication.
- ChatGPT is the research lead and orchestrator. It frames bounded questions, defines evidence criteria, prepares handoffs, reviews the actual diff and checks, and recommends the next investigation. The lead coordinates the merge under the owner's instructions.
- Codex implements the assigned work locally, verifies it and opens a PR. Choose routine implementation details independently. Flag contradictions and missing evidence. Leave scientific conclusions and phase transitions for review.

## Start from the current evidence

Read [AGENTS.md](../../AGENTS.md), [the plan](../../research/RESEARCH_PLAN.md), [the decision log](../../research/DECISION_LOG.md), [the backlog](../../research/RESEARCH_BACKLOG.md) and [the inventory report](../../reports/PHASE_00_INITIALIZATION.md). Check live Git and PR state. Preserve unrelated edits and local source snapshots. Use the branch containing this brief.

Phase 0 inventory and backlog merged in PRs #1 and #2. The plan still says awaiting review. Record the review and Phase 0.1 scope as a new dated decision, preserving D01–D06 and the historical report. Phase 1A, a page-level audit of Winter's mathematics, is proposed only. The missing Paper III input and accession manifest affect exact replay. No scientific claims have been independently validated here.

Inspect the owner's local ai-workflow clone read-only. Record its actual commit, relevant paths and any local differences used. The reference reviewed on GitHub was 2ccd5d2af9bf1c1d8c486f4d3db80d2681389f8c. Explain any relevant drift. Consult workflow/layers/core/files/ for the operating model, state, tracker, handoff templates, review checklist and PR template. See workflow/layers/packs/status/files/docs/7_operate/status/README.md for Friday reporting. Adapt the useful practices in original language. Keep private paths, people, credentials and employer-specific material out of this public repo. Do not run the software scaffolder or modify ai-workflow.

## Deliverables

1. **Entry point and work tracking.** Update README.md, AGENTS.md and research/RESEARCH_PLAN.md consistently. Create a short PROJECT_STATE.md with current scope, last verified baseline, active PR or handoff, blockers, next action and owner, stop point and last weekly coverage. Create TRACKER.md with stable work IDs, state, owner, acceptance criteria and evidence links. Seed completed Phase 0, this work awaiting review, and proposed follow-ups. Link to the existing registers. Keep decisions in one log and deferred ideas in one backlog. Update state and tracker with the work PR. Reconcile actual merges against GitHub at session start and before handoff. Avoid a perpetual series of bookkeeping PRs.
2. **Session continuity.** Write concise docs/OPERATING_MODEL.md and docs/SESSION_PROTOCOL.md. Add docs/templates/session-handoff.md and docs/templates/investigation-handoff.md. Keep dated session records under handoffs/sessions/ and work briefs under handoffs/investigations/. Before context runs low, at a phase boundary or on transfer, link a handoff from state. Include the last verified commit, in-flight work and local-only dependencies, evidence, failed approaches, open decisions, due reports, ranked next steps and a copyable restart prompt. Seed one real handoff for the lead reviewing this PR. A new session must verify live state before acting on an old note.
3. **Research and review.** Add docs/REVIEW_CHECKLIST.md and .github/pull_request_template.md. Cover the question, source version and location, permitted scope, tests on the current revision, contradictory evidence, alternative readings, what was omitted or unverifiable and the stop condition. Create research/FINDINGS.md and research/ASSUMPTION_REGISTER.md with lightweight entry formats and links to existing claims and hypotheses. Retain negative and inconclusive results. Separate provenance observations from scientific results. Specify how future investigation-local equation records distinguish source notation, alternative readings and independent derivations. Do not invent entries or begin extraction.
4. **Friday draft.** Add docs/WEEKLY_STATUS.md, docs/templates/weekly-update.md and a short reports/weekly/README.md. Cover completed work, scientific findings, reproducibility issues, next steps and waiting items. Link every substantive item to evidence. Use merged changes since the last recorded coverage commit, include missed weeks, check active PRs separately and record the date and covered commit only with an actual report. Explain the first run when there is no previous report. Draft only. Do not schedule, post or backdate a report.
5. **Future research pack.** Add the next available FUT entry to research/RESEARCH_BACKLOG.md. Record which practices might transfer back to ai-workflow and what would justify extraction after a real session transfer and weekly cycle. Keep project facts and reusable conventions separate. No pack implementation in this PR.
6. **Checks.** Add a small offline standard-library check for broken relative Markdown file links with tests for valid, missing and external targets and fenced examples. Integrate with existing unittest discovery. Keep the working SHA-256 checkout and existing inventory checks intact. Document coverage limits. No third-party runtime dependencies or external tracker setup.

## Acceptance and stop point

- Run python3 -m unittest discover -s tests -v from the project root and git diff --check against the base. Inspect the full proposed file list including untracked additions. Confirm no local inputs, unrelated edits or generated payloads are staged.
- Exercise the new-session instructions from tracked files only. Report the next actor, next task, evidence and stop point. Dry-run the weekly format against PRs #1 and #2 without advancing coverage or publishing. Include concise results in the PR.
- Push to this branch and open one ready-for-review PR targeting main, or update it if already open. Include this brief, the ai-workflow revision, key adaptations, checks, omissions and remaining questions. Verify CI on the latest head. Report the PR URL, head SHA and check status. Leave the PR open for the research lead.
- Stop there. No scientific analysis, upstream execution, experiment, external posting, merge or Phase 1A kickoff.
