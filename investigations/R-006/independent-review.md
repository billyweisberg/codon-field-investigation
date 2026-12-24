# R-006 · Does the finite field at the origin select a frequency ratio?

## Independent reading · 2026-12-24 UTC

Recorded before consulting the lead note or findings register. This section answers the [brief](../../handoffs/investigations/phase-1a-origin.md) from W4 alone.

**No, for fixed amplitudes.** Every admissible ratio gives the same field at the specified event. The golden ratio is the positive zero of a different expression. There is a meaningful nearby question about the initial rate of change of the field, but its answer cannot select an origin *value*.

### Source and notation

I checked the private Donovan, Jones and Winter PDF against both the [W4 manifest](../../references/SOURCE_MANIFEST.md) and [inventory, row 4](../../references/files.tsv) with `wc -c` and `shasum -a 256`. Both match the 2026-12-24 snapshot, 878,030 bytes, SHA-256 `ac6e2b0f94a4c5ab13430af5759315176ab021ddf772766eb85f4c18602d34e4`. I inspected PDF sheets 5–8 (printed pp. 2–5) rendered with Poppler 26.11.0 at 132 dpi. The references below use printed pages. Only the finite argument through (7) is under review.

- **p. 2, §2, (2)–(4)**. The authors introduce $\phi$ as the Golden Ratio. The positive square root in (4) gives the wave number $p_n/\hbar$ from (3). The upper limit in (4) is $\infty$. I take only $n=0,1,2,3$ as in (5), without interchanging any infinite sum and derivative.
- **p. 3, §3, Definition 1 and (5)–(7)**. Synchronizing waves is the stated aim. The authors write

$$
\frac{\partial\Psi}{\partial\phi}
=\sum_{n=0}^{3} A_n n\phi^{n-1}
 e^{i(\frac{p_n}{\hbar}x-\phi^n\omega_o t)}=0
\qquad (5)
$$

They specify $A_n=[C,-1,-\tfrac12,\tfrac13]$. The three exponentials in (6) carry coefficients $-1,-\phi,+\phi^2$ and temporal powers $1,2,3$ respectively. The reference to “equation 1” immediately before (6) is ambiguous. Those coefficients follow by substitution in the sum in (5). The printed $p_n$ in each exponent of (6) need not be resolved at $x=0$. The authors infer a maximum at $(0,0)$ from $\phi^2-\phi-1=0$ in (7).
- **pp. 4–5, prose before §4 and §4.1**. The authors discuss unit sum of squares and explicitly describe varying $\phi$ with momenta independent of it. I distinguish this formal variation from enforcing (3). A literal constant $\phi$ leaves no optimization variable.

### Test family and domain

Write $r$ for the variable in place of $\phi$, and $g=(1+\sqrt5)/2$ for the fixed golden ratio. My finite version of (4) is

$$
\Psi_3(x,t;r)=\sum_{n=0}^3 A_n e^{i\theta_n},\qquad
\theta_n=k_n x-r^n\omega_o t,\qquad
k_n=\left[\left(\frac{r^n\omega_o}{c}\right)^2-
\left(\frac{mc}{\hbar}\right)^2\right]^{1/2}.
$$

I hold $x,t$ fixed in a ratio derivative, with fixed finite coefficients, $m\ge0$, $c,\hbar,\omega_o>0$. In the phase, $x$ has length units, $t$ time, $p_n$ momentum, $m$ mass, $c$ speed, $\hbar$ action, $k_n$ inverse length and $\omega_o$ inverse time (angular frequency). The ratio and phase are dimensionless. $A_n$, $\Psi_3$ and its ratio derivative share field units, unspecified here. Numerical amplitudes use one common unit.

Take $r>0$ for positive frequencies. Requiring real momenta also imposes $r^n\omega_o\ge mc^2/\hbar$ for each retained mode. With the $n=0$ condition met, all $r\ge1$ qualify, and below one the tightest bound is on $r^3\omega_o$. If the base frequency is too low there is no such four-mode family. Fixing all $p_n$ while enforcing (3) would already fix $r$ via $n=1$ when consistent. I therefore test the p. 5 fixed-momentum reading separately as a formal variation.

### Two orders of evaluation

**Evaluate first.** At $x=t=0$ every exponential is one, so

$$
\Psi_3(0,0;r)=C-1-\tfrac12+\tfrac13=C-\tfrac76,\qquad
\frac{d}{dr}\Psi_3(0,0;r)=0.
$$

For instance $r=2$ and $r=g$ tie whenever both are admissible. This holds for any fixed coefficients, including complex ones. Equal exponential phases need not mean constructive addition of the *signed* amplitudes. For example, $C=7/6$ gives zero for every ratio.

**Differentiate first.** On a differentiable branch,

