# R-008 · Independent derivation

2026-12-24 UTC · Pass 1 · Codex · [brief](../../handoffs/investigations/phase-1a-convergence.md) · starting head `20d39acf91961db0c68754ac8808eeb04c1bd06f38d444d5840eef4fad9d26d8`.

**Answer.** One precise moving endpoint rule gives an exact polynomial factor at every cutoff. Its value tends to zero at the golden ratio because it is already zero there. The ordinary series fails even the term test there. Neither construction gives a convergent field at the origin with a derivative selecting that ratio. Even the phase signs matter.

**Exposure.** The task, prior branch's mandatory state summary (printed root vs origin tie, unresolved weights and normalization), Git/PR metadata, current instructions, scope and tracker status were visible. I restricted prior records to administrative context. No previous investigation files, findings, backlog, secondary sources or critiques consulted for this pass. All arguments below are local, with no simulation.

## 1. What is on the page

Donovan, Jones and Winter, *Compressions, The Hydrogen Atom, and Phase Conjugation*, [W4](../../references/SOURCE_MANIFEST.md), PDF dated 2012-05-16. Verified 878,030 bytes and SHA-256 `ac6e2b0f94a4c5ab13430af5759315176ab021ddf772766eb85f4c18602d34e4` against [inventory](../../references/files.tsv). Read rendered sheets 5–8, printed pp. 2–5. I transcribe the round frequency subscript as $o$.

Sheet 5, p. 2, §2 after (3), with $A_n$ to be determined by normalization, and sheet 6, p. 3, §3 after Definition 1, respectively,

$$
\Psi=\sum_{n=0}^{\infty} A_n e^{i\left(\left[\left(\frac{\phi^n\omega_o}{c}\right)^2-\left(\frac{mc}{\hbar}\right)^2\right]^{1/2}x-\phi^n\omega_o t\right)}. \tag{4}
$$

$$
\frac{\partial\Psi}{\partial\phi}=\sum_{n=0}^3 A_n n\phi^{n-1} e^{i\left(\frac{p_n}{\hbar}x-\phi^n\omega_o t\right)}=0. \tag{5}
$$

Below (5), $A_n=[C,-1,-1/2,1/3]$. Sheet 6, p. 3, §3.1 at $x=0$,

$$
\frac{\partial\Psi}{\partial\phi}=\sum_{n=0}^\infty A_n n\phi^{n-1}
(\cos(\phi^n\omega_o t)+B_n\sin(\phi^n\omega_o t))=0. \tag{8}
$$

After restricting to $\phi^n\omega_o t=n\pi$ the authors write

$$
\frac{\partial\Psi}{\partial\phi}=\sum_{n=0}^\infty A_n n\phi^{n-1}=0. \tag{9}
$$

Immediately below, the prescription reads

$$
A_0=C,\quad A_1=-1,\quad A_2=-1,\quad A_n=-\frac1n\quad
(\text{for } n=3,\ldots,\infty-2),\quad
\lim_{n\to\infty-1}A_n=0,\quad \lim_{n\to\infty}A_n=\frac1n.
$$

They claim a polynomial with golden-ratio solution and maxima at $t_n=n\pi/(\phi^n\omega_o)$. Sheet 7, p. 4, opening paragraphs assert unit sum of squares. Sheet 8, p. 5, opening paragraph discusses holding momenta fixed while varying the otherwise constant ratio. The cited passage supplies no $B_n$ rule, value of $C$, functional norm, dependence of weights on the ratio, cutoff definition or convergence argument. An infinite integer sequence has no penultimate integer. A scalar limit cannot retain the bound index on its right. Both signs of $1/n$ tend to zero. None of this specifies a terminal replacement uniquely.

## 2. Local conventions and the four tests

Write $r>0$ for the variable dimensionless ratio and $g=(1+\sqrt5)/2$ for its proposed value. Set $x=0$ before varying $r$, so either spatial phase drops out, without requiring real momenta throughout the control range. Under usual dimensions $x$ is length, $p_n$ momentum, $m$ mass, $c$ speed, $\hbar$ action, $t$ time, $\omega_o>0$ fixed angular frequency, $u=\omega_o t$ dimensionless. Use $z_n=e^{-iu r^n}$, $b_n=\cos(ur^n)+B_n\sin(ur^n)$ with finite dimensionless $B_n$. Weights share field units in a chosen amplitude unit. Take $C$ finite and all weights independent of $r,t$ unless specified.

