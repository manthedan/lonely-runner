# Two consecutive counts on a selected part of the circle

<!-- Sprint 10 (29 December 2026) source file chair/adjacent/REPORT.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

29 December 2026. Application of the [pointwise marked estimate](marked.md), pending its independent review. The second input is THM_RETAINED_SIZE (project file native/blueprints/THM_RETAINED_SIZE.md at c87e930c) at the project pin. The ordinary problem still needs a reason that the remaining speeds cannot satisfy the excess inequality in §10. In particular, no independent pair or triple law is assumed.

## 1. Two sharp warnings

* The artificial law $`\Pr(X=1)=2/3,\Pr(X=4)=1/3`$ has factorial moments $`2,4,8`$ and no escape. First through third moments with their independent values are insufficient without a further constraint. We exclude this support even **conditionally** on a positive part of a marked grid. A conclusion that merely excludes every single constant would leave this example alive.
* Separation really matters. Choose the odd $`q\in(N/4,N/2]`$, and let $`F`$ clear the speeds $`q`$. At speed $`2q`$ keep numerators coprime to $`q`$, then select only even ones. A selected hit implies a core hit. Thus on $`F`$ the selected count is identically zero. Distinct $`q`$'s never keep the same center, since doubling it determines the reduced denominator $`q`$. The parent fraction is $`\varphi(q)/q`$, the selected fraction half that, and the sum of parent fractions is $`\gg N`$ by Möbius inversion on odd integers. Yet $`\Pr(F)\ge3/4-o(1)`$. At $`N=32`$ the joint probability of $`F`$ and a selected hit goes from zero to $`3871/57200`$ on replacing each speed $`2q`$ by $`10q`$ and keeping the same numerator rule. That finite change illustrates sensitivity, without making the asymptotic separation hypothesis true.

## 2. Statement

Take $`N\to\infty`$, time $`t`$ uniform modulo one. Use arbitrary finite sets of distinct positive integer speeds $`v`$, no height or cardinality restriction. Write $`n/v`$ for real lifts of their centers. Use the following two choices.

1. A parent mask at each speed is a Boolean function of $`e=(n,v)`$ nonincreasing under divisibility, with at most one speed retained per real center. Write $`f_v`$ for the fraction of retained numerators modulo $`v`$. Assume $`aN\le\sum f_v\le AN`$, with fixed $`0<a\le A`$.
2. From each parent mask select **any** subset of its gcd classes with total numerator fraction $`b_v\ge b f_v`$, for a fixed $`b>0`$. No monotonicity is imposed on this second selection. Let $`X(t)`$ count selected intervals $`|vt-n|\le1/N`$. Endpoints may be discarded in length calculations.

Let $`F`$ be any Boolean event of bounded complexity on the marked lattice at $`gt`$ from [Marked §2](marked.md), $`g`$ a varying positive integer. This includes a survival test on any subset of $`g[1,CN]`$ specified by bounded-degree polynomial phase intervals. Boundedly many translates by $`O(1/(gN^2))`$ in time can also occur in the event. Assume $`\liminf\Pr(F)>0`$. For $`v/g=A_v/B_v`$ reduced put $`S_v=A_v/N+B_v`$. The separation assumption is

```math
\sum_{S_v\le L} f_v=o(N)\qquad\text{for each fixed }L.
```

Then

```math
\liminf_N \max_{k\ge0}\min\{\Pr(F,X=k),\Pr(F,X=k+1)\}>0. \tag{A}
```

In particular each parity has positive lower mass on $`F`$. Any subset of counts without consecutive integers misses positive mass there, even if the subset varies with $`N`$. One may change $`F`$ on a set of length $`o(1)`$. The whole-circle version $`F=\mathbb T`$ needs no separation. A finite race application uses all winners, $`b=1`$.

## 3. Inputs and terminology

The exact project card at c87e930c (project file native/claims.jsonl at c87e930c) for THM_RETAINED_SIZE reads as follows.

