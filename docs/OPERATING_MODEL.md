# How work moves

1. **The project owner** sets priorities, resolves scope disputes and authorizes new scientific work and external communication. A prior merge or session note cannot grant that authority.
2. **ChatGPT, research lead**, frames one question and decision in an [investigation brief](templates/investigation-handoff.md). Specify allowed inputs and actions, contrary evidence, acceptance criteria and where to stop.
3. **Codex, research engineer**, chooses routine details, verifies one bounded change and opens one PR with the brief, evidence and limitations. Preserve unrelated edits. Stop at independent review. If evidence is missing or instructions conflict, record the gap and pause the affected work.
4. **The lead** [reviews](REVIEW_CHECKLIST.md) the actual revision independently, records the verdict and recommends what to do next. The lead coordinates any merge under owner instructions. A merge alone never advances the scientific phase.

## Where evidence belongs

- [State](../PROJECT_STATE.md) points to the next action. [Tracker](../TRACKER.md) holds ownership, acceptance and evidence by stable ID. Use the [session protocol](SESSION_PROTOCOL.md) for transfer and [Friday procedure](WEEKLY_STATUS.md) for drafts.
- [Decisions](../research/DECISION_LOG.md) record rationale and superseded IDs. [Backlog](../research/RESEARCH_BACKLOG.md) holds deferred ideas. Link them instead of copying them into new queues.
- [Manifest](../references/SOURCE_MANIFEST.md) identifies versions and rights. [Claims](../research/CLAIM_REGISTER.md) attribute statements, [assumptions](../research/ASSUMPTION_REGISTER.md) expose premises, [hypotheses](../research/HYPOTHESIS_REGISTER.md) hold competing possibilities and [findings](../research/FINDINGS.md) record local evidence. Apply the [scientific safeguards](../AGENTS.md) throughout.

## Adaptation record · 2026-12-24 UTC

Inspected the local `ai-workflow` checkout read-only at `2ccd5d2af9bf1c1d8c486f4d3db80d2681389f8c`. The working tree was clean and matched the [brief](../handoffs/investigations/phase-0-1-research-workflow.md). No drift or local edits contributed.

Under `workflow/layers/core/files/` the references were `docs/OPERATING_MODEL.md`, `docs/PROJECT_STATE.md`, `docs/TRACKER.md`, `docs/REVIEW_CHECKLIST.md`, the `architect-session-handoff.md`, `builder-handoff.md` and `researcher-handoff.md` templates in `docs/_templates/`, `.github/pull_request_template.md` and `scripts/check-links.py`. Friday reporting drew on `workflow/layers/packs/status/files/docs/7_operate/status/README.md`.

Keep independent review and small handoffs. Combine implementation and evidence requirements in one brief. Check live PRs instead of granting standing merge authority for bookkeeping. Draft evidence-linked updates without an external tracker. The link test uses existing discovery. There is no scaffolder, sync step or runtime dependency on the reference checkout.

## Communicating findings

The lead prepares separate public copy in private using the [writing rules](PUBLIC_WRITING.md). The lead checks language and scientific accuracy separately. The owner decides whether to publish the exact reviewed version. See the [private checklist](templates/public-review.md).