For any **finite** row $a_0,\ldots,a_N$ put

$$
F_N=\sum_{n=0}^N a_n z_n,\qquad
L_N(h)=\sum_{n=1}^N n a_n r^{n-1} h_n,\qquad
\partial_r F_N=-iu L_N(z).
$$

Thus (4) truncates to $F_N$. The middle of (5) uses $L_3(z)$, (8) uses $L_N(b)$ and (9) uses $P_N=L_N(1)$. The $n=0$ factor vanishes only in the weighted sums. With the **finite (5)** weights the field is $Cz_0-z_1-z_2/2+z_3/3$ and the middle is $-z_1-rz_2+r^2 z_3$. At zero time these become $C-7/6$ and $r^2-r-1$, while the derivative vanishes for every $r$. For fixed $u\ne0$ the missing factor is cancellable in a zero equation. $B_n=-i$ reproduces $z_n$, $B_n=0$ takes its real part only. A real wave would itself need differentiation. If $a_n=a_n(r)$ add $\sum a'_n z_n$ to the derivative, including $C' z_0$. No maximum follows from solving a complex zero equation without a real objective and an extremum test.

### Readings, with $r,u$ fixed first

* **S**, fixed ordinary sequence from 0, uses $C,-1,-1$ then $-1/n$ for all $n\ge3$. Take partial sums through $N$. This keeps the whole finite-index interior. Reading only asymptotic zero into both limits adds no information.
* **T**, moving last index $N\ge4$, uses the same prefix, $-1/n$ for $3\le n\le N-2$ (empty at 4), then $0,+1/N$ at $N-1,N$. Form the whole row before sending $N\to\infty$. Counting $M$ waves from zero means $N=M-1$, with last pair at $M-2,M-1$ and last value $1/(M-1)$. This just reindexes T. $N=3$ would overwrite the specified $A_2$.
* **U**, if the penultimate limit only means decay, keeps $-1/n$ through $N-1$ and puts $+1/N$ at $N$, $N\ge4$. If both limits mean decay, S is also possible. More generally replace T's last pair by $d_N,e_N\to0$. The correction to $L_N(h)$ is exactly
  $(N-1)d_N r^{N-2}h_{N-1}+(Ne_N-1)r^{N-1}h_N$.
  This covers other endpoint rates, including zeroing both. A positive **eventual** $+1/n$ tail would contradict the unbounded negative interior. As a sensitivity check it reverses the tail sign in S and preserves the term-size obstructions.
* **V**, a separate continuity check against (5), changes only T's $a_2$ to $-1/2$ for $N\ge4$. This is an amendment. It adds $z_2/2$ to the field and $rh_2$ to the weighted sum.

T and U tend coefficientwise to S. For T the field differs from S's partial sum by $z_{N-1}/(N-1)+2z_N/N$, uniformly small even over all $r,u$. U omits the first correction. The corresponding weighted corrections need not shrink. Absolute convergence of a series below means convergence of the sum of moduli. For rows I also test whether the totals of moduli stay finite in the limit.

## 3. Unsigned polynomial and zero time

At $u=0$ both $z_n,b_n$ equal 1. For S the field is $C-H_N-1/2$ with $H_N=\sum_{n=1}^N1/n$. It diverges, as do T, U and V by the corrections above. Every finite derivative is zero. Its limit zero is **not** a derivative of an origin field. For all real times the absolute field tail is harmonic. In contrast the sum of squared moduli tends for S, T and U to $|C|^2+2+\sum_{n=3}^\infty n^{-2}$, finite by integral comparison but already greater than one from the prefix. Even (5) has squared norm $|C|^2+49/36$. A real sum of squares agrees with these tests for real weights. Complex algebraic squares need not be positive. Dividing by the coefficient norm (an extra rule) gives a factor tending to a nonzero constant, preserving the divergence at zero and the finite roots. A coefficient norm alone gives no field norm or point evaluation theorem.

For every $u$, (9) is time independent. Write $G_j(r)=1+\cdots+r^{j-1}$ and $Q(r)=r^2-r-1$. Direct expansion gives

$$
P_N^S=-G_N-r,\quad
P_N^T=r^{N-1}-G_{N-2}-r=Q(r)G_{N-2}(r),\quad
P_N^U=P_N^T-r^{N-2},\quad P_N^V=P_N^T+r.
$$

