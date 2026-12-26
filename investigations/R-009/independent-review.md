# R-009 · One clock at the origin

Pass 1 · 2026-12-25 UTC · [Brief](../../handoffs/investigations/phase-1a-synchronization.md) · base of work `f7ece18`. I saw the task, branch and PR metadata, required state summaries (including the old state's cutoff/divergence description), scope and provenance records. I restricted plan, decision and tracker reading to administrative scope. No earlier derivations, findings file, weekly draft, external criticism or literature consulted for this pass.

**Source.** Donovan, Jones and Winter, *Compressions, The Hydrogen Atom, and Phase Conjugation*, W4, 2012 PDF preserved 2026-12-24. Verified 878,030 bytes and SHA-256 `ac6e2b0f94a4c5ab13430af5759315176ab021ddf772766eb85f4c18602d34e4` against [manifest](../../references/SOURCE_MANIFEST.md) and [inventory](../../references/files.tsv). Read rendered sheets 5–7 (printed pp. 2–4).

**Result.** The indexed equality fails already on modes 1–3 for every ratio. A different question gives a positive result for the golden ratio. Even a strictly positive time can bring the four signed terms of the finite example arbitrarily close to their joint amplitude bound, without ever reaching it. The distinction depends on the target phases.

## Source and clock

W4 p. 2 (2), (4) gives the temporal factor $e^{-i\phi^n\omega_o t}$ at $x=0$. On p. 3, Definition 1 calls for synchronization, (5)–(7) use $[C,-1,-1/2,1/3]$, and §3.1 (8) prints

$$
\frac{\partial\Psi}{\partial\phi}
=\sum_{n=0}^{\infty} A_n n\phi^{n-1}
 (\cos(\phi^n\omega_o t)+B_n\sin(\phi^n\omega_o t))=0 .
$$

Between (8) and (9) the restriction is $\phi^n\omega_o t=n\pi$. The printed (9) is $\partial\Psi/\partial\phi=\sum_{n=0}^{\infty}A_n n\phi^{n-1}=0$. Below it the authors give $t_n=n\pi/(\phi^n\omega_o)$ and infer maxima and constructive interference. P. 4 extends the claim to optimization for particular coefficients. I test timing only. The displays above identify the claims without assuming the derivative, a limit, normalization or the meaning of $B_n$.

Locally vary $\phi=(1+\sqrt5)/2$ to a dimensionless $r>0$. Fix $\omega_o>0$ in rad/s. One event means one real $t$ in seconds at $x=0$ for every index in a finite nonempty $S\subseteq\{0,1,\ldots\}$. Write $u=\omega_o t/(2\pi)$ in base cycles, $y_n=ur^n$ in turns, $\theta_n=2\pi y_n$ in radians. Use $t>0$ except where specified. Negative time cannot solve a positive literal target and reverses all circular phases. Mode 0 oscillates in time. Its **ratio** weight $n r^{n-1}$ is zero. Keep it for a stated all-index condition and for a nonzero field coefficient, drop it from a weighted condition. Omit absent terms when testing the field, never infer a constraint from a zero term.

## Comparison rule fixed for this analysis

Use $S=\{0,1,2,3\}$ and separately $\{1,2,3\}$. For targets $b_n$ in turns use

$$
E_b(u;r,S)=2\pi\max_{n\in S}\min_{j\in\mathbb Z}|ur^n-b_n-j|.
$$

A hit requires $E_b\le\pi/16$ rad (one thirty-second turn) at **one** $1\le u\le64$, i.e. $2\pi/\omega_o\le t\le128\pi/\omega_o$. Compare $\phi,3/2,2,\sqrt2$ on the same base clock, cutoff, absolute angular tolerance and targets. Test full returns $b=0$, indexed residues $b_n=n/2$, and positive real alignment for the finite signs with $C>0$, $b=(0,1/2,1/2,0)$ restricted to $S$. These are local benchmark choices, independent of any instrumental precision. They give a positive waiting period, a finite budget and a small angular loss. No tuning or search over times by simulation. The test compares feasibility, not speed. With base fixed, all four fit a cap $8\omega_o$, but the occupied band spans a factor $r^{\max S-\min S}$ and the fastest mode executes more cycles at higher $r$. Equal spans with these fixed indices and increasing ratios would force equal $r$. A comparison at fixed fastest frequency would rescale the window in $u$ by $r^{-3}$ for a fixed duration in fastest-mode cycles. Do not infer an intrinsic ordering from this clock.

## Exact readings

### Equality as printed

For one positive index, $u=n/(2r^n)$ works. For $0<a<b$ equality of those times is equivalent to $r^{b-a}=b/a$, fixing both ratio and time. Thus $(1,2)$ works at $r=2,u=1/4$, while $(2,3)$ requires $3/2$. No positive pair works at $\phi$ since each positive integer power $d$ has form $F_d\phi+F_{d-1}$ with $F_0=0,F_1=1,F_{d+2}=F_{d+1}+F_d$ by $\phi^2=\phi+1$. In contrast $\sqrt2$ works for $(2,4)$.

For any positive set, require that pair test against its first index for every other member. Three consecutive modes would require both $(a+1)/a$ and $(a+2)/(a+1)$. Even three distinct positive indices are impossible because the strictly concave $\log n$ cannot coincide with $\log(2u)+n\log r$ at three points (negative second derivative). Index 0 forces $t=0$, which works only for that singleton. The empty constraint is vacuous. This disposes of the literal infinite claim by restriction. Evaluating each term at its own $t_n$ solves individual equations but produces a list of samples taken at different events.

### Circular conditions

The following tests also cover sparse sets. With a singleton any phase is possible.

* **Half-turns.** Require $2y_n=k_n\in\mathbb Z$. Let $a=\min S$. A positive solution exists iff every $r^{n-a}$ is rational, by taking ratios and conversely clearing finitely many denominators. Equivalently write $r^{n-a}=h_n/h_a$ with positive integers of collective gcd 1. All solutions have $k_n=m h_n$ for positive integer $m$ (Bézout). Even $m$ gives full returns. With consecutive modes this requires rational $r$. A gap matters, e.g. $\sqrt2$ on $\{1,3\}$.
* **Indexed phases modulo a turn.** Require in addition $m h_n\equiv n\pmod2$. On consecutive $a,\ldots,b$ with $r=p/q$ in lowest terms, $h_n=p^{n-a}q^{b-n}$. For two modes choose odd $m$ and the required parities of $q,p$ ($r=2$ for 1–2, $3/2$ for 0–1). With three or more, odd $p,q$ make all entries odd, and one even factor leaves only one odd endpoint for odd $m$. Neither yields 1–3 or 0–3. A triple even–odd–even fails too. At $u=0$ only all-even sets meet the residue rule.
* **Common offset.** Require $y_n\equiv\beta\pmod1$ for some free $\beta$, or $u(r^n-r^a)\in\mathbb Z$ for every $n$. For $r=1$ all times work. Otherwise the nonzero differences must have rational ratios, sufficient again by clearing denominators and scaling by the absolute first difference. Any pair works. For a consecutive triple, adjacent differences have ratio $r$, so $\phi$ and $\sqrt2$ fail, and rational ratios suffice on every finite block. If instead adding an offset to the *indexed* pattern, the adjacent differences must be odd half-integers. On a consecutive block of length at least three this requires reduced odd/odd $r\ne1$ and suffices by choosing the first difference with magnitude $q^{b-a-1}/2$ and sign of $r-1$.
* **Every nonnegative index.** Half-turns require $q^n$ to divide fixed $k_0$ for every $n$, hence integer $r$ at positive time. Integers work even for full returns with integer $u$. For common offset apply the same argument to the nonzero integer first difference and its successors, with $r=1$ handled separately. Indexed residues already fail on a triple. At zero all unshifted phases coincide and all are full returns for every $r$.

At the printed phases $\sin\theta_n=0$ and $\cos\theta_n=(-1)^n$. Even formal sampling with finite $B_n$ yields weights $(-1)^n A_n n r^{n-1}$, whereas (9) drops the parity factor. Arbitrary half-turns give $(-1)^{k_n}$. All full turns would give (9)'s signs, as would changing the coefficients by absorbing the prescribed signs. The latter changes the input. The surviving signs for finite (5) on 1–3 under indexed sampling are $+,-,-$, neither a common direction nor the original $-,-,+$.

### Constructive for which quantity?

Take the finite origin field $Z=\sum A_n e^{-i\theta_n}$ from (4), in unspecified amplitude units, and $M=\sum|A_n|$. For $A_n=|A_n|e^{2\pi i b_n}$,

$$
X=\operatorname{Re} Z=\sum |A_n|\cos(2\pi(b_n-y_n))\le |Z|\le M .
$$

$X=M$ iff $y_n\equiv b_n$ for all active modes. $|Z|=M$ iff $y_n-b_n$ is constant modulo one, by projecting onto the resultant direction. This also maximizes $|Z|^2$. Small $E_b\le\epsilon\le\pi$ guarantees $X\ge M\cos\epsilon$. Signs enter as half-turns. A real negative contribution at zero phase is individually minimal in projection. In general the exact modulus test is $u(r^n-r^a)\equiv b_n-b_a\pmod1$. This is a joint congruence test, even for complex coefficients. A zero weighted sum or a stationary point alone proves neither bound is reached. With the mixed signs in (5), $r=1$ makes $|Z|$ constant and strictly below $M$, so a true time maximum can exist without alignment.

For signs $-,-,+$ on 1–3 let $D_n=y_n-y_{n-1}$. Modulus equality requires $D_2$ integer and $D_3$ odd half-integer. At $r=1$ impossible, otherwise $D_2\ne0$ forces rational $r=D_3/D_2$ with even reduced denominator. This also suffices by choosing $D_2=\pm q/2$ with the correct sign. Example $3/2,u=4/3$ gives turns $2,3,9/2$, aligned on the negative real axis. Neither $2$ nor either irrational works. With positive $C$ one needs additionally $D_1$ odd half-integer, so $D_2/D_1$ would have odd denominator, a contradiction. Negative real $C$ requires $D_1$ integer and $D_2=rD_1$ integer, possible e.g. at $3/2,u=4$ ($4,6,9,27/2$). Zero $C$ removes the first constraint. For $X=M$ on 1–3 the half-turn vector must have parity odd, odd, even, impossible by the primitive vector test. Zero time also fails with mixed signs.

Keep the distinct §3.1 choice below (9) separate. For a finite block of negative coefficients starting at 1 ($-1,-1,-1/n$ for subsequent interior indices), a full return aligns them negatively. With $C>0$ that direction would conflict with mode 0 at a full return. Indeed at $\phi$, $y_3=y_2+y_1$ forces a common residue on 1–3 to be zero, and $y_0=y_2-y_1$ is then zero modulo one too. This obstruction persists for arbitrarily close modulus alignment with positive $C$ by continuity on the compact phase torus. No infinite endpoint or sum is needed.

## Approximate hits and exclusions

Here is an analytic certificate. Put $s=-1/\phi$, $L_j=\phi^j+s^j$. Both roots obey the same quadratic, so $L_0=2,L_1=1$ and the addition recurrence gives integers of repeated parity even, odd, odd. At $u=\phi^k/2$,

$$
y_n=L_{k+n}/2-s^{k+n}/2.
$$

Thus for $k$ divisible by three the pattern is precisely the finite **signed target** up to error at most $\pi\phi^{-k}$ rad, including index 0. At $k=6$, $\phi^6=9+4\sqrt5>16$. For $k=8$ the pattern on 1–3 is the **indexed residue** up to the same bound with exponent 8. For **full returns** double the time at $k=8$, since $32<\phi^8=(47+21\sqrt5)/2<64$. All witnesses lie in the stated window.

| Ratio | Full return within tolerance, both sets | Indexed 1–3 | Indexed 0–3 | Signed 1–3 / 0–3 (single entry covers both) |
|---|---|---|---|---|
| $\phi$ | $u=\phi^8$ | $\phi^8/2$ | excluded | $\phi^6/2$ |
| $3/2$ | $8$ exact | excluded | excluded | excluded |
| $2$ | $1$ exact | excluded | excluded | excluded |
| $\sqrt2$ | $29$ | excluded | excluded | $41/4$ / excluded |

For the last full return, $0<29\sqrt2-41=1/(29\sqrt2+41)<1/82$, so even the doubled error fits. For exclusions, any integral relation $\sum c_n y_n=0$ gives

$$
 E_b\ \ge\ 2\pi\,\operatorname{dist}\left(\sum c_n b_n,\mathbb Z\right)/\sum |c_n|
$$

by subtracting nearest representatives. Each witness below leaves a half-turn mismatch, hence a lower bound $\pi/\sum |c_n|$ at **all** times.

* $\phi$ violates the indexed target on 0–2 via $y_2-y_1-y_0$ (also on 2–4 via $y_4-y_3-y_2$).
* For $3/2$ use $2y_2-3y_1$ for both targets. For $2$ use $y_3-2y_2$ for indexed and $y_2-2y_1$ for signed.
* For $\sqrt2$, $y_3-2y_1$ excludes indexed and $y_2-2y_0$ excludes signed on 0–3. Dropping 0 changes the answer. At $u=41/4$, $y_2=41/2$ and $58-41\sqrt2=2/(58+41\sqrt2)<1/32$. The errors from $14.5,29$ in modes 1 and 3 are a quarter and half this difference.

These comparisons concern specified phases. Missing them does not rule out a large weighted sum, especially with weak modes. The larger modulus target set can even be hit exactly as at $3/2$ above. For the literal **unwrapped** equality one can instead use the maximum absolute angular residual. At $\phi$, $y_3=\phi y_2$ forces that residual to be at least $\pi|3-2\phi|/(1+\phi)$ on 1–3 regardless of waiting time. Wrapping changes the problem.

## Longer times, more modes and uniqueness

On the closed window the errors attain minima and the continuous observables attain maxima. Exact impossibility there implies a strictly positive gap for a fixed incompatible target. Over all positive times, taking $k=6,9,12,\ldots$ proves that $\sup X=\sup |Z|=M$ at $\phi$ for the finite (5) coefficients and positive $C$, with **no attaining time**. The same holds without mode 0. For indexed residues on 1–3 use $k=8,11,\ldots$. Adding mode 4 makes arbitrarily good indexed synchronization impossible even without 0. A fixed positive lower time bound prevents a trivial approach to full return as $t\downarrow0$.

Full returns at $u=\phi^k$ have error bounded by $2\pi\phi^{-k}$ **uniformly for every $n\ge0$**. The half-time construction likewise covers the periodic signed extension even, odd, odd. That extension is my arithmetic example, not an assumption about the paper's infinite coefficients. In contrast, $3/2$ has exact returns for every finite prefix but no uniform full return within the chosen tolerance at positive time. Nearest integers $j_n$ would satisfy $|2j_{n+1}-3j_n|\le5/32<1$, forcing exact integer recurrence, hence $2^n\mid j_0$ for all $n$. Then every $j_n=0$, impossible for growing $ur^n$. No inference about the convergence of a field follows from an angular bound.

Only the golden ratio among the four passes both the indexed 1–3 test and the signed 0–3 test (at separate times). The uniform construction is not unique. For example take $r=(3+\sqrt{13})/2$, outside the benchmark bandwidth. The other root is $-1/r$, and the traces starting at $2,3$ obey $L_{j+2}=3L_{j+1}+L_j$ with the same parities. The proof at times $r^k$ and $r^k/2$ carries over. All positive integer ratios give exact uniform full returns. Neither the error criterion, the coefficient phases, a common bandwidth policy nor a measurement window for such an optimization is fixed by the timing prescription alone. A global optimum for a specified observable below its triangle bound is a separate question. No physical inference follows.
