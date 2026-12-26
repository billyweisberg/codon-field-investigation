# R-010 · Independent reading of W4 §4.1

2026-12-26 UTC · Local Codex · Pass 1 under [the brief](../../handoffs/investigations/phase-1a-spatial-phase.md)

**Result.** The product in (11) follows for each index from two exact phase choices. The time prescription itself prevents two distinct positive indices at the golden ratio from realizing those choices at one event. Even one indexed candidate can fail a peak test in a finite field. The product has units of action. No spread has been computed.

## Evidence boundary

I saw the commission, session and scope records, Git and PR metadata including prior commit titles, and the source inventory. Those exposed the earlier topics, including common time, and the tests requested here. I did not consult earlier derivations, findings, reports, critiques or comparison sources. I checked [W4](../../references/SOURCE_MANIFEST.md) against [the inventory](../../references/files.tsv) and the local file before reading rendered sheets 5–8 (printed pp. 2–5 through (11) and its closing sentence), with sheet 4 for context. Donovan, Jones and Winter, *Compressions, The Hydrogen Atom, and Phase Conjugation*, snapshot 2026-12-24 19:16:51 UTC, 878,030 bytes, SHA-256 `ac6e2b0f94a4c5ab13430af5759315176ab021ddf772766eb85f4c18602d34e4`. No numerical fit, simulation or measurement enters this argument.

## What the paper supplies

- Printed p. 2, (2)–(4). In one dimension the term is $A_n e^{i(p_n x/\hbar-\phi^n\omega_o t)}$. Equation (3) gives $p_n^2c^2+m^2c^4=\hbar^2\phi^{2n}\omega_o^2$. Equation (4) takes the positive square root for the spatial wave number (including zero at threshold) and sums from $n=0$ to infinity.
- P. 3, Definition 1, (5)–(9). The synchronization language concerns position and time. The finite sum in (5) runs from 0 to 3 with coefficients subsequently given as $[C,-1,-1/2,1/3]$. The extension at $x=0$ restricts $\phi^n\omega_o t=n\pi$ and calls $t_n=n\pi/(\phi^n\omega_o)$ maximizing times. The temporal factor in (5) then equals $e^{-in\pi}=(-1)^n$. The cosine in (8) has this same sign and the sine vanishes. Dropping the sign in (9) needs justification.
- Pp. 4–5, lead-in to §4.1. The authors propose extending the origin argument to positions, show a software illustration and associate node $n$ with wave-state $n$. They discuss treating $\phi$ as variable despite its fixed value and question the need for independent momenta. **They retain** independence of the momenta from $\phi$ for §4.1, referring to (5). This does not make different $p_n$ equal.
- P. 5, §4.1, “A New Heisenberg Relation”. They assert that the Golden Proportion will still maximize interference under the following choice, calling its left side the exponent.

$$
\frac{p_n}{\hbar}x_n-\phi^n\omega_o t_n=n\pi \tag{10}
$$

They substitute the earlier $t_n=\frac{n\pi}{\phi^n\omega_o}$ and print

$$
x_np_n=2n\pi\hbar \tag{11}
$$

They say the formula “resembles the Heisenberg Relations for position and momentum” and conclude that they have derived each node's position and momentum at the stipulated times. Resemblance is the explicit comparison. I see no explicit assertion here of a derivation of a variance bound or its violation.

## Exact representatives and domain

Write $q=\phi=(1+\sqrt5)/2$ at the paper's value, $\Omega_n=q^n\omega_o$ and $k_n=p_n/\hbar$. For a ratio test only, let $q>0$ vary at fixed $\omega_o>0$, $c,\hbar>0$ and fixed coefficients. Use real $x,t,p_n$, nonnegative integer indices from the sums, and active modes $A_n\ne0$. The subscript in $\omega_o$ follows the print. Section 4.1 gives no separate node range or search interval. I use the line and real times, noting the examples use nonnegative times.

Here $x$ has length, $t$ time, $\Omega_n$ inverse time in radians per unit time, $p_n$ momentum and $\hbar$ action. Both terms of $\theta_n=k_nx-\Omega_nt$ are dimensionless. The complex exponent is $i\theta_n$. Literally setting that equal to real $n\pi$ is impossible for $n>0$ with real phases. I follow (10), which sets the **real phase**.

At the origin the indexed phase was $-n\pi$. Keeping that time and asking for $+n\pi$ instead gives

$$
k_nx_n-n\pi=n\pi
\quad\Longleftrightarrow\quad
p_nx_n=2n\pi\hbar=nh,\qquad h=2\pi\hbar .
$$

The spatial factor is now $+1$ and the full phasor is still $(-1)^n$. The factor two comes from the opposite phase representatives. Staying at $x=0$ would give the very same phasor. If only $e^{i\theta_n}=(-1)^n$ is required at the printed time, then $\theta_n=n\pi+2\pi j_n$ and $p_nx_n=2\pi\hbar(n+j_n)$ for any integer $j_n$. The printed choice is $j_n=0$. Even allowing extra whole turns in the temporal condition only shifts this integer. Nothing here chooses one turn count by maximizing a field.

