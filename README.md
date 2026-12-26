# Codon field investigation

Independent inventory of work by Donovan, Jones and Winter and by Logvinovich and Perez. The existence of a relationship is an open question.

Read the [research vision](research/RESEARCH_VISION.md) and [roadmap](research/RESEARCH_PLAN.md).

**Phase 1A is underway.** The [common-time investigation](investigations/R-009/reconciliation.md) is complete. See the [first Friday report](reports/weekly/2026-12-26.md) for findings, corrections and open questions.

Start with [project state](PROJECT_STATE.md), the [working agreement](AGENTS.md) and the [session protocol](docs/SESSION_PROTOCOL.md). Check live PRs before following the [tracker](TRACKER.md). The [operating model](docs/OPERATING_MODEL.md) explains who reviews and who can authorize new work.

For the evidence and its limits, read the [Phase 0 report](reports/PHASE_00_INITIALIZATION.md), [source manifest](references/SOURCE_MANIFEST.md) and [research plan](research/RESEARCH_PLAN.md).

## Local setup

Run discovery offline from the project root. The second check also requires the local source copies. Use Git with SHA-256 support and Python 3.11+. The local environment used Python 3.13.15. No scientific packages are required for this phase.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m unittest discover -s tests -v
```

Discovery runs inventory tests and the [Markdown link check](tests/test_markdown_links.py) in a Git checkout, including in [CI](.github/workflows/inventory.yml). It reads working copies of tracked Markdown and checks single-line inline relative file links against tracked files present on disk. Stage intended additions before testing. Fenced examples (backticks or tildes), simple inline code, external URLs and root-relative paths are skipped. It checks file paths only, without verifying fragments, reference links, HTML or complex Markdown such as nested parentheses.

The [independent checkout](upstream/README.md) and private web snapshots are intentionally absent from the parent Git history. After acquiring both sets of sources, check their identity offline from the project root.

```sh
.venv/bin/python -m src.codon_field_investigation.verify_sources
```

This reads files and Git metadata only. It never imports the research engines. The optional uv lock describes this project alone.
