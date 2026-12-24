# Decision log

All entries dated 2026-12-24 UTC. Append later decisions with their rationale and any superseded ID.

| ID | Decision | Basis and consequence |
|---|---|---|
| D01 | Maintain an ignored standalone shallow checkout and record its exact Git object IDs. | Parent and upstream use different Git object formats. Avoid importing roughly 1 GiB of upstream data, preserve upstream provenance and permit independent restoration. |
| D02 | Keep downloaded Winter pages and PDF local. | The pages link directly to a research download. No general redistribution terms were identified. Preserve hashes and source URLs in Git. |
| D03 | Keep paper, code, output and citation versions separate. | Header strings, README labels and output metadata differ. Use file identities and record-specific DOIs. |
| D04 | Preserve the cache as received. | Missing salmon input, absent accession manifest and an extra viral control are observations. Do not substitute records, create an upstream manifest or silently change a cohort. |
| D05 | Use only standard-library Python for project checks. | Upstream packages are unpinned. No need to install or execute them for inventory. The PDF inspection tools were external to the project environment. |
| D06 | Stop at human review. | Neither scientific reproduction nor model development is authorized by Phase 0. No inference from shared language or apparent geometry. |
