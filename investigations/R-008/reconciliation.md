# R-008 · What can be carried forward?

Pass 2 · Codex · 2026-12-24 UTC · [D10](../../research/DECISION_LOG.md) · [brief](../../handoffs/investigations/phase-1a-convergence.md)

**The finite identity survives. The proposed infinite stationary field does not follow.** The best supporting reading gives exactly the same positive root at every cutoff. It even optimizes an alternative finite slope. At that very root, both the origin field and the signed frequency moment diverge as the cutoff increases. The stated phase replacement changes the signs of the odd terms.

I committed [Pass 1](independent-review.md) alone at [e00bb62](https://github.com/billyweisberg/codon-field-investigation/commit/e00bb62a827225785bb4dc145c3c4021c4372b11135573c91e47f89f3d0c6c51), parent `20d39acf91961db0c68754ac8808eeb04c1bd06f38d444d5840eef4fad9d26d8`. Its exposure note applies. I then compared the prior investigations at main `798e16ef5cf76f8b9c16aef3c01d0058e290da48f6b3c9237b97783af0cd6eb9`, the registers and [M1–M2](../../references/R-008-sources.md). No edits to Pass 1. New here are the finite slope and its failure in the limit, a frequency-addition reading, an endpoint sensitivity check, and the theorem comparisons.

## Equation records and premises

**Source notation.** [Pass 1 §1](independent-review.md) preserves [W4](../../references/SOURCE_MANIFEST.md) by exact digest and rendered locators. E04 below refers to W4 printed pp. 2–3, (4)–(5). E05 refers to §3.1 (8) and the phase line. E06 refers to (9), the following coefficient line and p. 4 normalization. See [W-03 and W-05](../../research/CLAIM_REGISTER.md). All alternatives below are local under [A-007–A-009](../../research/ASSUMPTION_REGISTER.md).

**Alternative readings.** S keeps all finite interior indices, T assigns the last two weights $0,1/N$, U keeps the negative penultimate term, V changes T's second-index weight to match (5). Only T gives the exact factorization below with the stated §3.1 prefix. Here $N$ is the last index from zero, $g=(1+\sqrt5)/2$, $u=\omega_o t$ and $r>0$. The field and ratio derivatives have amplitude units. Formulas use the common amplitude unit of Pass 1.

### E04 · Field and derivative

**Independent derivation and comparison.** [R-006 E01–E03](../R-006/origin.md), [its independent check](../R-006/independent-review.md) and [R-007 Pass 1](../R-007/independent-review.md) agree with the four-mode calculation. Evaluate at zero position first. The common factor $-iu$ belongs in the ratio derivative. Dividing at nonzero time and continuing the quotient to zero recovers a polynomial for each finite row. Dividing at zero is invalid. Fixing real momenta and enforcing (3) together can eliminate the comparison interval. With (3) alone, real wave numbers for *all* modes require $\hbar\omega_o\ge mc^2$ at $r\ge1$ and are impossible for $0<r<1$ with positive mass and finite base frequency. The subunit tests are mathematical controls.

Each finite origin value still ties across ratios, but no finite-valued tie passes to S or T in the limit. The termwise derivative fails at nonzero time for $r\ge1$ under S. Pass 1 §5 separately proves that the summed field cannot be differentiable at a point of an open ratio interval above 1 on which the ordinary field exists throughout, for fixed $u\ne0$. The localized average isolates a coefficient of size $1/N$ while a differentiable function would give exponentially small averages. This argument uses an interval in **ratio**. The almost-everywhere result in §4 uses an interval in **time** at fixed ratio. Neither replaces the other.

### E05 · What the phase condition tests

**Independent derivation and comparison.** The choice $B_n=-i$ identifies (8)'s middle expression with the finite continued quotient. $B_n=0$ tests only a component. Neither choice changes the factor $\cos(n\pi)=(-1)^n$ at the stated substitution. For T the signed residual at $g$ is $-2gG_{N-2}(-g)$, where $G_j(r)=\sum_{k=0}^{j-1}r^k$. Its magnitude diverges. Taking only even phases would supply a new premise. Evaluating the field at one time, sampling each term at its own indexed time and differentiating along that sampling rule are distinct operations (Pass 1 §6). No common time is presumed or sought here.

### E06 · Strongest supporting interpretation and its limits

**Independent derivation and comparison.** [R-007 Pass 2](../R-007/reconciliation.md) proposes A-006 as an explanation of the finite quadratic. T gives that explanation a direct extension. In base-frequency units, sum the residuals of successive triplets with equal weight,

$$
\sum_{k=0}^{N-3}(r^{k+2}-r^{k+1}-r^k)
=(r^2-r-1)G_{N-2}(r)=P_N^T(r).
$$

This accounts algebraically for the doubled negative linear coefficient, zero penultimate coefficient and positive final coefficient. Dividing the coefficient of $r^{n-1}$ by $n$ reproduces T, including $A_2=-1$ once there are at least two triplets. A single triplet reproduces the finite (5) list at indices 1–3. W4 does not specify this sum of residuals as an objective. Its infinite series **by triplets** is identically zero at $g$ term by term. Collecting by powers first leaves S, which diverges there. Absolute convergence for $0<r<1$ permits collecting there. At $g$ the individual powers grow and the cancellations at the moving edge are essential.

For real rows let $M_N=\sum_{n=0}^N a_n r^n$. Then $M'_N=P_N^T$ for T, so $M_N$ has a strict global minimum at $g$ on the positive axis. Its curvature there is $\sqrt5 G_{N-2}(g)$. A-003's signed imaginary slope $-\omega_o M_N$ in field units per time is maximal there. Yet consecutive moments at $g$ differ by

$$
M_{N+1}(g)-M_N(g)
=g^{N-1}\left(\frac{g^2}{N+1}-\frac gN-\frac1{N-1}\right)
=-g^{N-1}\left(\frac{g^2}{N(N+1)}+\frac1{N(N-1)}\right).
$$

The increments tend to $-\infty$. Thus even this favorable observable has no finite limiting value there. For each cutoff the imaginary part of $L_N(z)$ divided by $u$ tends as $u\to0$ to $-rP_N^T(r^2)$, nonzero at $g$. By continuity this excludes nearby nonzero-time complex zeros for that cutoff, as in R-006. The neighborhood need not be uniform in $N$.

As a sensitivity check, using the **count** $N+1$ as denominator in the last weight while retaining index $N$ subtracts $r^{N-1}/(N+1)$ from T. This differs from merely reindexing the same rule. The residual tends to $-\infty$ at $g$, yet after dividing by $G_{N-2}$ it tends locally uniformly to $r^2-r-1$ above 1. Indeed $r^{N-1}/G_{N-2}\le r^2$ there. For large $N$ there is a root between $g$ and any fixed $g+\epsilon$ by signs, so a sequence of roots tends to $g$. Even an asymptotically equivalent endpoint rule can change the unscaled verdict.

## Literature checks

* **[M1](https://www.jirka.org/ra/realanal.pdf#page=90), v6.3, §2.5.3, Proposition 2.5.9 and Examples 2.5.10–11, p. 90.** Apply the necessary zero-term test to real and imaginary parts. S's complex weighted terms have modulus $r^{n-1}$ from index 3, so they cannot both tend to zero for $r\ge1$. The unweighted terms tend to zero but their moduli have the divergent harmonic sum. T is a sequence of different rows. This is why Pass 1 uses row differences for T.
* **[M1 §6.2, Theorem 6.2.10](https://www.jirka.org/ra/realanal.pdf#page=239), p. 239.** For each component on a bounded closed positive ratio interval, the rows are continuously differentiable. Uniform derivative convergence plus convergence of the fields at one point would give a differentiable limit with that derivative. At zero time the second hypothesis fails everywhere. At nonzero time below 1 it still fails. On intervals above 1 the first fails even pointwise for S and T. Both hold for the geometric control of Pass 1 §5. Example 6.2.9 on the same page illustrates the danger of pointwise derivative limits alone.
* **[M2](https://encyclopediaofmath.org/w/index.php?title=Lacunary_trigonometric_series&oldid=60259), lines 89–104, (1), (3), and lines 110–111.** For integer $r\ge2$ the time frequencies $r^n$ are integer harmonics with constant successive ratio $r>1$. The real cosine and imaginary sine tails separately have square-summable coefficients. The lacunary Fourier series result gives convergence almost everywhere. Convergence on every point of an interval would require absolute coefficient summability, which fails. The differentiability statement needs coefficients $o(1/r^n)$ and concerns the trigonometric variable. Neither that decay nor a ratio derivative is supplied. I do not assume the periodic Fourier result extends to $g$. Pass 1's block proof uses frequency separation directly and covers noninteger $r>1$. M2 is a survey, not a verification of the original historical papers.

## Disposition for independent review

[**F-003**](../../research/FINDINGS.md) distinguishes the fixed series, row cancellation, and an extra normalized polynomial. The only direct stationary tests carried forward are finite true derivatives at a common event, or equivalent finite complex zero tests at nonzero time with fixed weights. The signed substitution is an algebraic implication to check, and the unsigned polynomial is available as a separate constraint. A subsequent study would need a specified field, time rule, coefficient law including $B_n$, normalization, real objective and a limit justified on its domain. No assertion about every possible regularization, every exceptional time, author intent or physical effect follows. Stop before R-009 or (10).
