# R-009 · Which phases can share a clock?

Pass 2 · Codex · 2026-12-25 UTC · [D11](../../research/DECISION_LOG.md) · [brief](../../handoffs/investigations/phase-1a-synchronization.md) · [F-004](../../research/FINDINGS.md)

**Verdict for review.** No ratio gives the literal common event on 1–3. The most favorable finite interpretation uses the signs to choose target phases and treats a peak as an arbitrarily close approach to the triangle bound. The golden ratio succeeds for (5) with positive real $C$ under this change. It never reaches that bound. The same near returns that help finite sums can give divergent series in §3.1. There is no established optimum across ratios.

## Correction to the frozen pass

[Pass 1](independent-review.md) was committed alone as [ff4e390](https://github.com/billyweisberg/codon-field-investigation/commit/ff4e3905865e2a50977532cab00655a7d9b3991ec30194fd64fdaf9daa449595) before consulting R-006–R-008 at main `c534e85bd5a6db26f916cf20f08a4c7c0da12ed70a5025f2b0c8a6fdf083e08e` and [M3–M4](../../references/R-009-sources.md). Its exposure note and original text stand. **Replace the indexed witness on lines 74, 78 and 99 by $u=\phi^7/2$, then $k=7,10,13,\ldots$ for unbounded recurrence.** I shifted the Lucas parity by one. At $k=8$ the numerators on 1–3 are $76,123,199$, giving even, odd, odd. The first phase misses by at least $\pi(1-\phi^{-9})$ rad.

For a direct recheck, $L_6,\ldots,L_{11}=18,29,47,76,123,199$. At $u=\phi^k/2$, mode $n$ is within $\pi\phi^{-(k+n)}$ rad of $\pi L_{k+n}$. The following replaces the golden row, with unchanged [A-012](../../research/ASSUMPTION_REGISTER.md) settings.

| Target | Base cycles $u$ | Check | Maximum error bound in rad |
|---|---|---|---|
| Indexed 1–3 | $\phi^7/2$ | $47,76,123$ give odd, even, odd | $\pi\phi^{-8}$ |
| Indexed 0–3 | none | $y_2-y_1-y_0=0$ conflicts with target | at least $\pi/3$ |
| Signed 0–3 or 1–3 | $\phi^6/2$ | $18,29,47,76$ give even, odd, odd, even | $\pi\phi^{-6}$ |
| Full return on either set | $\phi^8$ | $L_{8+n}$ whole turns | $2\pi\phi^{-8}$ |

Since $16<\phi^6<\phi^7<\phi^8<64$ and $\phi^8>32$, each positive example passes. The rational and square-root controls and exact conclusions stand. The signed and indexed tests use separate events. In particular, the two targets for mode 2 differ by $\pi$.

## E07 · One time versus indexed times

**Source notation.** [W4](../../references/SOURCE_MANIFEST.md), sheets 5–7, printed pp. 2–4, (4)–(9), [W-05 and W-06](../../research/CLAIM_REGISTER.md). See Pass 1 for hash and transcription. Here $u=\omega_o t/(2\pi)$ counts cycles, so R-008's angular variable is $2\pi u$. Write $y_n=ur^n$ and $z_n=e^{-2\pi i y_n}$ at zero position. Premises [A-001–002, A-007–008, A-010–012](../../research/ASSUMPTION_REGISTER.md) apply only as specified.

**Alternative readings.** One can list successive individual extrema, ask whether each listed time is a peak of the entire field, or seek a different common time. For a single real cosine with negative coefficient the odd indexed phases maximize the signed projection, even ones minimize it. A positive coefficient reverses these roles. The modulus of a single exponential is constant. The sign in (8) at the prescribed phases is $(-1)^n$ even if $B_n$ is unknown and finite. Hence (9) does not follow termwise.

**Independent derivation and comparison.** On 1–3 the literal adjacent ratios would be 2 and $3/2$. Even wrapping requires half-turn counts odd, even, odd, impossible since $k_2^2=k_1k_3$. Mode 0 would separately force zero time in the literal rule. At $\phi$, none of the indexed positive times synchronizes even two distinct positive indices under that equality. The [Pass 1](independent-review.md) primitive integer test covers gaps, absent modes, zero and free offsets.

As a further test, take any **fixed finite** field with at least two active modes and $r=\phi$. The listed times $t_n$ eventually decrease strictly to zero. They cannot all be local maxima of $|Z|^2$ even if one abandons indexed joint equality. Its time derivative is real analytic. Zeros accumulating at zero would make it identically zero. Yet the largest frequency difference, between the extreme active indices, occurs once in the positive-frequency expansion with a nonzero coefficient. Distinct exponentials are independent (differentiate at zero to obtain a Vandermonde matrix). This rules out a constant intensity. This argument uses an infinite candidate list applied to one finite field. It says nothing about a different row for each time or an infinite field without analyticity.

## E08 · Alignment and stationarity

**Source notation.** W4 p. 3 (5)–(7) uses $(C,-1,-1/2,1/3)$. The prescription after (9) changes the second negative amplitude and introduces terminal limits. [R-008 §2](../R-008/independent-review.md) distinguishes the ordinary sequence S and finite rows T. For T, $N\ge4$, negatives at 1 through $N-2$, zero at $N-1$, positive $1/N$ at $N$. No limiting index is assumed.

**Alternative readings.** Under A-011 choose $X=\operatorname{Re}Z$, $|Z|$ or squared modulus. Maximizing the projection to its absolute bound requires the coefficient phases to be canceled. Modulus allows a common offset. Positive common rescaling preserves these tests. The initial signed slope of [R-006](../R-006/independent-review.md) is a different observable. [R-007](../R-007/reconciliation.md) explains how an imposed frequency addition law singles out $\phi$. In time it forces $y_{n+2}=y_{n+1}+y_n$, constraining which targets can be approached.

**Independent derivation and comparison.** At zero time the finite value remains $C-7/6$ for every ratio ([F-001–002](../../research/FINDINGS.md)). At fixed nonzero time, with coefficients independent of $r$, the true ratio derivative is $-2\pi i u$ times the complex weighted sum ($B_n=-i$). Setting $B_n=0$ tests its cosine component only. For (5) at $\phi$ that complex sum vanishes iff

$$
\phi^2 z_3=z_1+\phi z_2.
$$

Equality of magnitudes saturates the triangle inequality since $\phi^2=1+\phi$. Thus $z_1=z_2=z_3$, impossible at positive time by the irrational ratio of consecutive phase differences. The same proof applies to T at $\phi$ by [R-008 E06](../R-008/reconciliation.md). Its positive endpoint exactly balances all negative magnitudes in the unsigned polynomial. Zero complex residual would force identical factors on every weighted active index. For $N=4$ the indices are $1,2,4$ and $(y_4-y_1)/(y_2-y_1)=1+\phi+\phi^2$ is irrational. Larger rows include 1–3. This extends R-006's local exclusion at fixed $\phi$ to **all** positive times for these rows. It does not exclude extrema with nonzero complex derivative.

In fact along the signed (5) near returns $z_1,z_2\to-1$, $z_3\to1$. The weighted sum tends to $1+\phi+\phi^2=2\phi^2$ in the chosen amplitude unit. The field approaches $M=C+11/6$ for $C>0$, while the weighted residual approaches its largest magnitude. At full returns the weighted sum instead approaches zero for each fixed row. Multiplying a small residual by a growing time needs its own bound.

For T with $N\ge5$, even **approaching** full signed modulus alignment at $\phi$ would require a limiting common residue for 1–3, necessarily zero by addition. Passing to a convergent subsequence on the finite phase torus, all later residues must then be zero, contradicting the opposite endpoint sign. At $N=4$, common residue $a$ on 1,2 forces $y_0\equiv0$ and $y_4\equiv3a$. Opposite sign requires $2a\equiv1/2$ modulo one. With nonzero real $C$, alignment with mode 0 forces $a=0$ or $1/2$ modulo one, impossible. Without 0, $a=1/4$ works in the closure by E09. This exception illustrates the cost of silently restoring an absent mode.

## E09 · Finite recurrence, uniform timing and the field limit

**Source notation.** W4 p. 3 §3.1 and opening paragraphs on p. 4 assert maxima. There is no specified angular tolerance or observation budget there. The following readings change this question. See [M-03–04](../../research/CLAIM_REGISTER.md) and [versions](../../references/R-009-sources.md).

**Alternative readings.** Compare an event in a fixed closed window, events arbitrarily late for a fixed finite list, and one event per error tolerance for every mode at once. Pass 1's common base clock is one convention. A mode count, bandwidth, allowable signs, observable and cost of waiting would all enter any optimality claim.

**Independent derivation and literature checks.**

1. [M3, Theorem 4, p. 7](https://arxiv.org/pdf/1608.04722v3#page=7) gives Kronecker's continuous-time criterion. The finite real inputs are $2\pi r^n$ and $2\pi b_n$ with a real multiplier $u$. Arbitrarily small circular error is possible iff every integer vector $c$ with $\sum c_n r^n=0$ has $\sum c_n b_n\in\mathbb Z$. There is no integer sampling requirement. For a free offset apply it to differences relative to one active mode. Real hits can be shifted arbitrarily far forward with arbitrarily small extra error. Among $Q^d+1$ integer multiples of the $d$-component frequency vector in turns modulo one, two fall in one of $Q^d$ equal cubes. Their positive difference gives a return within $1/Q$ turn per coordinate. Either such differences grow along a subsequence or one recurs with vanishing error and is an exact period. Use multiples in the latter case. This also proves full recurrence for **every** fixed finite frequency vector. It gives no such arbitrary precision in a fixed time window.
2. For consecutive modes at $\phi$ all integer relations are generated by the addition recurrence. Reduce each higher power by subtracting successive integer multiples of the recurrence. The remaining two adjacent powers are rationally independent. Therefore the target residues must and need only obey the recurrence modulo one. This confirms the corrected table and the $N=4$ exception (supply the missing residue $y_3\equiv2a$). For a contrasting control inside the cap, $r=2^{1/4}$ has no integer relation on 0–3 since $x^4-2$ is Eisenstein at 2. Every finite target on those indices lies in the closure. This supplies no finite deadline.
3. Even within the **same window** the success is not isolated. At the three successful golden times, the smallest guaranteed margin in turns is at least $1/32-1/(2\phi^6)>1/32-1/34$ since $\phi^6>17$ and $\phi^8>34$. For $1<r<2$ and $n\le3$, $|\partial_r(ur^n)|\le64\cdot12$. Thus every ratio within $10^{-6}$ of $\phi$, including the rational $1.618034$ (square $2r-1$ at the interval endpoints to bracket $\sqrt5$), passes those same three tests. No altered tolerance, bandwidth cap or waiting time is needed. This finite stability says nothing about arbitrarily late hits.
4. [M4, p. 2](https://arxiv.org/pdf/math/0308213v2#page=2) recalls that powers of a Pisot number approach integers. Both positive roots of the respective polynomials $x^2-x-1$ and $x^2-3x-1$ exceed one, are algebraic integers and have only the conjugate $-1/r$ of modulus below one. At $u=r^k$ all modes use the tail of the same sequence. Pass 1's trace identity supplies the uniform bound and adds the parity proof for half times. The general nearest-integer statement alone would not supply that parity.
5. **Failure at the favorable times.** For each fixed integer $k\ge0$ at $\phi$, $u=\phi^k$ gives $z_n=1+O(\phi^{-n})$. For $u=\phi^k/2$ it gives $z_n=(-1)^{L_{k+n}}+O(\phi^{-n})$. This follows from the trace and $|e^{ix}-1|\le |x|$. In S, the real tail is $-\sum_{n=3}^N\operatorname{Re}z_n/n$. The geometric errors give a bounded correction. At full times the tail is $-\log N+O(1)$. At half times the repeating signs have mean $-1/3$, so the tail is $+\frac13\log N+O(1)$ (the mean-zero remainder has bounded partial sums, hence a convergent harmonic weighting by summation by parts). The T correction has modulus at most $1/(N-1)+2/N$. Both divergences persist. This extends [R-008 §4](../R-008/independent-review.md) at explicit exceptional times and agrees with almost-everywhere convergence. Even without the trace, uniform full return within any fixed tolerance below $\pi/2$ forces the negative harmonic tail to diverge in real part. No interchange of time and cutoff limits is used.

**Disposition.** The finite signed supremum, the extra timing obstructions for T, the general closure criterion, the nearby control and the exceptional-time signs qualify the timing claim. The corrected witness supersedes only the indexed example and its sequence. The value and phase of $C$, sine law, endpoint prescription, normalization and intended objective remain open. No unique interference peak, general ban on local peaks, dynamical locking, physical mechanism or experimental validation follows from this arithmetic. Return to the research lead for independent review.