The extra $-r$ comes from $2A_2=-2$. At $N=4$, $r^3-2r-1=(r+1)Q(r)$ checks the endpoint indexing.

* For $0<r<1$, all but V tend to $-1/(1-r)-r$, V to $-1/(1-r)$. Convergence is absolute for S and uniform through every $r\le q<1$ by geometric tails, including vanishing endpoint corrections. No positive root there. No uniformity up to 1 by unboundedness of the limit versus bounded polynomials.
* At 1, S gives $-N-1$, T gives $-(N-2)$ and the other two differ from T by a unit. At $r>1$ the ordinary terms $-r^{n-1}$ do not vanish and S tends to $-\infty$. For T the sign of $Q$ determines divergence off $g$. At $g$ the value is **exactly zero for every row**, despite diverging absolute totals. U gives $-g^{N-2}$ there and V gives $g$. Even $e_N=1/N+c_*/(Ng^{N-1})$ with $d_N=0$ gives arbitrary $c_*$ at $g$ while preserving the same fixed-index limits and leading terminal asymptotic.
* T's unique positive root is $g$, so the constant root sequence tends to $g$. The finite-valued pointwise limit on $(0,1)\cup\{g\}$ has an isolated zero there, with no finite limiting function on a neighborhood of $g$. V has roots approaching $g$ although its value there never vanishes. For each fixed $1<s<g$, V is eventually negative at $s$ and positive at $g$, so its largest root below $g$ tends to $g$. For U, $(r-1)P_N^U=r^{N-1}(r-2)+1-r(r-1)$. Thus $P_N^U(2)=-1$ yet roots approach 2 from above by the same sign argument.


Dividing T by the positive $G_{N-2}$ gives exactly $Q$ on the whole positive axis. Alternatively $r^{1-N}P_N^T\to Q/[r(r-1)]$ locally uniformly on $r>1$ by the geometric formula. Both preserve finite roots and change the limiting problem. Neither is unit coefficient normalization. Applying such a factor to the field **before** differentiation also differentiates the factor. No generalized summation is assumed.

## 4. Field away from zero time

For $0<r<1$ and fixed finite $u$, $|z_n-1|\le |u|r^n$. The difference from the zero-time sum converges absolutely but cannot remove its divergence. At $r=1$ all terms share the same unit factor $e^{-iu}$. For $r>1$ oscillations matter.

**Exceptional times at $g$.** Set $\beta=-1/g$. The numbers $g^n+\beta^n$ are integers by the recurrence with initial values 2, 1 and each next value the sum of its two predecessors. At $u=2\pi k$ for nonzero integer $k$, $z_n=e^{iu\beta^n}=1+O_u(g^{-n})$. Again the harmonic divergence persists. At $u=2\pi g^{-j}$, each fixed integer $j\ge1$ shifts this argument by $j$ modes. Thus bad times accumulate at zero. They are even dense by taking integer multiples on each such grid. There is no uniform field limit on any time interval at $g$.

**Conditional convergence for almost every time at each fixed $r>1$.** Here is a direct proof in Lebesgue measure. On any bounded interval $I$ of $u$, integrating a cross term for $m<n$ costs at most $2/(r^n-r^m)\le 2r^{-n}/(1-1/r)$. For the tail block $M\le n<2M$, $M=2^j\ge4$, each subinterval of indices $J$ therefore satisfies

$$
\int_I\left|\sum_{n\in J}z_n/n\right|^2du
\le |I|\,|J|/M^2 + K_r |J|^2 r^{-M}/M^2 .
$$

At each of the $j+1$ dyadic levels, summing over disjoint pieces costs at most $|I|/M+K_r r^{-M}$. Each initial part of the block is a disjoint union of at most one piece per level. Cauchy–Schwarz bounds the integral of the squared maximum over those initial sums by $(j+1)^2(|I|/M+K_r r^{-M})$. Hence the integrals of the maxima are summable over $j$ by Cauchy–Schwarz against 1. Their sum is finite almost everywhere, so full and partial blocks satisfy the Cauchy criterion there. Exhaust the line by countably many bounded intervals. Field corrections transfer this conclusion to T, U and V. It gives no guarantee at a prescribed time.

Exact contrasting check at $r=2$, $u=2\pi/3$ gives alternating conjugate phases with real part $-1/2$, hence divergence. At $r=3$, $u=\pi/2$ the phases alternate $i,-i$ starting at $n=1$, giving conditional convergence by alternating harmonic tails.

## 5. Fixed-time weighted sums and derivatives