$$
\partial_r\Psi_3=i\sum_{n=0}^{3} A_n e^{i\theta_n}
\left(x k'_n-t\omega_o n r^{n-1}\right).
$$

For (4), $k'_n=n r^{2n-1}\omega_o^2/(c^2 k_n)$ for $n>0$ and $k_n>0$, with $k'_0=0$. In the formal p. 5 variation all $k'_n=0$. Either way the derivative vanishes at the event. At a variable mode's square-root threshold the formula for $k'_n$ can fail. The restricted origin value still gives zero by one-sided differences wherever available, without multiplying an undefined derivative by zero.

### What the polynomial can measure

At $x=0$, put $S(r,t)=\sum_{n=1}^{3} A_n n r^{n-1}e^{-i r^n\omega_o t}$. Even with varying momenta,

$$
\partial_r\Psi_3(0,t;r)=-i\omega_o t\,S(r,t).
$$

Thus (5)'s sum is a valid **zero test** here for $t\ne0$, after division by a nonzero common factor. It is not the derivative as printed. At $t=0$ division loses all the other solutions. Continuously extending the quotient yields

$$
\lim_{t\to0}\frac{\partial_r\Psi_3(0,t;r)}{-i\omega_o t}
=S(r,0)=-1-r+r^2.
$$

This recovers (6)–(7) at the origin. The roots are $g$ and $(1-\sqrt5)/2=-1/g$, the latter outside the positive domain. The limit tests the leading time dependence. Even at $g$, $\partial_t S(g,0)=-i\omega_o(-g-g^3+g^5)=-2i\omega_o g^2\ne0$. Hence this fixed ratio does not make the complex derivative vanish at sufficiently small nonzero times.

A charitable **real** interpretation for real coefficients is the signed initial slope. Define the frequency-weighted sum

$$
B(r)=C-r-\tfrac12r^2+\tfrac13r^3,\qquad
\partial_t\Psi_3(0,0;r)=-i\omega_o B(r).
$$

Here $B'=S(r,0)$ changes from negative to positive at $g$, and $B''(g)=\sqrt5$. Thus $B$ has a strict minimum and $\partial_t\operatorname{Im}\Psi_3=-\omega_o B$ a strict maximum there on the positive domain containing $g$. The latter has field per time units and depends on phase convention. This is my alternative objective. W4 does not specify it as the measure of constructive interference. The polynomial also depends on the coefficients. Replacing $A_3$ by $a$ changes it to $-1-r+3ar^2$.

### Normalization and decision test

The sentence below (4) mentions normalizing $\Psi$. The p. 4 sum-of-squares statement follows discussion of an extension, so its application to the finite list is uncertain. If applied literally with real $C$, the sum is $C^2+49/36>1$. For squared moduli the lower bound is the same. No choice of $C$ alone works. Dividing the full list by $\sqrt{|C|^2+49/36}$ gives unit coefficient norm and leaves the tie intact. This does not establish a particular field norm. If amplitudes depend on $r$, the origin derivative is $\sum_n A'_n(r)$ and a normalization prescription, domain and relative phases would be needed to decide the result.

A preference would require a specified real quantity, admissible comparison ratios and a proof that $g$ beats alternatives. No ordering of complex values is specified. Every real function solely of the fixed-coefficient origin value, including its real part, modulus or squared modulus, ties everywhere. A non-strict maximum is then true for every ratio, along with a non-strict minimum. This contradicts selection by the origin value. Whether some other objective, such as a peak over space and time, has the desired property remains undecided by (4)–(7). No physical mechanism or experimental inference follows.

## Comparison with the preliminary assessment · 2026-12-24 UTC

I saved the reading above in [6eb289e](https://github.com/billyweisberg/codon-field-investigation/commit/6eb289e963730770d333fb5c89310c91e2f77703b1f616ba1334bfed97122c9e) before opening the [lead note](origin.md) and [F-001](../../research/FINDINGS.md). The comparison uses the lead's E01–E03 at `bad66b0837ddbfe483261fd676b645236b221200b7f0184d4132168d4ef7454a`. My $g$ is the lead's fixed $\phi$.

**E01 · Source.** W4 pp. 2–3 confirm the powers, signs, four coefficients and unbound momentum index described by the lead. Page 5 supports testing a formal fixed-momentum derivative. The wording and equations relevant to the result agree with the lead's account. The bytes of the lead's separate www rendering were unavailable for comparison. The local hash establishes the identity of W4 only.

**E02 · Field.** I agree with F-001 under [A-001 and A-002](../../research/ASSUMPTION_REGISTER.md). Both orders give zero ratio derivative at the event on the differentiable domain. Direct evaluation also handles thresholds. Enforcing (3) limits the domain but introduces no preference. The p. 4 normalization check above adds a qualification to A-001. Even if the list denotes relative weights, unit coefficient normalization preserves the tie.

**E03 · Limit.** I agree on the minimum of the signed moment. I would narrow “at zero position” in the last mathematical paragraph of E03 to **zero position and zero time, or the continued quotient there**. At other times the mode-dependent exponentials remain. In fact, near $(g,0)$ even a varying real ratio cannot give a branch of exact zeros of $S$ at nonzero times. For real $r$, $\operatorname{Im}S(r,t)/t$ extends continuously to $t=0$ by the finite sine terms. Its value at $g$ there is $-2\omega_o g^2$, bounded away from zero in a neighborhood by continuity. This distinguishes a zero of the limiting expression from a limit of zeros. The maximum of the signed imaginary slope above uses [A-003](../../research/ASSUMPTION_REGISTER.md) and is consistent with the lead's moment minimum.

**Disposition for [W-01](../../research/CLAIM_REGISTER.md), [Q1–Q2](../../research/RESEARCH_QUESTIONS.md).** No disagreement on the finite conclusion. W4 introduces the golden ratio as an input on p. 2. Among positive ratios it is necessary and sufficient for the extra polynomial constraint on p. 3. It is sufficient along with every other admissible ratio for a tied origin maximum and unnecessary whenever there is another choice. Preference remains unsupported. The open questions are which real observable the authors intend, whether a field normalization changes the amplitudes with ratio, and what would justify the continued quotient as the criterion. The reviewed pages give no such prescription for (4)–(7).
