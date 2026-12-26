# Independent review

The research lead reviews the current PR against its brief. Use the [session protocol](SESSION_PROTOCOL.md) first. Mark anything unavailable and explain the effect on the verdict.

- [ ] Identify the question, decision, permitted actions and stop condition. Confirm the current base, head SHA and scope. Read every changed file in the diff, including additions. Check for unrelated edits, private inputs, credentials and generated payloads.
- [ ] Trace material assertions to source ID, exact revision or hash and page or line. Check attribution, units, domains, assumptions and uncertainty. Preserve ambiguous notation, conflicting versions, alternative readings, negative results and omissions. Distinguish local derivations from originals.
- [ ] Separate inventory, definition, identity, theory, author computation, independent replication and experimental support. Evaluate each programme independently and allow no relationship. Check that expected outcomes have an independent basis.
- [ ] On a clean checkout of that head, run `git diff --check origin/main...HEAD`, `python3 -m unittest discover -s tests -v` and the authorized brief checks. Use the [snapshot verifier](../README.md) only where local copies exist. Record revisions, counts, failures and checks you could not perform.
- [ ] Confirm every expected CI job finished on this revision. For a PR merge build, verify its head parent. Recheck after any push. Software success alone establishes no scientific claim.
- [ ] Follow the restart instructions, verify evidence links and compare state, tracker and any weekly coverage to live merges. Check the [working agreement](../AGENTS.md) still holds.
- [ ] Give a verdict with evidence, unresolved questions, limitations and next owner. Return discrepancies for correction. Stop at the brief’s boundary and leave scope changes to the owner.
- [ ] For public communication, follow the [writing rules](PUBLIC_WRITING.md) and complete the [private checklist](templates/public-review.md). Check the exact wording against the evidence after editing. Keep draft material out of this repository.
