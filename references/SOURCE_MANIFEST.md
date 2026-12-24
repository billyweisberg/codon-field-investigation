# Source manifest

Snapshot date 2026-12-24 UTC. Paths below are relative to the project root unless specified. The [file inventory](files.tsv) is the authoritative list of byte lengths and SHA-256 digests for 219 local files. Hashes identify copies. They do not establish authorship, scientific correctness or the inputs used on another machine.

## Donovan, Jones and Winter

All four public URLs returned HTTP 200 over HTTPS with no change of effective URL. Times are from the HTTP Date and Last-Modified headers in UTC. Preserve the downloaded bodies under `references/local/winter/`, outside parent Git history. The HTML snapshots omit linked assets. No general redistribution license was identified in the reviewed material. The article pages explicitly offer the PDF for download. Keep copies for local research only.

| ID | Source | Local name | Retrieved on snapshot date | Last modified |
|---|---|---|---|---|
| W1 | [Article page](https://fractalfield.com/mathematicsoffusion/originalpublication.html) | `originalpublication.html` | 19:16:42 | 2025-11-20 10:11:26 |
| W2 | [Extended discussion](https://fractalfield.com/mathematicsoffusion/) | `discussion.html` | 19:16:43 | 2018-07-14 19:59:49 |
| W3 | [DNA Ring](https://www.goldenmean.info/dnaring/) | `dnaring.html` | 19:16:44 | 2026-05-17 07:19:53 |
| W4 | [Technical article PDF](https://fractalfield.com/mathematicsoffusion/mathematicsoffusion.pdf) | `mathematicsoffusion.pdf` | 19:16:51 | 2012-05-16 20:30:34 |

W1 and W2 each link to `mathematicsoffusion.pdf` with a lowercase m. The title page credits William Donovan, Martin Jones and Dan Winter in that order. The main title is *Compressions, The Hydrogen Atom, and Phase Conjugation*. The subtitle begins *New Golden Mathematics of Fusion/Implosion*. W1 uses “Donavan” in the prologue and “Donovan” in the byline. W1 dates the article 17 May 2012. W4's creation and modification fields both read 16 May 2012 at 16:16:53 −04:00. The PDF contains 29 pages, including front matter, PDF format 1.4, producer MiKTeX pdfTeX-1.40.11. The date on the web page, file timestamp and later page edits serve different purposes. No separate edition identifier or journal publication record was established.

W4 is 878,030 bytes with SHA-256 `ac6e2b0f94a4c5ab13430af5759315176ab021ddf772766eb85f4c18602d34e4`. Use the rendered pages for future transcription. W1 warns of HTML equation rendering issues. Treat W2 and W3 as separately dated context.

## Logvinovich and Perez

**L0** · [Repository](https://github.com/Dr-Logvinovich/codon-torus-syntax) · [frozen tree](https://github.com/Dr-Logvinovich/codon-torus-syntax/tree/293afddb5a804978b8047803f861474545aae83d) · [commit](https://github.com/Dr-Logvinovich/codon-torus-syntax/commit/293afddb5a804978b8047803f861474545aae83d)

- Local root `upstream/codon-torus-syntax/`. Independent shallow Git clone, depth one, no tags fetched, default branch `main` at acquisition.
- Commit `293afddb5a804978b8047803f861474545aae83d`, committed 2026-11-24 08:38:22 UTC. Tree `c840e5fa9310cf14aec255d5f73239984ae18fb8`. The remote tag `v3.2` pointed at `d06d2c23c449b4c9d1db25c1eb95eb59424524a5`, a different object.
- Checked all 215 local files against paths, lengths and Git blob IDs from the [recursive tree](https://api.github.com/repos/Dr-Logvinovich/codon-torus-syntax/git/trees/293afddb5a804978b8047803f861474545aae83d?recursive=1). Total content 1,151,377,324 bytes excluding `.git`.
- [LICENSE](https://github.com/Dr-Logvinovich/codon-torus-syntax/blob/293afddb5a804978b8047803f861474545aae83d/LICENSE) states MIT, copyright 2026 Victor Logvinovich and Jean-Claude Perez. Retain the notice. The three Zenodo records separately list CC BY 4.0. Do not extrapolate a blanket license to third-party archives or W1–W4.
- `CITATION.cff` gives `v14.8-v3.5` dated 2026-10-27, covering I and II. Use the individual records for the preprints. Version labels below come from the repository README. The Zenodo API's metadata version field was unset. Dates are record publication dates.

| ID | Preprint by Victor Logvinovich and Jean-Claude Perez (short title) | README label | PDF in L0 | Pages | Specific record | Concept DOI |
|---|---|---|---|---:|---|---|
| L1 | From Form to Program | v14.8 | `code_logos_perez_v14_8.tex.pdf` | 34 | [2026-10-19 · 23479667](https://doi.org/10.5281/zenodo.23479667) | [23287684](https://doi.org/10.5281/zenodo.23287684) |
| L2 | The Double-Stranded Codon Torus | v3.5 | `codon_torus_logos_perez_v3.tex.pdf` | 33 | [2026-10-27 · 23695321](https://doi.org/10.5281/zenodo.23695321) | [23508080](https://doi.org/10.5281/zenodo.23508080) |
| L3 | The Codon Memory Spectrum on the Double-Stranded Torus | v3.2 | `Codon_Memory_Spectrum_v3.pdf` | 52 | [2026-11-21 · 24424898](https://doi.org/10.5281/zenodo.24424898) | [24242062](https://doi.org/10.5281/zenodo.24242062) |

Inspected the four PDF title pages visually and checked page counts. For L3, the [DataCite concept record](https://api.datacite.org/dois/10.5281/zenodo.24242062) lists three child records. [24242063](https://zenodo.org/records/24242063) has a v2 filename. [24407080](https://zenodo.org/records/24407080) has the same v3 filename as the checkout but a different size (3,377,232 bytes). [24424898](https://zenodo.org/records/24424898) matches the checkout at 4,187,417 bytes and MD5 `a34bf39eaeb1946958cf2957499aa455`.

The [Zenodo comparison](zenodo_files.tsv) records file metadata from [I](https://zenodo.org/api/records/23479667), [II](https://zenodo.org/api/records/23695321) and [III](https://zenodo.org/api/records/24424898). Of 88 deposit entries, 75 match local file lengths and publisher-supplied MD5 values, including each PDF, each primary engine and both final L3 JSONs. Thirteen have no same-name counterpart, including TeX sources, earlier scripts and ZIPs. The comparison identifies files by basename and checks the final spectrum JSON inside its ZIP. It does not equate archive contents with directories or independently download every deposit. SHA-256 in `files.tsv` is the local integrity reference.

## Results and cache provenance

The [Paper III input comparison](paper_iii_inputs.tsv) records the two final result arrays' common species, clade, translation table and filename alongside the literal `BIOSPHERE_100` accession field. `None` means no accession in the script catalog. `yes` means an exact basename in the cache root. This is inventory evidence only. It does not replace the missing upstream manifest or establish original run-time byte identity.

The final memory JSON is a member of `results_memory_v31_100/memory_spectrum_v30.json.zip`. Read in place for inventory. Keep the two members distinct.

| Member | Bytes | SHA-256 |
|---|---:|---|
| `memory_spectrum_v30.json` | 63,170,556 | `acc06f390b26268da616a1a46d22fa88ed58d5ad6e53fdedf0ee24ce7d08746f` |
| `memory_spectrum_v30.partial.json` | 62,287,444 | `4b4c584bdd9f58c863cace4f372d65e8e1702e7105fee29fc4dc69bfebae2355` |

## Restoring a fresh workspace

Follow the [checkout instructions](../upstream/README.md). Where permitted, save the four W URLs above as unchanged response bodies using their local names. Never overwrite a differing snapshot. From the root run `.venv/bin/python -m src.codon_field_investigation.verify_sources`. Compare drift to the recorded revision and hashes before considering any update. Changes to live pages may prevent exact recovery. See the [report](../reports/PHASE_00_INITIALIZATION.md) for output paths and outstanding discrepancies.
