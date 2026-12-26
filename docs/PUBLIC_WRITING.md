# Writing about research for the public

Use these rules for X, public summaries, talks, captions and messages outside the project. Keep the technical report as the evidence record. Write a separate version for readers who have never seen the project.

## Choose one question

1. Start from an owner-reviewed [Friday report](WEEKLY_STATUS.md) for the weekly X thread. Identify the readers and what they should understand. Pick one finding they can check. If the week covered only setup, say so or skip the post.
2. Open with a clear question or a result. Answer the question early. Explain why it matters and what remains open. End with the next question when useful. Make only one request and give a deadline if one exists.
3. Let readers follow the investigation. Say what surprised you, which idea failed or what changed your mind. Include negative results and corrections that affect the story. Avoid hype, personal attacks and claims about motives.

## Write for a new reader

- Aim for grades 7–8. Use everyday words, active verbs and concrete numbers with units. Give dates and time zones when relevant. Keep sentences under 20 words and paragraphs under four sentences.
- Introduce one idea at a time. Use the same name for it throughout. Drop jargon. When a technical term matters, explain it in one short clause on first use. Spell out unfamiliar abbreviations first. Avoid abbreviations you use only once.
- If waves approach a limit but never reach it, say so. Claiming they reach a peak changes the result.
- Give each post enough context to stand alone. Define a term again if a reader could miss the earlier post. Explain symbols, charts and units in words. Give images useful alt text.
- Use “I” when writing in the owner’s voice. Credit collaborators and distinguish what the owner did from what others checked. Use they/them when pronouns are unknown.
- Cut filler, repeated conclusions, stock phrases, exaggerated claims, strings of dashes and heavy emphasis. State uncertainty once, plainly, near the claim.
- Keep internal labels and workflow terms out of public prose. Put identifiers in links. Describe what one specific public link lets readers check. Pin it to the reviewed revision. Open it without private access before release.

## Check the science twice

Before rewriting, match each claim to a source, version and location. After rewriting, compare each sentence and visual with that evidence. The research lead checks the following points separately from the language review.

- Name the authors and distinguish their proposal from our calculation. Say whether we checked files, proved a result, reproduced a computation or observed an experiment.
- Preserve assumptions, units, controls, exceptions and limits. Distinguish exact from approximate agreement and finite examples from infinite claims. Explain any change in the question. A shared pattern alone cannot show a physical link.
- Include the strongest relevant counterexample. Give the corrected result and explain its effect. Tell the reader what evidence could change the conclusion.
- Ask whether a new reader could explain the question, result and main limit without opening the link. If space forces a misleading shortcut, narrow the claim or split the post.

## Review privately before release

Keep unpublished copy, images, scan output and approvals outside this public repository. Use the [private checklist](templates/public-review.md) outside Git. Never include secrets, private files, security details or material without sharing rights.

Run the local scanner on the exact draft, including captions and alt text. Repeat for changed text. Use a private file outside the checkout.

```sh
python3 scripts/plain_language_scan.py --text "$PRIVATE_DRAFT"
```

Clear every required fix. Review all suggestions for length, reading level, passive voice, nouns used in place of verbs and punctuation.

Short text can fool a reading score. Read each post aloud and check every definition yourself. Never upload a draft to a public check.

Show the owner the final ordered posts, links, images and alt text. Only explicit owner approval of that version for that channel authorizes posting.

Changes require fresh review and approval. A clean scan, accepted report or merge grants no posting permission.

After publication, record the public URL against the covered report. Link any later correction to the original and the revised evidence.

Review and approve corrections the same way. Track publication separately from weekly coverage.

## Origin

Adapted from the owner’s [writing rules](https://github.com/billyweisberg/ai-workflow/blob/2ccd5d2af9bf1c1d8c486f4d3db80d2681389f8c/workflow/layers/core/files/CLAUDE.md) and [scanner](https://github.com/billyweisberg/ai-workflow/blob/2ccd5d2af9bf1c1d8c486f4d3db80d2681389f8c/workflow/layers/core/files/scripts/plain_language_scan.py). The local pattern file adds research identifiers.

The owner adopted these rules on December 25, 2026 in Denver. They apply before the first private X draft and to future updates.