- With $p_n\ne0$, (11) fixes $x_n=nh/p_n$ given $p_n$. Negative momentum reverses this displacement if allowed by (3). Equation (4) selects the nonnegative branch. The product alone cannot determine both unknowns.
- For $n=0$, $t_0=0$ and $p_0x_0=0$. A nonzero momentum forces zero position. Zero momentum leaves every position possible. For $n>0$ and $p_n=0$ there is no exact solution with that time, though every position works modulo a turn. If $\Omega_n=0$, the printed division is undefined. The underlying temporal equation then requires $n=0$ and leaves time free.
- All product algebra works for any nonzero $\Omega_n$. A single mode has constant modulus. A ratio optimum cannot follow from this substitution.

## Compatibility before optimization

For a common event impose the same $x,t$ in **every** active row. With both exact conditions this means $\Omega_nt=n\pi$ and $p_nx=nh$ for each $n$. Including zero and a positive index already fails in time. For $0<a<b$, common time requires $q^{b-a}=b/a$, impossible at $\phi$ since each positive power is $u\phi+v$ with integers $u>0,v\ge0$ by $\phi^2=\phi+1$. Common position would also require $p_n/n$ constant and nonzero for the positive indices. Free momenta can achieve that spatial condition alone. Even if both phase prescriptions are taken modulo turns, $\Omega_nt=(n+2l_n)\pi$ with integer $l_n$. Two distinct indices at $\phi$ preclude nonzero common time by the same irrationality argument. At zero time all participating indices must then be even, and $x=0$ works.

Dropping the origin-time prescription changes the question. Equation (10) alone requires consistency of rows $(k_n,-\Omega_n)$ with right sides $n\pi$ (or $(n+2j_n)\pi$ for phasors). Two independent rows determine one pair, which must satisfy all remaining rows and domain restrictions. Dependent rows require matching dependencies on the right. With free momenta one could choose any nonzero $x$ and time and set $p_n=\hbar(n\pi+\Omega_nt)/x$. This construction proves no peak or compatibility with (3).

At a fixed ratio the real branch of (4) requires $\hbar\Omega_n\ge |m|c^2$. Below threshold the real-phase argument fails. At fixed mass and base frequency (3) cannot hold across a ratio sweep with fixed $p_n$ for positive $n$, since its right side varies strictly. At a single ratio one can use the supplied dispersion without varying anything. For instance, at $m=0$ on (4), all rows are proportional, with $\theta_n=\Omega_n(x/c-t)$. Exact (10) alone for two positive indices then requires the same impossible frequency ratio at $\phi$. This special case gives no universal exclusion for other masses.

## Test the sum

For a finite field choose $I(x,t)=|\sum_n A_ne^{i\theta_n}|^2$, a mathematical magnitude squared. The triangle bound is $(\sum_n|A_n|)^2$ with equality precisely when all nonzero **weighted** phasors agree in direction. A common unweighted phase suffices only with suitable coefficients. For (5) at the stipulated phases the signed contributions for indices 1, 2, 3 would be $+1,-1/2,-1/3$. Even formally inserting those phases into the printed weighted sum on the right of (5) gives $1-\phi-\phi^2=-2\phi$, not zero. This diagnostic assumes neither that the indexed events coincide nor that (5) is a valid derivative.

As an independent test, retain just modes 1 and 2 with their printed signs and sizes. This is a truncation of the field, not the full coefficient prescription. Take $m=0$, (4)'s branch, $q=\phi$. Then

$$
I=5/4+\cos[(\Omega_2-\Omega_1)(x/c-t)]\le 9/4.
$$

At the indexed event $t_1=\pi/\Omega_1$, $x_1=2\pi c/\Omega_1$, both printed equations hold for mode 1. Yet the cosine argument is $(\phi-1)\pi$ strictly between 0 and $\pi$. The spatial slope is nonzero. At the **same** time $x=ct_1$ attains $9/4$. Thus the prescription need not even locate a local spatial maximum. Conversely that bound is attained on $x=ct$ at every positive ratio in this example. For a joint control take $q=2$ with the same branch and coefficients. Now $t_1=t_2$ and $x_1=x_2$, both exact conditions hold for both modes, and the cosine is $-1$, a minimum. These examples test sufficiency, leaving any specially constrained optimum to be proved.

## Limit of the result

An indexed list is a defensible reading. Given momentum and the selected time, (11) picks a displacement of an integer number of wavelengths in magnitude for nonzero momentum. To call it a peak requires the actual coefficients and phases, an observable, fixed parameters and a domain. Compare the full sum at one event against nearby or all admissible points as the claim requires. For a ratio optimum specify what moves with the ratio, then compare competing ratios. Infinite sums require existence and justification of any differentiation or limit.

A position–momentum spread claim would need a normalized state, probability rule, observables on appropriate domains, their means and finite spreads, and a derivation of a bound. The product of a coordinate and a modal momentum supplies none of those statistics. Even a zero product at index zero says nothing about simultaneous precision. I find a conditional action identity and no demonstrated peak law or uncertainty principle in this step.