For S the complex weighted tail terms are $-r^{n-1}z_n$. For $r\ge1$ they fail the term test at **every** time. The same holds after multiplication by $-iu$ for $u\ne0$. At $r=1$ moving rows have $L_N(z)=e^{-iu}P_N(1)$. At $0<r\le q<1$ weighted sums converge absolutely and uniformly in $r,u$ by geometric bounds, also for (8) with bounded $B_n$. The factor $u$ requires bounded time for that uniform derivative estimate. A convergent formal derivative does not supply the missing field. For example subtracting $F_N(r,0)$ yields a different, convergent field there, differentiable on compact subintervals by the same bounds.

**Moving complex rows for $r>1$.** The term test on S alone does not decide T. With $m=N-1$ the increment from T row $N$ to $N+1$ is

$$
r^{m-1}(r^2 z_{m+2}-r z_{m+1}-z_m).
$$

If it vanishes in the limit, the bracket tends to zero. For $r>g$ the triangle inequality excludes this. For $1<r<g$ put $w_m=z_{m+1}/z_m$. Taking magnitudes gives $\Re w_m\to (r^4-r^2-1)/(2r)=a$. Dividing the bracket by $z_{m+1}$ gives $r^2 a=r+a$, impossible since $r^2-1<r$ and $a\le1$. At $g$ this forces $w_m\to1$. As $w_m=z_{m-1}$ there, $z_m\to1$. Write $ug^m=2\pi k_m+\epsilon_m$ with integers $k_m$ and real $\epsilon_m\to0$. The recurrence of powers forces $\epsilon_{m+2}-\epsilon_{m+1}-\epsilon_m$ to be a multiple of $2\pi$ tending to zero, hence eventually zero. Thus eventually $\epsilon_m=D\beta^m$. If $D=0$, two consecutive phases are exact integer multiples, impossible for $u\ne0$ by irrationality of $g$ (this tests the tail recurrence only). Expanding $z_m=1-iD\beta^m+O(g^{-2m})$, the increment has leading term

$$
-iD g^{m-1}\beta^m(g^2\beta^2-g\beta-1)=-iD(-1)^m/g
$$

with vanishing remainder. This contradicts convergence. Thus T and V fail for all fixed nonzero times. For U the increment is $r^{N-1}(r z_{N+1}-2z_N)$, impossible unless $r=2$. There $z_{N+1}=z_N^2$, so convergence requires $z_N\to1$. Small residual angles then double exactly and must eventually vanish. Conversely eventual unity (dyadic $u/(2\pi)$) makes U eventually constant since $P_N^U(2)=-1$. Its field still diverges.

**The unspecified sine term.** For S at $r\ge1$ a necessary condition in (8) is $r^{n-1}b_n\to0$. At $g$, even $B_n=0$ fails at every time. If cosines tended to zero then $z_n$ would approach the set $\{i,-i\}$ while $z_{n+2}=z_{n+1}z_n$ approaches $\{1,-1\}$, a contradiction. At 1 the fixed bracket for constant $B$ gives zero identically when $\cos u+B\sin u=0$ and divergence otherwise. At $g,u=2\pi$, T with $B_n=0$ actually tends to a **positive** number. Subtract the all-ones bracket, whose T sum is zero. Now $\cos(2\pi\beta^n)-1=O(g^{-2n})$ gives a summable weighted correction with vanishing endpoint effects and strictly positive interior contributions. In contrast the complex T sum fails. On any chosen event with no vanishing sines, setting $B_n=-\cot(ur^n)$ annihilates every bracket, a potentially unbounded event-specific choice. No unique time-dependent (8) follows.

### Does the sum itself have a ratio derivative?

One sufficient rule on a compact ratio interval is convergence at one ratio and uniform convergence of the continuous derivatives. Integrate the derivatives from that ratio and pass to the limit using the uniform error times the interval length. For fixed coefficients, upper ratio $R>0$ and bounded times, $\sum |a_n|<\infty$ and $\sum_{n\ge1}n|a_n|R^{n-1}<\infty$ suffice. Add a summable derivative majorant and use suprema of weights for variable coefficients. The original tail fails the first bound everywhere and the second for $R\ge1$. As an exact control, $a_n=s^n$, $0<s<\min(1,1/R)$, gives $F(r,0)=1/(1-s)$ and $L(1)=s/(1-sr)^2$ by the geometric formula. Even here the actual origin derivative is zero.

