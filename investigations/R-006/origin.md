# R-006 · Does the origin select a frequency ratio?

Preliminary mathematical review by ChatGPT, 2026-12-24. Subject to independent source and derivation checks. Addresses [Q1 and Q2](../../research/RESEARCH_QUESTIONS.md) and [W-01](../../research/CLAIM_REGISTER.md).

## Source and scope

Donovan, Jones and Winter, [technical PDF](https://www.fractalfield.com/mathematicsoffusion/mathematicsoffusion.pdf#page=5), PDF sheets 5–8 (printed pp. 2–5). I inspected the rendered www copy. Its byte identity with [W4](../../references/SOURCE_MANIFEST.md) is unverified. Check the pinned local PDF before promoting this result. All references below use printed pages.

## E01 · Source notation and assumptions

Page 2, equations (1)–(4), starts with a free Klein–Gordon field and puts $\phi^n\omega_o$ into each mode. The authors initially identify $\phi$ with the golden ratio. Page 5 discusses varying it while holding momenta fixed. Page 3, equations (5)–(7), uses four terms and coefficients $(C,-1,-1/2,1/3)$. Equation (6) retains an unbound momentum index. That ambiguity drops out at zero position.

For this local reconstruction write $r>0$ for the dimensionless trial ratio and reserve $\phi$ for the positive golden root. Hold $C$ and the other amplitudes fixed (A-001). Position $x$ has units of length, time $t$ of seconds, $\omega_o$ of radians per second and $k_n=p_n/\hbar$ of inverse length. Require finite phases and compare admissible ratios at a common event.

## E02 · Independent derivation

Truncate (4) to the four indices used in (5). Define $\theta_n=k_n(r)x-r^n\omega_o t$. Direct substitution gives

$$
\Psi_3(0,0;r)=\sum_{n=0}^3 A_n=C-\frac76.
$$

Every admissible ratio ties for any objective depending only on this value, including magnitude and squared magnitude. This allows a non-strict maximum shared by all ratios. It provides no preference for the golden ratio. Signed amplitudes also mean that identical exponential factors need not give maximal magnitude over space and time.

At differentiable points, the chain rule gives

$$
\partial_r\Psi_3=i\sum_{n=0}^3 A_n e^{i\theta_n}
\left[x k_n'(r)-t n r^{n-1}\omega_o\right].
$$

For fixed momenta the printed sum in (5) lacks the common factor $-i\omega_o t$. Dividing by that factor requires nonzero frequency and time. At the origin the derivative is zero for every ratio. Using the dispersion relation (3) instead retains the spatial term away from the origin. Evaluating the field directly at zero avoids derivative assumptions at a dispersion threshold.

## E03 · Alternative reading and limits

If the printed right side of (5) is treated as a separate constraint, substituting the stated weights at zero gives $-1-r+r^2=0$. Its unique positive root is indeed $\phi$. A possible interpretation is continuation of a rescaled derivative from nonzero time. That would require a separate rationale for the constraint and a real objective with an extremum test.

At zero position, this constraint is also proportional to the ratio derivative of the signed frequency moment $\sum_n A_n r^n$. For real fixed coefficients that moment has second derivative $2r-1>0$ at $\phi$, a local minimum of that particular moment. This is an alternative calculation, not a claim about the authors' intended observable.

**What could change the assessment?** Identify an explicit ratio-dependent normalization, a different observable, or a specified limiting procedure and show how it selects a maximum over a stated domain. The argument here concerns only the finite field at the stated event. Infinite sums, other events, physical interpretations and genetic sequences remain outside this result.
