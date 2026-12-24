# R-007 · What selects the ratio?

Pass 1 · Codex · 2026-12-24 UTC · [Brief](../../handoffs/investigations/phase-1a-coefficients.md)

**Result.** Holding the four amplitudes fixed gives an exact tie at the origin. A separate quadratic has one positive root for the printed weights. Every positive target can be made its sole positive root, even with the printed three signs and a unit coefficient vector. These are different tests. Neither supplies a physical selection principle.

**Exposure.** The starting branch's state summary reported R-006 agreement on the fixed-amplitude origin value and open observable and normalization questions. The assignment names the golden case, suggests varying the last weight and asks about signs and norm. This calculation is independent but was never blind. I used the operational records and W4 only, leaving prior derivations, findings, backlog, lead comparison and outside commentary for after this commit.

**Input.** Donovan, Jones and Winter, W4, *Compressions, The Hydrogen Atom, and Phase Conjugation*, retrieved 2026-12-24 19:16:51 UTC. Local 878,030 bytes and SHA-256 `ac6e2b0f94a4c5ab13430af5759315176ab021ddf772766eb85f4c18602d34e4` match [manifest](../../references/SOURCE_MANIFEST.md) and [inventory](../../references/files.tsv). Read rendered sheets 5–8, printed pp. 2–5. Only the finite argument through (7) and the normalization and momentum prose enter. All calculations below are exact.

## What the source fixes

- Sheet 5, p. 2, (2)–(4) calls $\phi$ golden already. The modes have angular frequencies $\phi^n\omega_o$, and the text proposes determining $A_n$ by normalizing $\Psi$. Equation (4) has an infinite upper limit. I retain indices 0 through 3 to test the finite range in (5), without differentiating a series.
- Sheet 6, p. 3, Definition 1 describes synchronization. Equation (5) labels a complex sum as a ratio derivative and sets it to zero. The text after (7) claims maximal constructive interference at the origin. It gives no ordered real objective, comparison interval or separate prescription for measuring interference.
- Between (5) and (6) the authors set $A_n=[C,-1,-1/2,1/3]$, specifying $-1/n$ for $0<n<3$ and $1/3$ for $n=3$. No value or sign is given for $C$. I find no independent boundary data, mode strengths or derivation for the first minus sign, the second minus sign, the terminal plus sign, the reciprocal magnitudes or the cutoff in this argument. The factors $n$ in (5) cancel the denominators. This explains their algebraic effect without establishing how the authors chose them.
- Sheet 7, p. 4, first two paragraphs refer to particular coefficients, the need to study them and a sum of squares of one. Applying this as a restriction on these four real numbers is a test reading. Its applicability to this finite example is uncertain. Sheet 8, p. 5, opening and start of section 4.1 discuss varying a constant and retaining independent momenta.

## Test domain and derivative

Write $r$ for a trial value of $\phi$, $g=(1+\sqrt5)/2$ for the positive golden number. Take $r>0$ with $\omega_o>0$ fixed, allowing repeated frequencies at 1. For increasing frequencies retain only $r>1$. If $\phi$ is fixed by definition there is no optimization variable. In common amplitude units let $A=(A_0,A_1,A_2,A_3)$ be finite, real and fixed throughout each comparison. Hold $x,t,m,c,\hbar$ fixed too. The ratio is dimensionless, $\omega_o$ has units of inverse time, $p_n/\hbar$ of inverse length, and the phases are dimensionless. The source gives no absolute field scale. A squared modulus has squared field units.

With $\theta_n=p_n(r)x/\hbar-r^n\omega_o t$ the finite version of (4) is

