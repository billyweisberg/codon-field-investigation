# Phase 0 · Research initialization

**2026-12-24 UTC · Complete for human review · No scientific runs**

The four primary texts are available locally. **The upstream checkout cannot be assumed to reproduce the reported 100-taxon panel offline.** Both Paper III result files name the same 100 inputs. Only 99 filenames occur in the cache. The catalog supplies direct accession identifiers for just 54, and the advertised supplementary manifest is absent.

This review establishes which materials were acquired and where the records disagree. It makes no finding about the validity of either programme or a relationship between them. No upstream code, self-tests, notebooks or genome experiments were run. No unified model was implemented.

## 1. Repository and environment

The parent was clean on `main`, tracking `origin/main`, at `1145fb27052d4678f4c6568e95f8a64dc100b147f70e0ac3e26166c01baf0b55`. It contained only `README.md` outside Git metadata. The host reported Darwin arm64, 14 logical CPUs, 24 GiB RAM and about 490 GiB free disk at inspection. Git was 2.50.1 (Apple Git-155), Python 3.13.15 and uv 0.8.13.

| Local path | Purpose |
|---|---|
| `README.md`, `AGENTS.md` | Setup, offline checks and research constraints |
| `pyproject.toml`, `.python-version`, `uv.lock`, `.venv/` | Python 3.11+ project with a local 3.13 environment and no third-party runtime dependencies |
| `research/` | [Plan](../research/RESEARCH_PLAN.md), [questions](../research/RESEARCH_QUESTIONS.md), [hypotheses](../research/HYPOTHESIS_REGISTER.md), [claims](../research/CLAIM_REGISTER.md), [decisions](../research/DECISION_LOG.md) and [glossary](../research/GLOSSARY.md) |
| `references/` | [Manifest](../references/SOURCE_MANIFEST.md), [checksums](../references/files.tsv), [deposit comparison](../references/zenodo_files.tsv), [input comparison](../references/paper_iii_inputs.tsv) and ignored local copies |
| `upstream/` | [Restoration instructions](../upstream/README.md) and independent `codon-torus-syntax/` checkout |
| `src/codon_field_investigation/`, `tests/` | Standard-library inventory checker and local tests |
| `investigations/`, `notebooks/`, `experiments/` | Reserved for later approved work |
| `data/`, `results/`, `reports/` | Separate local inputs, generated outputs and human-readable reports |

Git excludes local environments, caches, scratch files, private references, independent clones, dataset payloads and generated experiment outputs. Source documentation and the compact inventory tables remain trackable. The upstream copy and private snapshots live on this machine and must be restored separately on a fresh clone.

## 2. Acquired sources and versions

