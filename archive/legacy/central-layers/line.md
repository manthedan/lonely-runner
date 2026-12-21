# Covering the line with the sparse intervals

[Main results and proof index](README.md)

Use [the weighted laws](offsets.md#4-the-consequence-on-bounded-velocities). We have a finite measure $`\nu`$ on $`[0,\infty)`$ and write $`m=\nu([0,\infty))`$. For any $`R,\epsilon>0`$ we can use a single change of probability giving the moment limits (3) and the hole estimate (4) there. In particular the measure $`\nu`$ does not depend on this choice. We show

```math
\nu(\{0\})<1\qquad\Longrightarrow\qquad m\ge3/2. \tag{1}
```

This contradicts (2) of [the preceding chapter](offsets.md#2-the-two-lists), proving the structural proposition.

## 1. Fast intervals have at least one unit of mass

Set $`m_+=\nu((0,\infty))`$. Assume for a contradiction $`m_+<1`$. Use $`R>1`$ large and a continuity point $`a`$ of $`\nu`$ in $`(0,R^{-2})`$. At finite $`N`$ the expected number of points with $`u\le a`$ that cover some part of $`[-R,R]`$ tends to

```math
\int_{[0,a]}(1+Ru)\,d\nu(u).
```

Indeed the error condition is $`|e|\le1+Ru`$. Thus if $`\nu(\{0\})<1`$, the probability that no such interval is present is bounded below by a fixed $`\gamma>0`$ for all sufficiently large $`R`$ and then sufficiently large $`N`$.

Let $`Z`$ be the average over $`[-R,R]`$ of the number of covering intervals with $`a<u\le L`$, where $`L`$ is a large fixed continuity point. For

```math
f(u,e)=\frac1{2R}\int_{-R}^R1_{\{|e+su|\le1\}}\,ds
```

we have $`\int f(u,e)\,de=2`$ and $`0\le f\le\min(1,1/(Ru))`$ on this band.
The function is continuous at positive speeds, with bounded error support for $`u\le L`$. By the first and second factorial moment limits,

```math
\lim_N \mathbb E_*Z=\nu((a,L])\le m_+,\qquad
  \lim_N {\mathrm{Var}}_*(Z)=\int_{a<u\le L} f^2\,d\rho_L
  \le\int_{u>0}\min(1,1/(Ru))\,d\nu(u).
```

The upper bound tends to zero as $`R\to\infty`$ by dominated convergence, uniformly in the cutoffs. Write $`d=(1-m_+)/2>0`$. Choose $`R`$ so large that, for every such fixed $`L`$, the upper limiting probability of $`Z>1-d`$ is less than $`\gamma/2`$ by Chebyshev. Take $`\epsilon<\gamma d/4`$. With lower limiting probability at least $`\gamma/2`$ there are no slow hits on the segment and $`Z\le1-d`$. On this event at least a proportion $`d`$ of the segment is uncovered by the recorded intervals. This contradicts (4) there on taking $`L\to\infty`$. Thus $`m_+\ge1`$.

## 2. An integrated bound

Fix $`\lambda>0`$ and put

```math
b=\int\min(1,\lambda u)\,d\nu(u).
```

We prove

```math
1\le m-b+b^2/2. \tag{2}
```

Take finite $`L`$ as before. We use radii $`r/u`$ in scaled time with $`1\le r\le1+\delta`$, where $`0<\delta<1`$. Put $`R=2+2\lambda`$. Use all recorded points with $`u\le L`$ and $`|e|\le 3+RL`$, with centers at $`-e/u`$. At finite $`N`$ these are finitely many intervals of positive finite radii. They suffice on $`[-R,R]`$.

Let $`G_I(r)`$ denote covered length inside $`I=[-1,1]`$, and $`G_J(r)`$ inside $`J=[-R,R]`$. For $`s\in I`$ let $`P(s,r)`$ count the following charges.

* Count a core whenever $`s`$ lies within $`r(1/u-\lambda)_+`$ of a center.
* Count each ordered pair of centers $`s-x,s+y`$ with $`x,y\ge0`$, corresponding to distinct recorded points with reciprocal speeds $`A=1/u`$, $`C=1/v`$, if

```math
x\ge r(A-\lambda)_+,\qquad y\ge r(C-\lambda)_+,\qquad
r|A-C|\le x+y\le r(A+C). \tag{3}
```

We have, for almost every $`r`$,

```math
G_I(r)\le\int_I P(s,r)\,ds+r G_J'(r). \tag{4}
```

To see this, discard contained intervals, retaining a single copy of each repetition. Consider a covered point $`s`$ with no core, away from endpoints and centers. If a covering interval has center on the left of $`s`$, take the largest right endpoint among all remaining intervals with center on that side. The endpoint lies in $`(s,s+r\lambda]`$ and therefore in the interior of $`J`$. If it is met by an interval extending farther to the right, the latter has center to the right of $`s`$. The two give (3), by the core exclusion and the absence of containment. Otherwise the chosen endpoint is an exposed right endpoint. The same reasoning with left and right reversed applies if the covering interval has center to the right. Points charged to an exposed endpoint of an interval of radius $`r/u`$ have total length at most $`r/u`$, since they are between its center and that endpoint.

The covered length $`G_J`$ is continuous piecewise affine. Away from finitely many changes of endpoint order or crossings of the boundary of $`J`$, its derivative sums $`1/u`$ at the exposed endpoints inside $`J`$. This accounts for the last charges and proves (4).

Put $`m_L=\nu([0,L])`$ and $`b_L=\int_{[0,L]}\min(1,\lambda u)\,d\nu(u)`$. At every fixed $`s,r`$ the first and second moment limits give

```math
\limsup_N\mathbb E_*P(s,r)
  \le r(m_L-b_L)+\tfrac12 r^2 b_L^2. \tag{5}
```

Indeed the core condition in the error coordinate is $`|e+us|\le r(1-\lambda u)_+`$. For (3), translate $`x,y`$ by their respective lower bounds, as in [the local cost calculation](../clipped-spans/local.md#3-cost-of-an-overlapping-pair). The upper cutoff on their new sum is $`r(A'+C')`$ and the positive part of its lower cutoff is $`r|A'-C'|`$, where $`A'=\min(A,\lambda)`$ and $`C'=\min(C,\lambda)`$. The area in $`x,y`$ is therefore $`2r^2A'C'`$. The pair intensity has density $`uv/4`$ relative to $`dx\,dy\,d\nu(u)\,d\nu(v)`$. Integrating gives the bound. All tests have null boundary for positive $`u,v`$ since the errors have a Lebesgue factor. At $`u=0`$ use the same core test and declare the pair test false if either speed is zero. Indeed in (3) we have $`|x-rA|\le r\lambda`$, so any boundary with $`u=0`$ requires $`e=r`$, a null condition, and likewise for the other position. This justifies (5) even for an atom of $`\nu`$ at zero.

For fixed $`L`$ the expectations in (5) are uniformly bounded in $`s,r`$ for all large $`N`$, by the moment bounds on the whole compact window. Integrate (4) uniformly in $`r\in[1,1+\delta]`$ and take expectations. The derivative term is bounded above after integration by

```math
\frac2\delta\mathbb E_*(|J|-G_J(1)).
```

The left side is at least $`\mathbb E_*G_I(1)`$. By (4) of [the weighted laws](offsets.md#4-the-consequence-on-bounded-velocities), letting $`N\to\infty`$ and then $`L\to\infty`$ gives

```math
|I|(1-\epsilon)
  \le |I|\left((1+\delta)(m-b)
  +\tfrac12(1+\delta)^2b^2\right)
  +\frac{2|J|}\delta\,\epsilon.
```

We may take $`\epsilon\downarrow0`$ first and then $`\delta\downarrow0`$, giving (2). The integration in the radius is what allows arbitrary tails of the speed distribution, even if $`\int u\,d\nu`$ is infinite.

Finally $`b`$ varies continuously from zero up to $`m_+\ge1`$ as $`\lambda`$ increases from zero to infinity, including the limiting value. Evaluate (2) at $`b=1`$ by continuity. This gives $`m\ge3/2`$ and proves (1).
