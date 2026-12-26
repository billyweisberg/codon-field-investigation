# R-010 · Comparison sources

Consulted after [Pass 1](https://github.com/billyweisberg/codon-field-investigation/commit/18b775bbe8847c4036988425466646baf16b7a610bc042414d7163a8754be620). Both PDF retrievals returned HTTP 200 on 2026-12-26 at 04:13:02 UTC (HTTP Date, also local UTC). Preserve the files privately under ignored `references/local/r010/`. No redistribution rights assumed. These are separate from [W4](SOURCE_MANIFEST.md) and the [219-file inventory](files.tsv).

| ID and retrieval URL | Revision and rendered locator | Local file, bytes and SHA-256 |
|---|---|---|
| [M5 · B. Zwiebach, MIT 8.04 Quantum Physics I, Lecture 4](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/0c07cbdc9c352c39eb9539b31ded90d7_MIT8_04S16_LecNotes4.pdf#page=1) | MIT OpenCourseWare, Spring 2016, dated 2016-02-18, p. 1, §1 opening paragraph and (1.2). Momentum magnitude and wavelength. | `M5.pdf` 272311 `eb68e4d59ea7d565cb19b61dcbccf1b26fc6b996e356ad42b3e672da1cb68c47` |
| [M6 · P. Busch, P. Lahti and R. F. Werner, Measurement uncertainty relations](https://arxiv.org/pdf/1312.4392) | [arXiv:1312.4392v2](https://arxiv.org/abs/1312.4392v2), stamped 2014-04-30, manuscript revision dated 2014-03-29, pp. 1–2 §I through (1), p. 7 §III.B (13) and following paragraph. Preparation, measurement and spreads. | `M6.pdf` 851611 `17967070d1cd27ac7cd1c39c3298954236a9868f707bf79386b1ad8ef29a069d` |

Check with `wc -c references/local/r010/*.pdf` and `shasum -a 256 references/local/r010/*.pdf`. Page numbers match PDF sheets at the cited locations. [E10–E12](../investigations/R-010/reconciliation.md) apply only the specified conventions and distinctions. Neither source tests the proposal in W4.