**W1–W4.** The [article page](https://fractalfield.com/mathematicsoffusion/originalpublication.html) and [longer discussion](https://fractalfield.com/mathematicsoffusion/) both link directly to the lowercase [technical PDF](https://fractalfield.com/mathematicsoffusion/mathematicsoffusion.pdf). The PDF credits William Donovan, Martin Jones and Dan Winter. The title is *Compressions, The Hydrogen Atom, and Phase Conjugation*. The site gives 17 May 2012, while PDF metadata gives 16 May 2012. Preserve both. The 29-page local copy is `references/local/winter/mathematicsoffusion.pdf`. The [DNA Ring page](https://www.goldenmean.info/dnaring/) is a separate contextual source. All three HTML bodies and the PDF are archived locally with SHA-256 and HTTP dates. Redistribution permission was not established.

**L0.** [Dr-Logvinovich/codon-torus-syntax](https://github.com/Dr-Logvinovich/codon-torus-syntax/tree/293afddb5a804978b8047803f861474545aae83d) was acquired at `293afddb5a804978b8047803f861474545aae83d` (2026-11-24). The shallow checkout retains its own origin and clean working tree. It uses Git SHA-1 while the parent uses Git SHA-256. The root license is MIT, copyright 2026 Victor Logvinovich and Jean-Claude Perez. The three preprint deposits list CC BY 4.0. Third-party data provenance and rights need separate consideration.

### Papers, verification engines and internal versions

The labels in the second column follow the upstream README. All three PDFs and all three primary scripts match the specific Zenodo records by published checksum and size. Each row links to the matched deposit.

| Source | Paper and label | Python engine | Other version evidence |
|---|---|---|---|
| [L1](https://doi.org/10.5281/zenodo.23479667) | *From Form to Program*, v14.8, 34 pp. | `super_codon_proof_v14_8.py` | Header v14.6. Supplied JSONs span 14.6, 14.7 and 14.8. |
| [L2](https://doi.org/10.5281/zenodo.23695321) | *The Double-Stranded Codon Torus*, v3.5, 33 pp. | `codon_torus_real_audit_v3_bnt162b2.py` | Header v3.1. Core JSON v3.2, supplementary duplex audit v3.5. |
| [L3](https://doi.org/10.5281/zenodo.24424898) | *The Codon Memory Spectrum*, v3.2, 52 pp. | `codon_memory_spectrum_v3.py` | Script constant and spectrum JSON 3.0, directory v31, decoder JSON 3.2-decoder. |

Paper III's README DOI [24242062](https://doi.org/10.5281/zenodo.24242062) groups multiple deposits. Two contain identically named v3 PDFs with different byte lengths. The checked-out PDF matches **24424898**. The [source manifest](../references/SOURCE_MANIFEST.md) records filenames, alternate identifiers, dates and ZIP member hashes. A matching file establishes version identity to the precision of that comparison. It cannot establish which script generated every stored result.

## 3. Upstream code and output inventory

The frozen tree has **215 tracked files**, totaling 1,151,377,324 bytes before Git metadata. The root includes three PDFs, three Python engines, `run_all_audits.sh`, `README.md`, `CITATION.cff`, `LICENSE` and `Cadon_DNA.mp4`. The two files in `.github/` cover CI and funding. The remaining directories hold 150 cache files and 52 precomputed result files.

- **I** handles conditional sequence statistics, resampling, transfer comparisons and auxiliary audits. It exposes `self_test_invariants` and a self-test mode. The source default seed is 20261011. The shipped smoke configuration caps records at 400.
- **II** contains `self_test_torus_theorems`, finite-state checks, information decompositions, a nine-genome audit, a locus analysis, a supplementary construct audit and figure generation. The saved main result lists 9,834,024 test transitions across nine entries.
- **III** includes its own self-test, multi-lag analysis, decoder, plotting from saved JSON, checkpoint support and optional downloads. The saved spectrum configuration specifies a 6,000-gene cap per taxon, hash ordering, maximum lag 60, backoff kernel and an 80% training setting. Its optional seeded Monte Carlo check was set to zero.
- **Runner and CI.** `run_all_audits.sh` lines 35–140 orchestrate I and II, including an optional bootstrap stage. It can install packages, fetch inputs and write into the source tree. `.github/workflows/ci.yml` uses Python 3.11 on Ubuntu to compile and self-test I and II. Neither runs III. A passing CI status would have limited scope.

### Precomputed results

All counts and timings here come from the authors' files. The label `results_verified` is the upstream directory name.

| Location under L0 | Paper | Contents |
|---|---|---|
| `results_verified/01_codon_torus_and_bnt162b2_v3_5/` | II | `codon_torus_audit_v3` and `bnt162b2_duplex_audit` JSON/Markdown pairs, eight figures in both PNG and PDF. The supplementary JSON lists eight constructs. |
| `results_verified/02_intron_exon_p53_ras_v14_6/` | I | `p53_intron_exon_audit` JSON/Markdown, 14 loci and logs |
| `results_verified/03_frontier_and_jcvi_syn_v14_7/` | I | `frontier_audit` JSON/Markdown, 13 summary rows, synthetic record comparisons and logs |
| `results_verified/04_viral_trojan_and_maxcai_crash_v14_8/` | I | `chimera_hgt_trojan_audit` JSON/Markdown and logs |
| `results_verified/05_biosphere_55taxa_smoke/` | I | `results_smoke.json`, `report_smoke.md` and log. 55 species entries, 180 transfer entries. |
| `results_memory_v31_100/` | III | 14 files. `memory_spectrum_v30.json.zip` holds final and partial JSONs. Also Markdown, `matrix_cache_v30.npz` and 11 PNGs. README links this to appendix tables A1–A6. |
| `results_decoder_v32_100/` | III | `functional_decoder_v32.json`, Markdown and figure 8 PNG. README links this to table A7. |

The three output directories contain 4,227,114, 38,730,967 and 7,459,632 bytes respectively, in the order verified, memory, decoder. In stages 02–04 each named log duplicates its stage's master log byte for byte. The duplicates do not represent separate runs.

## 4. Dataset inventory and missing materials

The `cds_cache/` directory contains 1,080,837,994 bytes, including its one-line README. Counts below describe files on disk. They do not authenticate the sequences against original databases.

| Cache location | Files | Inventory |
|---|---:|---|
| Root `*.fna.gz` | 100 | 99 cellular filenames from Paper III and one SARS-CoV-2 control used in Paper I. All 55 smoke-result filenames are present. |
| `frontier_cds/` | 13 | Additional compressed CDS archives |
| `refseqgene_gb/` | 16 | 14 human NG records and two JCVI GenBank records |
| `chimera_entrez_cache/` | 14 | FASTA files including viral, organelle and human records |
| `ncbi_live_viral/` | 5 | FASTA reference and construct records |
| Root chromosome 17 FASTA | 1 | `chr17_17q22_55154472_55254472.fasta`. Preserve the supplied coordinate convention pending review. |
| `README.md` | 1 | Cache description |

The two final L3 JSONs agree on 100 species, clades, table IDs and filenames. They cover 13 clades and translation tables 1, 4, 6, 11 and 12. Summing stored `parse_stats` gives 521,837 kept genes and 265,535,126 codons in each. These are metadata totals, without recounting sequences.

### Reproducibility gaps

1. **One named input is missing.** Both L3 bundles identify `Salmo_salar` with `GCF_965601325.2_fSalSal1_cds_from_genomic.fna.gz`. That file is absent. The extra archive is `GCF_009858895.2_ASM985889v3_cds_from_genomic.fna.gz`. Equal file counts obscure the different membership.
2. **The mapping file is absent.** L0 advertises `cds_cache/manifest_v30.json`. The L3 script's `BIOSPHERE_100` has 54 fixed accession bases and 46 entries set to `None`. Of the latter, 45 filenames occur in the cache. Source lines 613–814 and 7147–7172 indicate that a clean, isolated checkout without supplemental mappings or downloads would select only the 54 directly mapped entries. This is a static prediction. The [100-row comparison](../references/paper_iii_inputs.tsv) records these gaps and leaves the upstream manifest absent.
3. **Saved and documented execution differ.** The saved spectrum configuration enables auto-download and resume. The README example omits both. Discovery also checks other directories and mounted volumes, and can choose a larger file sharing an accession base. The decoder's saved output directory ends in `_v2` unlike the shipped folder. No original machine environment or input checksum log was established.
4. **Packaging limits replay.** The README's uncompressed spectrum JSON path is absent. The replot branch reads plain text, while the repository distributes a ZIP with two JSONs. Stage 06 full bootstrap outputs are absent in L0. Stage 05 is a smoke run. Its log also records a skipped optional mitochondrial assembly.
5. **All supplied source URLs were accessible.** The inventory does not establish an external publication history for W4. HTML-linked media, historical Git revisions and separate deposit-only files were outside this snapshot. The [deposit table](../references/zenodo_files.tsv) identifies earlier engines, TeX and archive files available separately. No missing input was fetched or silently substituted.

## 5. Computational requirements

The upstream README advertises Python 3.9+. CI uses 3.11. Static imports indicate NumPy in all three engines, plus guarded SciPy statistics and Matplotlib plotting in II and III. Some statistics can become undefined without SciPy. The Bash runner uses Python, pip and standard Unix utilities. Network fallbacks use the Python standard library. No upstream package lock, GPU requirement or explicit process pool was identified. Numerical libraries may still use multiple threads.

| Workload | Evidence from supplied artifacts | Planning estimate for one sequential process |
|---|---|---|
| I, frontier and smoke | Sum of 13 frontier log durations ≈436 s and 55 smoke durations ≈364 s, counting each master log once | About 13 min of logged work combined. Allow tens of minutes for these stages with overhead. |
| I, optional full bootstrap | Runner specifies 8,000 records, 120 bootstrap replicates and additional nested null repetitions. No complete corresponding run in L0. | Reserve hours, potentially longer. No reliable upper bound from the smoke run. |
| II, nine taxa and supplementary work | Nine reference entries, about 9.8 million held-out transitions, eight supplementary entries and figure rendering. No total time identified. | Tentatively minutes to an hour with cached inputs. Low confidence. |
| III, spectrum | Final JSON `runtime_seconds` = 14,971.88, approximately 4 h 10 min. Resume was enabled. | Budget several hours. The stored timer may exclude prior work and final rendering. |
| III, decoder | Final JSON `runtime_seconds` = 1,283.13, approximately 21 min 23 s. | Budget tens of minutes. |

No local benchmarks were performed. Hardware, numerical libraries, cache behavior, plotting, checkpoint reuse and network delays can shift them. The runner's 600-second value is passed as a request timeout and does not bound a full run.

- **Memory.** No peak resident memory was reported. For planning, allow 4–8 GiB per isolated I or II process and 8–16 GiB for III. These are conservative reservations for decompression, Python records, arrays, JSON and figures. A single 64 × 64 float64 matrix is 32 KiB, while retaining multiple per-lag objects and decoded records costs substantially more. Measure peak usage before setting a hard limit.
- **Storage.** The actual shallow checkout occupies about 2.1 GiB including Git objects. The two JSON members together occupy 125,458,000 bytes uncompressed. Reserve another 3–5 GiB for a disposable working copy, environment, figures, checkpoints and temporary outputs if later approved. Extended runs could require more.
- **Dependencies.** The local lock covers only the Phase 0 tools. For a later reproduction, capture Python, NumPy, SciPy, Matplotlib, BLAS implementation and thread settings in a separate environment. No upstream package installation occurred here.

## 6. Checks, interpretation and next decisions

The local tests cover inventory shape, cross-table consistency and detection of missing, truncated and changed files. The offline checker compared 219 file sizes and SHA-256 digests with zero discrepancies and confirmed the upstream revision and clean status. All 215 files also matched the pinned Git tree's blob IDs. Recheck from the project root with the [README commands](../README.md).

These checks establish a reproducible inventory. They leave the mathematical proofs, empirical claims and physical interpretations unevaluated. W1 warns about equation rendering. Preserve rendered W4 notation, record ambiguities explicitly and distinguish physical phase conjugation from discrete reverse complementation. Similar terms, geometric illustrations or selected numbers cannot demonstrate a mapping.

**Recommended next steps for human review**

1. Decide whether to seek the original salmon archive, accession manifest, checksums and run environment from the authors before any reproduction. Keep the acquired snapshot immutable.
2. Review the exact paper-to-engine versions and the absence of full bootstrap outputs. Decide which claims have sufficient provenance for later review.
3. If a further phase is approved, begin with separate page-level definition and assumption audits. Require an explicit comparison criterion and a credible negative outcome before evaluating a possible relationship.

**Stop point.** No later phase has begun.