$$
\Psi_3=\sum_{n=0}^3 A_n e^{i\theta_n},\qquad
\partial_r\Psi_3=i\sum_{n=0}^3 A_n e^{i\theta_n}
\left(\frac{x}{\hbar}p'_n(r)-n r^{n-1}\omega_o t\right).
$$

This chain rule holds where the momenta are differentiable. The p. 5 fixed-momentum reading sets $p'_n=0$. Keeping (3) instead gives $p_n^2 c^2+m^2c^4=\hbar^2 r^{2n}\omega_o^2$, incompatible with holding every $p_n$ fixed on an interval for $n>0$. Real modes of (4) require $\hbar\omega_o\min(1,r^3)\ge mc^2$ for nonnegative mass and the full four-mode range. Intersect all root sets below with any imposed domain. The origin evaluation works even at a threshold where differentiating a square root could fail.

At $x=t=0$, **evaluate first**. Every exponential is 1, so

$$
S=\Psi_3(0,0;r)=\sum_{n=0}^3 A_n,\qquad
\frac{dS}{dr}=0,\qquad I(r)=|S|^2,\qquad I'(r)=0.
$$

For the printed vector $S=C-7/6$. The real value, modulus and intensity proxy $I$ all tie across the domain, including at cancellation. Each point is a weak maximum and a weak minimum, with no strict optimum on an interval. Even the cross term $I-\sum A_n^2$ ties. Equal exponential phases do not align opposite signed contributions, since then $|S|<\sum |A_n|$. This compares ratios at one event, without optimizing position or time.

## What setting the printed sum to zero does

On sheet 6, (5) prints

$$
\frac{\partial\Psi}{\partial\phi}
=\sum_{n=0}^3 A_n n\phi^{n-1}e^{i(\frac{p_n}{\hbar}x-\phi^n\omega_o t)}=0.
$$

At fixed momenta the derivative above is this sum times $-i\omega_o t$. Dropping that factor can preserve a zero condition for $t\ne0$. At $t=0$ the factor vanishes identically. Requiring the sum itself to vanish there is an additional condition. In fact at $x=0$ it would cancel the term linear in $t$ in $\partial_r\Psi_3$ near zero. That is a different requirement from maximal height at zero.

Write the origin sum as

$$
P(r)=a r^2+b r+d,\qquad (a,b,d)=(3A_3,2A_2,A_1).
$$

$A_0$ drops out. Equation (6) retains $p_n$ in each phase and the prose just before it refers to “equation 1”. No change to either is needed to evaluate the sum at zero. The printed terms give $-1-r+r^2=0$, exactly (7). The roots are $g$ and $(1-\sqrt5)/2<0$. Only $g$ survives positivity, conditional on the weights and on using $P=0$.

For **distinct positive solutions** the complete count follows from the discriminant $\Delta=b^2-4ad$ and, for two real roots, their sum $-b/a$ and product $d/a$.

| Case | Positive solutions |
| --- | --- |
| $a=b=0$ | Every positive ratio if $d=0$, otherwise none |
| $a=0$, $b\ne0$ | One if $-d/b>0$, otherwise none |
| $a\ne0$, $\Delta<0$ | None |
| $a\ne0$, $\Delta=0$ | One double root if $-b/(2a)>0$, otherwise none |
| $a\ne0$, $\Delta>0$, $d/a<0$ | One |
| $a\ne0$, $\Delta>0$, $d=0$ | One if $-b/a>0$, otherwise none. Zero itself is excluded |
| $a\ne0$, $\Delta>0$, $d/a>0$ | Two if $-b/a>0$, otherwise none |

The unrestricted case includes a nonzero constant field. A unit coefficient sphere excludes the zero vector but allows $A_0=\pm1$ alone.

## Inverse test and attempts to exclude other answers

1. Keep $C,-1,-1/2$ fixed. For **any** admissible $q>0$ the unique terminal choice is
   $A_3=(1+q)/(3q^2)$. Indeed $3A_3 q^2=q+1$ and the other root is $-q/(q+1)$. This keeps all three signs. Freeze the resulting vector before varying $r$. Solving anew at each trial would change the experiment.
2. As a check, $q=2$ gives $A_3=1/4$ and $P=(r-2)(3r+2)/4$. Direct substitution gives $-1-2+3=0$, whereas the printed polynomial at 2 gives 1. With all three printed nonconstant weights fixed, changing $C$ cannot move the golden root. Even requiring all three $|nA_n|$ equal with those signs would fix it up to scale. That extra restriction needs its own justification.
3. Try imposing $\sum A_n^2=1$ while keeping the first three entries. This fails for **every** target because $C^2+1+1/4>1$. The printed squared norm is $C^2+49/36$. If relative weights suffice, divide the whole constructed vector by its positive Euclidean norm once. This preserves roots and signs and changes field scale. At $q=2,C=0$, $(0,-4,-2,1)/\sqrt{21}$ is an exact unit control.
4. Even fixing $A_0=C$ with $|C|<1$ permits every target. Multiply just $(-1,-1/2,(1+q)/(3q^2))$ by $\sqrt{1-C^2}$ divided by its own norm. For $|C|=1$ only the constant mode survives and strict signs fail. For $|C|>1$ no real unit vector exists. Thus signs and a common norm restrict the family but cannot choose the target. Different families may have different heights.
5. Coefficient norm alone does not define a field norm. For example a spatial integral of $|\Psi_3|^2$ would involve the mode overlap matrix on a specified domain with a specified measure. Even two coincident modes give cross terms. A basis, boundary conditions, inner product and normalization rule would be needed to equate such a norm with the coefficient sum. If normalization makes $A_n=A_n(r)$, the origin derivative becomes $\sum A'_n(r)$, with $\sum A_n A'_n=0$ for a unit real vector. The latter does not imply the former vanishes. For example $(\cos r,\sin r,0,0)$ has constant norm and varying sum. The fixed-amplitude result does not cover such changes.

## Extrema and stability of the separate constraint

An explicit alternative objective is the frequency moment in base-frequency units
$F(r)=A_0+A_1r+A_2r^2+A_3r^3$. Then $F'=P$ and $\partial_t\Psi_3(0,0;r)=-i\omega_o F(r)$. This gives (5)'s origin sum a derivative interpretation for another quantity. W4 does not identify this signed moment as the interference height.

At a simple positive root $s$, $F''(s)=P'(s)=2as+b$. Positive means a strict local minimum, negative a strict local maximum. A quadratic double root gives a stationary inflection of $F$ by integration of $a(r-s)^2$. Identically zero $P$ gives constant $F$. At an endpoint use the available side only. For the printed signs $a>0,d<0$ there is a single crossing from negative to positive on $r>0$, hence a strict global **minimum** of $F$ there, with curvature $\sqrt5$ in the printed case. $P$ itself has slope $\sqrt5$ at $g$ and its minimum at $1/2$. Minimizing $P^2$ would simply enforce the separate constraint. Overall sign reversal preserves roots and $I$ but reverses the extrema of $F$.

For a simple interior root, differentiating $P(s)=0$ gives the first-order change

$$
\delta s=-\frac{\delta A_1+2s\,\delta A_2+3s^2\,\delta A_3}
{2A_2+6sA_3}+O(\|\delta A\|^2).
$$

A common rescaling gives zero shift exactly. For unit vectors restrict first-order variations to the tangent plane. At the printed vector $\partial s/\partial A_3=-3g^2/\sqrt5$, consistent with the decrease in the terminal weight for the larger target 2. As a failure test take $P=(r-2)^2$ from $(A_1,A_2,A_3)=(4,-2,1/3)$. Adding $\epsilon$ to $A_1$ destroys both real solutions for $\epsilon>0$ and gives two positive roots $2\pm\sqrt{-\epsilon}$ for $-4<\epsilon<0$. The simple-root formula cannot be extended through that degeneracy.

The inverse construction tests mathematical specificity. It establishes neither author intent nor a measured or dynamically preferred ratio. An independently motivated law for relative amplitudes and an observable with a justified comparison rule remain separate missing inputs.
