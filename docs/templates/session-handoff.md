# YYYY-MM-DD · Work ID · Transfer topic

Save under `handoffs/sessions/`. Link from `PROJECT_STATE.md`. Replace prompts and mark empty sections explicitly.

- **From / to** — Roles, UTC date, bounded task and stop point.
- **Last verified** — Full main and work commit IDs, verification time, brief, PR and checks. Identify subsequent unverified changes.
- **In flight** — Branch, pending checks, local edits, work in progress and owner.
- **Local only** — Required snapshots or tools, safe inventory links and what cannot be checked from Git.
- **Evidence** — Commands, results, contrary evidence, failed attempts and limits.
- **Decisions** — Link decision IDs. Name each open question and who resolves it.
- **Reports** — Last recorded coverage, missed interval and next draft due.

## Ranked next actions

1. Verify live Git and PR state against this note.
2. Name the next actor, action, prerequisites and evidence.
3. Identify where to stop and whose decision is needed.

## Restart prompt

```text
Resume as <role> on <work ID>. Read AGENTS.md, PROJECT_STATE.md, docs/SESSION_PROTOCOL.md
and <brief and handoff paths>. Reconcile live main, PR head, merges and checks first.
If still current, <bounded task>. Report <evidence and gaps>. Stop before <boundary>.
```
