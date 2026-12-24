# Codon field investigation

Independent inventory of work by Donovan, Jones and Winter and by Logvinovich and Perez. The existence of a relationship is an open question.

Start with the [Phase 0 report](reports/PHASE_00_INITIALIZATION.md), [source manifest](references/SOURCE_MANIFEST.md) and [research plan](research/RESEARCH_PLAN.md). Phase 0 ends at human review.

## Local setup

Python 3.11+ is sufficient for the inventory tools. The local environment used Python 3.13.15. No scientific packages are required for this phase.

```sh
python3 -m venv .venv
.venv/bin/python -m unittest discover -s tests
```

The [independent checkout](upstream/README.md) and private web snapshots are intentionally absent from the parent Git history. After acquiring both sets of sources, check their identity offline from the project root.

```sh
.venv/bin/python -m src.codon_field_investigation.verify_sources
```

This reads files and Git metadata only. It never imports the research engines. The optional uv lock describes this project alone.
