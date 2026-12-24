# R-007 · What survives comparison?

Pass 2 · Codex · 2026-12-24 UTC · [D09](../../research/DECISION_LOG.md) · [Brief](../../handoffs/investigations/phase-1a-coefficients.md)

**The conclusion stands, with a stronger alternative reading.** A geometric sequence with an independent addition rule can single out the golden ratio. That construction explains the form of (7). It leaves the field at the origin constant as the trial ratio changes. No reviewed source derives a unique interference maximum at that event from the four fixed amplitudes.

The [first pass](independent-review.md) is preserved verbatim at [17104fe](https://github.com/billyweisberg/codon-field-investigation/commit/17104fe7b105934d3ba674a31b936f0addbac8aacac15c5835396a6d4a5078a9), parent `50ce6e7f7016b3384c678051cfba2e549ef8fb632770635fbbb524d801d5ab3e`. Its exposure note applies. I then opened the [R-006 transfer](../../handoffs/sessions/2026-12-24-origin-review.md), analyses and registers, prior discussion and external sources. The comparison baseline is main `90b2d0ce41d9b71af0d7be29f8e25912cfea033cf068b5f1cde52315ac7bf895`. See [W1, W2 and W4](../../references/SOURCE_MANIFEST.md), [literature revisions](../../references/R-007-sources.md), [claims](../../research/CLAIM_REGISTER.md) and [premises](../../research/ASSUMPTION_REGISTER.md).

## R-006 and the limit at the origin

**Agreement.** The [lead's E01–E03](../R-006/origin.md) and [independent check](../R-006/independent-review.md) agree with Pass 1 on the finite reading of W4, printed pp. 2–5. The unbound momentum index in (6) drops out. Under A-001 and A-002 the fixed field is $C-7/6$, in common field units. The literal squared coefficient norm exceeds one for all real $C$. Common constant rescaling preserves the tie and roots, though it changes the field value in general. The lead's www copy remains unavailable for byte comparison. F-001 was accepted in D09.

**Qualification adopted from F-001.** E03's zero-position wording needs zero time as well for the polynomial identification. At $x=0$, for nonzero $t$, write

$$
Q(r,t)=\frac{\partial_r\Psi_3(0,t;r)}{-i\omega_o t}
=\sum_{n=1}^3 n A_n r^{n-1}e^{-i r^n\omega_o t}.
$$

Its continuous extension gives $Q(r,0)=P(r)$, whereas the unscaled derivative vanishes for every $r$ at the event. R-006's $B$ is my $F$. Under A-003 the signed slope $\partial_t\operatorname{Im}\Psi_3(0,0;r)=-\omega_o F(r)$, in field units per time, has a strict maximum where $F$ has a strict minimum for the printed signs. This adds a possible real objective to Pass 1. Its sign depends on the overall phase and W4 does not identify it with interference height.

**New check prompted by R-006.** A zero of the extended quotient need not be approached by exact zeros. For $a=3A_3>0$, $b=2A_2<0$, $d=A_1<0$ and a root $q>0$, the continuous limit of $\operatorname{Im}Q(r,t)/t$ at $(q,0)$ is

$$
-\omega_o(dq+bq^3+aq^5)
=-\omega_o[(-d)(q^3-q)+(-b)q(q^3-q^2)].
$$

Substitute $aq^2=-d-bq$ to obtain the second form. Both differences have the same nonzero sign for $q\ne1$. Continuity of each sine divided by time excludes nearby zeros at nonzero times even if the real trial ratio varies. At the printed root the limit is $-2\omega_o g^2$, as in R-006. The exception is informative. If $P(1)=0$ the common frequency gives $Q(1,t)=e^{-i\omega_o t}P(1)=0$ identically. Requiring increasing frequencies excludes this case.

## Strongest supporting reading

**Source.** The [W1 abstract](https://fractalfield.com/mathematicsoffusion/originalpublication.html), lines 171–175, connects recursive addition and multiplication. W2 lines 651–655 repeat it. W1 lines 1112–1125 and W2 lines 1592–1605 repeat W4 p. 4's qualification about particular coefficients and normalization. These related accounts supply motivation, with no independent replication. In separate work, [Kramer K3, p. 8, Fig. 4 and final paragraph](https://arxiv.org/pdf/2111.09953v6#page=8) explicitly combines geometric spacing with a sum of two frequencies in discussing modulated oscillators. The reported response uses a different quantity and setup. Only the arithmetic is relevant here.

**Local interpretation A-006.** Let $f>0$ in Hz. Require the successive frequencies $f,rf,r^2f$ to satisfy $f+rf=r^2 f$. Dividing by $f$ forces $r^2-r-1=0$ with a unique positive solution. The same identity holds in angular frequency units. It also explains how to reproduce the polynomial using (5). Requiring $P$ to represent that residual for **all** trial ratios, up to a positive constant $\lambda$ in field units, forces

$$
(A_1,2A_2,3A_3)=\lambda(-1,-1,1)
$$

by coefficient comparison. This gives the relative signs and reciprocals. $A_0$ remains free. This is a possible design rationale added in Pass 2. The abstracts do not specify this mapping from a frequency relation to amplitudes. Neither frequency addition nor equality of the three effective magnitudes follows from unit coefficient norm or the origin derivative.

**Test of necessity.** Requiring only the same positive root is weaker. For any $u>0$, $(r-g)(r+u)$ has that root. For $0<u<g$ its linear and constant coefficients are negative, so even with the printed signs there are many inequivalent choices. Conversely the rational unit vector $(2,-4,-2,1)/5$ gives $P=(r-2)(3r+2)/5$, with a nonzero constant mode. This control breaks the addition rule while satisfying signs and norm. Thus the control challenges selection by those weaker premises alone. If one independently requires addition, 2 is excluded by construction.

## Critical readings and disposition

- [Steven Novella N1](https://theness.com/neurologicablog/another-theory-of-everything-oh-my/), lines 416–421 and 429–430, challenges Winter's broad inference from the golden ratio and emphasizes testing how one might be wrong. He gives no derivation for (5)–(7). My countertest asks what would defeat non-uniqueness. Fixing the relative magnitudes as above does defeat it for the polynomial. It still gives no preference in the origin value.
- [Thomas Joseph Brown B1](https://www.alkemix.art/p/the-radius-of-error), line 221, paragraph on Winter after the Planck illustration, objects to dimensional reasoning in wider scaling claims. Applying that objection to this step would miss the problem. Both phase terms are dimensionless, $P$ has amplitude units and (7) is dimensionless after choosing an amplitude unit. Even the omitted factor $-i\omega_o t$ is dimensionless. Its **zero** is decisive. Neither essay establishes a flaw by authority. Broader physical assertions on either side were not tested.

**Change log for [F-002](../../research/FINDINGS.md).** No root count, derivative, control or sensitivity result changed. I added the signed-slope reading, strengthened the nonzero-time check and narrowed the claim about missing justification. There is a plausible algebraic motivation for the shape of the coefficients. The reviewed finite argument still lacks an independent requirement that the modes obey the additive relation, a field normalization law and an identified real interference objective connecting that relation to a maximum. This is a conditional mathematical result. It gives no evidence of intent, physical mechanism or relationship to another programme.