> N≥4, any finite set of distinct positive integer speeds. At most one interval of length 2/(Nv) per center j/v is retained by Boolean masks nonincreasing in gcd(j,v) under divisibility. The retained mean M=2Σα_v/N is bounded by fixed A. Uniform t and independent uniform u in [h,2h], h>0.
>
> For S_f=Σ α_v min(vh,2/N), the number K of real intervals covering exactly one of t,t+u satisfies E[K(K−1)]≪_A S_f(S_f^γ+N^−γ) with γ=1/10000. Thus retained union mass is at least M−O_A(M(M^γ+N^−γ)). No cardinality or height bound.

Apply it only to **parent** masks, with mean bound $`2A`$. Write $`S_f(h)`$ for its scale sum. We also use the new marked estimate (P) and [the elementary shear argument](shear.md). No assertion from gln enters as a theorem. See §11 for predecessors.

## 4. Local first moments [uses 2, Marked §§2–4]

Intersect each parent hit separately on each gcd class with an arbitrary deterministic interval in its scaled coordinate $`z=N(vt-n)\in[-1,1]`$, allowing empty intervals. Write $`D(t)`$ for the resulting count. Then

```math
\mathbb E[1_F D]=\Pr(F)\mathbb E D+o(1). \tag{B}
```

The error is uniform over all such interval choices, including different choices for every speed and class. For $`F`$ intersected with a translate by $`u`$ satisfying $`gN^2|u|\le C'`$, (B) holds with that new event, uniformly at fixed $`C'`$. Indeed the second event is another bounded chart test, with the vertical coordinate changed by $`gN^2u`$ times the horizontal one. This follows from the statement (P) for box events: put $`c=gN^2u`$, $`|c|\le C'`$, cut each horizontal window into $`m`$ equal pieces $`J_k`$ with left endpoints $`Q_k`$, and replace the sheared test $`Q\in J_k,\ z+cQ\in I`$ by the box test $`Q\in J_k,\ z\in I-cQ_k`$, with the same marks. All these boxes lie in one fixed bounded rectangle. The two events differ only when a nonzero lattice vector lies in one of $`2m`$ unmarked boxes $`J_k\times`$(an interval of length $`2C'|J_k|`$ around an endpoint of $`I-cQ_k`$) for one of the boundedly many tests, of total area $`\alpha=O_{C,C'}(1/m)`$. Under uniform time the expected number of nonzero lattice vectors in a box $`J'\times I'`$ is at most $`(N|J'|+1)|I'|/N`$, so that event has probability $`\le\alpha+O(m/N)`$, and by (P) for these boxes the same bound up to $`o(1)`$ holds under every primitive sample used below. Apply (P) to the box approximation at fixed $`m`$, and let $`m\to\infty`$ after $`N`$.

To prove (B) condition a hit first on $`e=(n,v)`$, putting $`d=(e,A_v)`$. For $`d\le S_v/K_0`$ the normalized conditional error tends uniformly to zero as $`K_0\to\infty`$ after taking the upper limit in $`N`$, by (P) as in Marked §4. This error is multiplied by the original weight of the class, so it sums over an arbitrary number of labels at bounded total parent mean.

## 5. Tails relative to the parent mass [uses 4]

For the remaining $`d`$, the total conditional probability given parental retention is at most $`\sqrt{K_0/S_v}\,T(A_v)`$, where $`T(m)=\sum_{d\mid m}d^{-1/2}`$. Indeed the expectation of $`\sqrt{(n,A_v)}`$ on unrestricted numerators is at most $`T(A_v)`$, since $`A_v\mid v`$. Conditioning on retention cannot increase it. The capped prime valuations of a uniform numerator are independent by CRT and the parent mask is decreasing while the square root is increasing. Nonpositive covariance follows by subtracting two independent copies on one coordinate and inducting over the coordinates.

