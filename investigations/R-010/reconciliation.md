# R-010 · What does the spatial condition establish?

2026-12-26 UTC · Codex · [D13](../../research/DECISION_LOG.md) · [Brief](../../handoffs/investigations/phase-1a-spatial-phase.md) · [F-005](../../research/FINDINGS.md)

**Carry forward one conditional identity.** With the two printed phase representatives, (11) specifies a displacement of $n$ wavelengths in magnitude for a given nonzero momentum. The proposed event for just one index can fail a spatial peak test even with all four printed amplitudes. The Heisenberg comparison is defensible as a resemblance in units.

I committed [Pass 1](independent-review.md) alone at [18b775b](https://github.com/billyweisberg/codon-field-investigation/commit/18b775bbe8847c4036988425466646baf16b7a610bc042414d7163a8754be620), directly after the commission `2ef9487890b38ac82891ad45ff22eacbbb77c3d4aab6ec7d8908fccf757429cc`. Its exposure record, [W4](../../references/SOURCE_MANIFEST.md) digest and transcription stand. I then compared R-006–009 against the records carried from main `a237310f6c69a7227399792400a4bc3a5387c969a8acfc6fa891e4f539c7fe74` and consulted [M5–M6](../../references/R-010-sources.md). No correction to the algebra in Pass 1. I added a test of the common mass, a counterexample using all four amplitudes and a comparison with a variance bound.

## E10 · What (11) selects

**Source notation.** [W-07 and W-08](../../research/CLAIM_REGISTER.md), W4 sheets 5–8, printed pp. 2–5, (2)–(5), §3.1 after (9), §4 opening and §4.1. The exact choices are $\phi^n\omega_o t_n=n\pi$ and $p_nx_n/\hbar-\phi^n\omega_o t_n=n\pi$. The text retains independence of momenta from the ratio. The printed $x_n$ is a coordinate measured from the selected origin.

**Strongest alternative reading.** Let each node label one wave-state sampled separately, as the transition to §4.1 suggests. Take the ratio as fixed. Given $m,\omega_o$ and a real branch, (3) supplies the missing momentum magnitude and (4) specifies its sign. One can then compute a candidate position from (11) for nonzero momentum. This grants the closing sentence a conditional construction even though (11) alone leaves two unknowns. With a fixed origin and a specified count of whole spatial turns, the label has mathematical content.

**Independent derivation and comparison.** Under [A-002 and A-013](../../research/ASSUMPTION_REGISTER.md), the temporal phase is negative in the exponential. Moving from $-n\pi$ to $+n\pi$ adds $2n\pi$, giving $x_np_n=nh$. By [M5, p. 1 (1.2)](https://ocw.mit.edu/courses/8-04-quantum-physics-i-spring-2016/0c07cbdc9c352c39eb9539b31ded90d7_MIT8_04S16_LecNotes4.pdf#page=1), $\lambda_n=h/|p_n|$, so $|x_n|=n\lambda_n$ and the displacement follows the momentum sign for $n>0$. Equivalence of phasors alone allows every integer spatial turn including zero. At $p_n=0$ retain the product equation and the cases in Pass 1. No wavelength division is available.

[R-007 E03 comparison and A-006](../R-007/reconciliation.md) explain a golden root through an added frequency sum. This identity uses no such rule. The frequency cancels at any positive ratio. Nor does choosing those turns repair (5). With the printed phases its right-hand sum is $1-q-q^2$ for trial ratio $q$, whereas setting all phasors to unity at the origin gives $-1-q+q^2$. Their positive roots are reciprocals. The former is a **formal substitution**, with no common event assumed.

## E11 · A common event and a peak are separate tests

**Source notation.** W4 p. 3, Definition 1 and the list after (5), pp. 4–5 on maxima, and (10). Use (2) mode by mode as in (5). The loose $p_n$ in (6) does not define another spatial prescription. [W-03, W-05–07](../../research/CLAIM_REGISTER.md) have different roles.

**Alternative readings.** A simultaneous reading imposes both equations on each active index at a single pair $(x,t)$. An indexed reading tests the full field at each candidate separately. A third test retains only (10), freeing the time. Its row consistency criterion is in Pass 1. Results that use the origin times do not decide this third question.

**Independent derivation and comparison.** Use [A-010–011, A-013–014](../../research/ASSUMPTION_REGISTER.md). For two distinct positive indices sharing both exact choices, $t$ and $x$ must be nonzero. Divide (3) by $n^2$ and insert the common values to obtain

$$
c^2(h/x)^2 + m^2c^4/n^2 = \hbar^2(\pi/t)^2 .
$$

At one fixed mass this forces $m=0$. On (4)'s massless branch $x=2ct$ then suffices for the spatial part **if** all temporal rows hold. [R-009 E07](../R-009/reconciliation.md) rules out even a pair at $\phi$ for the exact origin times, and all of 1–3 at any ratio. The corrected near return at $\phi^7/2$ base cycles in F-004 uses a tolerance and a different clock test. It cannot supply exact indexed times. Wrapping phases also removes the premise for the displayed mass test.

**Check with the full finite list.** Pass 1 tests two modes. Now use $(1,-1,-1/2,1/3)$, choosing $C=1$ in a common amplitude unit. Work at fixed $\phi$ and $m=0$ on (4)'s branch, with $I=|\Psi_3|^2$ in squared amplitude units. Define $s=\Omega_1(x/c-t)$, $\Omega_1=\phi\omega_o$. At the exact mode-1 candidate $s=\pi$. Put $\alpha=\pi/\phi$ and $z=e^{i\alpha}$. Since $1/\phi=\phi-1$ and $\phi^2=\phi+1$, the four unweighted phasors there are $(z,-1,-z,z)$. Differentiating the field **before** evaluating, with phase slopes $(1/\phi,1,\phi,\phi^2)$ in $s$, gives

$$
\Psi_3=1+Bz,\qquad \partial_s\Psi_3=i(1+Dz),\qquad
B=11/6,\quad D=1/\phi+\phi/2+\phi^2/3 .
$$

Hence at fixed $t_1$,

$$
\partial_x I=\frac{2\Omega_1}{c}(B-D)\sin\alpha,\qquad
B-D=(15-11\phi)/6<0 .
$$

The slope is strictly negative in squared amplitude units per length. A slightly smaller position gives a larger value. The signed real projection also has slope $-(\Omega_1/c)D\sin\alpha<0$. A common positive rescaling preserves both failures, including rescaling to unit coefficient norm. For sufficiently small positive masses the example persists at fixed ratio. All four radicands in (4) remain positive near zero mass, so the momenta, $x_1=h/p_1$ and the finite slope there vary continuously. No physical mass or normalization is inferred.

[R-006 E02](../R-006/origin.md) gives the fixed-event ratio derivative. For fixed momenta it carries the factor $-i\omega_o t$, and dispersion instead introduces $x k'_n(q)$ in the phase derivative. Moving the evaluation point with $q$ adds still other chain-rule terms. The spatial derivative above holds the ratio and time fixed. [R-008 E04–06](../R-008/reconciliation.md) and [R-009 E09](../R-009/reconciliation.md) also prevent assuming an infinite field exists at a proposed event from polynomial cancellation or phase proximity. Their origin divergences alone do not settle convergence elsewhere.

## E12 · What resembles an uncertainty relation?

**Source notation.** W4 p. 5, §4.1 title and text surrounding (11), [W-08](../../research/CLAIM_REGISTER.md). The product is $x_np_n$, with no spread symbols. See the precise wording in Pass 1.

**Alternative readings.** A comparison of scales is meaningful. Both products can have units of action. A claim about preparation spreads, or one about joint measurement errors, would require separate definitions. Neither stronger claim is attributed to the authors here.

**Independent derivation and comparison.** [M6 pp. 1–2](https://arxiv.org/pdf/1312.4392v2#page=1) distinguishes these questions and [p. 7 (13)](https://arxiv.org/pdf/1312.4392v2#page=7) identifies the order-two spread with standard deviation. For a concrete mathematical benchmark under [A-015](../../research/ASSUMPTION_REGISTER.md), take a normalized smooth rapidly decreasing state on the line with $X=x$, $P=-i\hbar\,d/dx$. For $U=(X-\langle X\rangle)\psi$, $V=(P-\langle P\rangle)\psi$, integration by parts gives $2i\,\operatorname{Im}\langle U,V\rangle=\langle\psi,[X,P]\psi\rangle=i\hbar$ with the inner product linear in its second argument. Thus

$$
\sigma_X\sigma_P=\|U\|\|V\|\ge|\operatorname{Im}\langle U,V\rangle|=\hbar/2 .
$$

Shifting the coordinate origin changes a raw coordinate product by a term proportional to momentum while leaving centered spreads invariant. W4's two phase choices provide neither those distributions nor an error metric and measurement protocol. This comparison assigns no probability interpretation to the Klein–Gordon sum.

## Premises safe to carry into a later review

1. Keep the real phase convention, units, active indices, momentum branch and domain explicit. Use (11) only with its two exact representatives. Keep the zero cases.
2. Treat an indexed pair as a candidate. For a joint event require compatible rows at the same position and time. For a peak compare a specified real observable using the signed sum and a justified limit if infinite.
3. Leave the optimum, general peak locations, normalization, uncertainty and physical interpretation open. No extension beyond §4.1 is part of this review.