Failure of the rule alone would leave open differentiability. The following separate argument rules out a classical differentiable field on a ratio neighborhood at **any** $r_0>1$ with $u\ne0$ fixed, even differentiability just at its center if defined throughout the neighborhood.

On a compact interval $[a,b]\subset(1,\infty)$ around $r_0$, for $n>m\ge0$ the phase difference $u(r^n-r^m)$ has derivative of magnitude at least $|u|(1-1/a)n a^{n-1}$, monotone in magnitude (compare second derivatives). Integration by parts on **any** subinterval bounds the integral of $z_n\overline{z_m}$ by $K_{a,u} a^{-n}/n$ using the total variation of the reciprocal derivative. Thus the partial fields are Cauchy in square mean by summable diagonal squares and absolutely summable integrated cross terms. Their square-mean limit agrees almost everywhere with any everywhere pointwise sum (take a subsequence with summable squared errors). The uniform endpoint corrections do not change it.

Now average the limiting field times $\overline{z_N}$ on the centered interval of length $\ell_N=a^{-N/2}$. For each fixed $N$ this integral passes through the square-mean limit by Cauchy–Schwarz. The diagonal is exactly $-1/N$. Earlier indices together contribute at most $O(N a^{-N}/\ell_N)$ using bounded coefficients, later indices $O(a^{-N}/\ell_N)$ by geometric decay. But differentiability at $r_0$ would give $F(r,u)=F(r_0,u)+O(\ell_N)$ there. The constant contributes $O(a^{-N}/\ell_N)$ by the same oscillatory bound with $m=0$, the error $O(\ell_N)$. Both are $o(1/N)$, impossible. A finite change such as V leaves this obstruction intact. This argument concerns ordinary neighborhood differentiation, without assigning pointwise values from a mean alone.

## 6. Phase substitution and order of operations

At the stipulated indexed phases sine vanishes but cosine and $z_n$ equal $(-1)^n$. Thus (8) yields **$-P_N(-r)$**, whereas (9) uses $P_N(r)$. Even multiples only, or a sign change in odd weights, would change the prescription. At $g$, $Q(-g)=2g$ and $G_{N-2}(-g)=(1-(-g)^{N-2})/(1+g)$, so T's substituted expression grows in magnitude. U adds the penultimate contribution $-(-1)^{N-1}g^{N-2}$ to this signed T expression (equivalently use $-P_N^U(-g)$), which cannot cancel its leading growth since $2g/(1+g)\ne1$. S fails the term test. At 1 the signed T expression alternates between zero and $-1$. Below 1 signed S and T give $1/(1+r)-r$ with root $1/g$ by absolute convergence. None of these indexed substitutions proves a common event.

Sampling each **field term** at its own $u_n=n\pi/r^n$ instead gives a conditionally convergent alternating tail, $C+\log 2-1/2$ for S and T (integrate finite geometric sums on $[0,1]$ with remainder bounded by $1/(N+1)$). Its total ratio derivative is zero since the sampled phases are constant. Sampling each **partial derivative term** instead inserts $-iu_n$ into the signed weighted sum. For S the tail terms are $i\pi n(-1)^n/r$, failing the term test. This distinguishes both procedures from differentiating at fixed time.

For $r>1$, $u_n\to0$ but the phase of the sampled mode stays $n\pi$. At each fixed cutoff, taking $u\to0$ first gives the origin results. At $g$ taking T's cutoff first gives no complex weighted limit at any nonzero $u$. Even joint limits of the derivative depend on the path. For T at $g$, set $u=c_0 g^{-N}$ with small fixed $c_0>0$. Taylor expansion with $P_N^T(g)=0$ gives

$$
-iu L_N(z)=-u^2 g P_N^T(g^2)+O(u^3 g^{3N})
=-c_0^2\frac{g Q(g^2)}{g^4(g^2-1)}+o_N(1)+O(c_0^3).
$$

The error follows from bounded $|na_n|$ and a geometric sum. For sufficiently small fixed $c_0$ these values stay away from zero, unlike the zero-time path. With $0<r<1$ bounded geometric tails instead allow the weighted complex limit and zero-time evaluation to commute.

**Boundary for later work.** Finite fields, their true derivatives, the explicitly defined polynomial family and the algebraic signed phase test are available with their distinct assumptions. No ordinary infinite stationary field at $g$ or maximum has been obtained. Existence of a common time, spatial extensions and physical claims are outside this pass.