Use Half §1 with weights. For $`L<S_v\le2L`$, there are at most $`2L`$ possible denominators per numerator $`A_v\le2NL`$. Each pair occurs at most once and $`f_v\le1`$. The estimate $`\sum_{m\le Y}T(m)^8\ll Y`$ follows by bounding the eighth power with $`\prod_{p\mid m}(1-p^{-1/2})^{-8}`$, expanding and averaging with Euler factors $`1+O(p^{-3/2})`$. Thus Hölder gives

```math
\frac1N\sum_{L<S_v\le2L}\frac{f_v T(A_v)}{\sqrt{S_v}}
  \ll_A L^{-1/4}.
```

Sum the geometric tail and use separation on the finite initial part, for each fixed $`K_0`$. This proves (B) even though the selected subset of the parent need not itself have a decreasing mask.

## 6. A unique departure [uses 3]

Fix a small $`s\in(0,2a)`$, choose $`h>0`$ with $`S_f(h)=s`$ by continuity and take $`u`$ uniform on $`[h,2h]`$. Let $`D(t)`$ count selected hits in the last $`\min(vh,2/N)`$ of their interval in phase, so each leaves its **real** interval on moving to $`t+u`$, up to endpoints. Then $`\mathbb E D\ge bs`$, and $`D\le K`$. On the event $`F(t)F(t+u)=1`$, allowing for a weight of at most $`\mathbb E K(K-1)`$, these departures give

```math
\Pr(F(t),F(t+u), X(t)=X(t+u)+1)
  \ge\mathbb E[1_F(t)1_F(t+u)D(t)]-O_A(s(s^\gamma+N^{-\gamma})). \tag{C}
```

At $`K=1`$ and $`D>0`$ the one changing parent is the selected departure. At $`K\ge2`$, $`D\le K(K-1)`$. This proves (C). Counting real lifts is important even if the number of labels hit at the two times happens to be the same.

With $`F`$ the whole circle, (C) gives probability $`\ge bs/2`$ for sufficiently small fixed $`s`$, then large $`N`$. Any fixed positive bound in (C) implies (A). Indeed by $`\mathbb E X\le2A`$ discard both counts above a sufficiently large fixed cutoff, then pigeonhole the remaining finitely many edges. Both time marginals are uniform.

## 7. Some parents are fast [uses 4–6]

Argue on any subsequence purporting to violate (A). If $`\sum_{v\ge\rho gN} f_v\ge\rho N`$ for some fixed $`\rho>0`$ and a further subsequence, then $`gN^2h\le s/\rho^2`$ for $`s<2\rho`$. Also $`\Pr(F\triangle(F-u))\ll_F gN^2u`$ for $`u\ge0`$. Indeed each fixed vector constraint with $`1\le |q|\le CN`$ has $`O(g|q|)`$ endpoints on the time circle, and the horizontal marks are fixed. Sum over $`q`$ and the bounded number of constraints. Vertical vectors $`q=0`$ do not change. Thus at all these $`u`$, (B) for the intersection shows the leading term in (C) is at least $`bs\liminf\Pr(F)/2-o_N(1)`$ for small fixed $`s`$. Decrease $`s`$ first if necessary to dominate the error in (C). This contradicts the choice of subsequence.

## 8. All parents are slow in mass [uses 6, Shear §§1–7]

Otherwise $`\sum_{v\ge\rho gN}f_v=o(N)`$ for every fixed $`\rho>0`$. For fixed $`u`$, at displacement $`u/(gN^2)`$ the probability the selected count changes is at most $`2S_f(|u|/(gN^2))=o(1)`$, by splitting at $`\rho gN`$ then sending $`\rho`$ down to zero: if no $`\rho>0`$ has $`\limsup\sum_{v\ge\rho gN}f_v/N\ge\rho`$, then by monotonicity in $`\rho`$ this upper limit is zero for every $`\rho`$, and $`S_f(|u|/(gN^2))\le A\rho|u|+o(1)`$. The index $`k=k_N`$ of the whole-circle pair of §6 lies below the fixed cutoff and may vary with $`N`$; Shear §1 is applied to $`B_N=1_{X=k_N}`$ and to $`B_N=1_{X=k_N+1}`$. Separation is not used in this case (it holds automatically: at most $`\rho L^2N`$ speeds $`v<\rho gN`$ have $`S_v\le L`$). The same holds for the indicators of any specified count. Hence [Shear §1](shear.md) transfers the unconditional pair of consecutive masses from §6 to $`F`$, contradicting failure of (A).

