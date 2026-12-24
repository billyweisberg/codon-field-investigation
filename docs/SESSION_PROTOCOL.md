# Starting and transferring a session

## Start and repeat before handoff

Read the [working agreement](../AGENTS.md), [state](../PROJECT_STATE.md), [tracker](../TRACKER.md) and linked brief and transfer. Check the [plan](../research/RESEARCH_PLAN.md) and [decisions](../research/DECISION_LOG.md) for scope. Treat dated notes as history until verified.

From the parent repository, preserve all local work and ignored snapshots. Inspect before switching branches. Run these Git commands here only, never inside the independent upstream checkout.

```sh
git status --short --branch --untracked-files=all
git fetch origin
git rev-parse HEAD origin/main
git log --first-parent --oneline origin/main -10
```

1. Check [open PRs](https://github.com/billyweisberg/codon-field-investigation/pulls) and [merged PRs](https://github.com/billyweisberg/codon-field-investigation/pulls?q=is%3Apr+is%3Amerged+base%3Amain) through the last verified baseline. Extend the log as needed. Match branch, base, head SHA, merge commit and checks. Inspect closed work separately. A closed PR may be unmerged.
2. Reconcile differences before acting. If merged, use the actual main commit and move to the next authorized action. If open, review the live head. If superseded, missing or unverifiable, flag the discrepancy and pause dependent steps. Never replay an old prompt as approval.
3. State the next actor, task, supporting evidence, missing inputs and stop point. Check [weekly coverage](WEEKLY_STATUS.md). A fresh checkout can review tracked records and run discovery without private inputs. Report the separate snapshot check as unavailable if copies are absent.

## Leave a usable record

- Include state and tracker updates in the work PR. Keep open work awaiting review. Refer to the brief or branch until a PR exists. Record final head and CI in the PR so the commit never has to contain its own hash.
- Carry confirmed merges into the next substantive change. Use GitHub as the interim record. Avoid a PR solely to mark the previous PR merged.
- Before context runs low, at a phase boundary or on transfer, save a [dated handoff](templates/session-handoff.md) under `handoffs/sessions/` and link it from state. Keep [work briefs](templates/investigation-handoff.md) under `handoffs/investigations/`. Leave older notes as history.
- Test the restart from tracked files and live PRs alone. Include failures, unresolved choices and the first action requiring approval. Stop where the brief says.