## 9. Consequence for a genuine race [uses 4–8]

Use a core consisting of the marked grid speeds, and $`F`$ their strict survivor set with positive lower length. Among the remaining speeds at each rational center elect the smallest speed with that center. This keeps all of the union, and uses decreasing gcd masks since a competitor $`w<v`$ is present exactly when $`v/(v,w)\mid n`$. Use every winner. Suppose these masks are separated in the sense of §2. Then the retained mean $`\mu=2\sum f_v/N`$ satisfies $`\mu\le2`$ for an $`N-1`$ speed race and $`\mathbb E[X\mid F]=\mu+o(1)`$. If the full race has strict survivor length tending to zero, then $`\mu\ge1-o(1)`$ and (A) applies, so the conditional probability of at least two different centers stays positive and in fact $`\liminf\mu>1`$. If $`\mu\to1`$, both misses and multiple hits have positive lower probability, by the mean and (A). For edits changing $`F`$ on $`o(1)`$ length, the transfer of an unbounded first moment uses $`\mathbb E X^2=O_A(1)`$ from §3 at $`h=2/N`$, when $`K\ge X`$ almost surely.

## 10. A test for dependence after conditioning [uses 9]

Define $`T(k)=(k)_3`$ for $`k\le4`$, $`T(k)=6(k)_2-16(k-1)+1`$ for $`k\ge5`$, using falling factorials. Then $`0\le T(k)\le(k)_3`$, and

```math
T(k)-6(k)_2+16(k-1)
=\begin{cases}(k-1)(k-4)^2,&k\le4,\\ 1,&k\ge5.\end{cases}
```

Only $`k=0`$ costs negatively. The only other values failing to pay at least one are $`1,4`$. By (A), a near cover as in §9 must satisfy

```math
\liminf_N \left(\mathbb E[T(X)-6(X)_2\mid F]+16(\mu-1)\right)>0. \tag{D}
```

This holds also on every marked subevent of $`F`$ with positive lower probability. It suffices to compute quadratically growing quantities. In particular the two simultaneous bounds $`\mathbb E[(X)_2\mid F]\ge\mu^2-o(1)`$ and $`\mathbb E[T(X)\mid F]\le\mu^3+o(1)`$ ensure **positive lower strict length**. Otherwise pass to a subsequence with length tending to zero. The expression in (D) is at most $`(\mu-2)(\mu^2-4\mu+8)+o(1)`$, impossible. The strictness at $`\mu\to2`$ uses the exclusion of the two-point law of §1.

## 11. Dependencies and next test

The earlier two-time argument (project file archive/legacy/grid-remainder/comparison.md at c87e930c) supplies the strategy at common radius. The retained grid theorem (project file native/blueprints/THM_RETAINED_GRIDS.md at c87e930c) permits much more general grids with ordinary monotone masks. For such masks it and the same change estimate already allow a related single-departure argument. The new application here uses submasks that need not be monotone at all and keeps their chosen gcd classes in (B). The cubic obstruction has antecedents in the earlier scalar calculation. No priority claim. The translated block defeats replacing conditional moments by global ones. Testing the signed combination in (D) directly is sharper than demanding the two separate bounds, but the actual arbitrary-race inequality remains unproved. The exact checks include all ten canonical oracle inputs and both signs of a finite lower bound. Replay output and finite controls certify no asymptotic premise by themselves.
