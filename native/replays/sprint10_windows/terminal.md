# The ends of the intervals in a nearly complete cover

<!-- Sprint 10 (29 December 2026) source file chair/ends/REPORT.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

29 December 2026. Chair draft for independent review. There is no starting safe point, normalization of the speeds, or given grid in the first result. [The application](windows.md) concerns an arbitrary grid subset below the full length $`N`$. Neither result resolves ordinary Lonely Runner.

## 1. Setup and barrier

Time is uniform modulo one. $`N\ge4`$ is an integer. Use the retained-size hypotheses (project file native/claims.jsonl at c87e930c) at the project pin, reproduced here with their conclusion.

> N≥4, any finite set of distinct positive integer speeds. At most one interval of length 2/(Nv) per center j/v is retained by Boolean masks nonincreasing in gcd(j,v) under divisibility. The retained mean M=2Σα_v/N is bounded by fixed A. Uniform t and independent uniform u in [h,2h], h>0.
>
> For S_f=Σ α_v min(vh,2/N), the number K of real intervals covering exactly one of t,t+u satisfies E[K(K−1)]≪_A S_f(S_f^γ+N^−γ) with γ=1/10000. Thus retained union mass is at least M−O_A(M(M^γ+N^−γ)). No cardinality or height bound.

For an ordinary list retain only the widest bad interval at each rational center, namely the one supplied by the smallest speed there. A smaller speed $`w<v`$ competes at $`j/v`$ exactly when $`v/\gcd(v,w)\mid j`$, giving the required monotonicity. The union is unchanged. Write $`X`$ for the count of retained intervals, $`p=\Pr(X=0)`$, $`\ell_I=2/(Nv)`$ for their lengths and $`M=\sum_I\ell_I`$, summing once per period. In this note intervals can include their endpoints in all length computations. If the strict survivor length tends to zero then $`p\to0`$, including the case of isolated safe points.

In the ordinary ladder $`1,\ldots,N-1`$, $`p=0`$, but some ends are completely free of overlap. In fact the length-weighted distribution function of the fraction of the right half covered by other centers tends to

```math
\frac{\eta\log(1/\eta)}{1-\eta},\qquad 0<\eta<1. \tag{1}
```

Thus the exceptional mass in the next result cannot have a universal linear bound in $`\eta`$. See §7.

## 2. Terminal overlap theorem

Fix $`0<b\le1/2`$. On $`I`$, take the last $`b\ell_I`$ and let $`d_b(I)`$ be the fraction of that part also covered by a different retained center. For the first $`b\ell_I`$ the same result holds. Uniformly for $`0\le\eta\le1`$,

```math
D=\sum_{I:\ d_b(I)\le\eta}\ell_I
\ \ll_{A,b}\ (\eta+p+1/N)^{\gamma/20}. \tag{2}
```

The point is vanishing, without a speed cutoff. The exponent is just convenient for recording the losses. The test is **per individual interval**, so even an adversarial choice among the numerators of each speed cannot put positive limiting mass on ends with vanishing overlap. The chosen intervals need not satisfy a gcd mask. The full parent list does.

## 3. An enlarged count [uses 1]

For any sublist of speeds freeze the original masks. Write $`m`$ for its retained mean. Enlarge each interval in this sublist about its center by a factor $`1\le L\le N/2`$ and give it weight $`1/L`$, producing $`Z`$. Then

```math
\int Z=m,\qquad {\mathrm{Var}}(Z)\le m/L+O(m^{3/2}/\sqrt L).
```

This is the estimate of [Koukoulopoulos, Maynard and Yang, Theorem 2, p. 3](https://arxiv.org/pdf/2404.14628v2#page=3) at exponent $`1/2`$, also used in the project's speed cutoff (project file archive/legacy/fixed-height/scales.md at c87e930c). Each active reduced denominator $`d`$ has all its reduced centers and just one retained speed $`v`$ there, since the gcd at that speed is $`v/d`$. The theorem's input is $`\psi(d)=Ld/(Nv)\le1/2`$, zero at absent denominators. Extend past the finite cutoff by a divergent tail with $`\psi=1/2`$, which changes no term through the cutoff. The unweighted mean is $`Lm`$. Divide the variance by $`L^2`$. In particular $`\int X^2\ll_A1`$. The primary statement and hypotheses were checked, its proof is an external input.

## 4. A median speed forces a reciprocal tail [uses 2 for notation, 3]

Suppose $`D>0,\ \eta<1/4`$. Take a length-weighted median speed $`B`$ among the selected intervals in (2). At least $`D/2`$ in length lies on each weak side of the median. For those of speed at most $`B`$ let $`E`$ be the union of the middle halves of their chosen terminal parts. Since the portions with $`X=1`$ are disjoint,

```math
|E|\ge bD/8.
```

The union $`H`$ of the entire selected terminal parts has $`|H\cap\{X\ge2\}|\le bD\eta`$.

Take $`8/b\le R\le2N`$, use all parent speeds $`v\ge RB`$, and enlarge with $`L=bR/8`$. If any enlarged interval meets $`E`$, its entire original interval is inside the corresponding terminal part. Indeed the distance available on each side is at least $`b/(2NB)`$, and $`(L+1)/(Nv)\le b/(4NB)`$. It is a different interval and its whole length is paid by $`X`$ on $`H\cap\{X\ge2\}`$. Hence

```math
\int_E Z\le\int_{H\cap\{X\ge2\}}X\ll_A\sqrt{bD\eta}.
```

If $`Lm\gg_b D^{-2}`$ with sufficiently large constant, §3 and Chebyshev give $`\Pr(Z<m/2)\le bD/16`$. Thus $`\int_E Z\ge bDm/32`$. Including the other case, the original retained mean of speeds at least $`RB`$ is

```math
m_{\ge RB}\ll_{A,b}D^{-2}/R+\sqrt{\eta/D}. \tag{3}
```

This is a restriction on **all** faster parents even if they have few selected ends. A mere qualitative bound on escaping fast mass would not control the change scale below.

## 5. Leaving the selected intervals [uses 1,4]

Take $`1/N\le s\le b,\ h=s/(NB)`$. Integrating (3) up to $`2/s`$, using $`m_{\ge RB}\le A`$ at smaller $`R`$, gives

```math
S_f(h)=\frac{s}{2}\int_0^{2/s}m_{\ge RB}\,dR
  \ll_{A,b} D^{-2}s\log(2/s)+\sqrt{\eta/D}.
```

From every selected interval at speed at least $`B`$ take the final $`\min(h,b\ell_I)`$ part. Their total length with multiplicity is at least $`sD/4`$, since $`h/\ell_I\ge s/2`$. For $`u`$ uniform on $`[h,2h]`$ each such occurrence is a departure from its real interval. The initially multiply covered occurrences cost at most $`bD\eta`$. In all other cases the initial interval is unique. Either $`t+u`$ is missed, or some other real interval arrives, costing $`K(K-1)`$. The two times have uniform marginals. Apply THM_RETAINED_SIZE on the **whole original family**, never to the arbitrary choice of ends. This gives

```math
sD/4\le bD\eta+p+O_A(S_f(h)(S_f(h)^\gamma+N^{-\gamma})).
```

## 6. Conclusion [uses 5]

Put $`\epsilon=\eta+p+1/N`$. Along any sequence with $`\epsilon\to0`$ and $`D\ge\epsilon^{\gamma/20}`$, take $`s=\epsilon^{1/4}`$. The first two terms are $`o(sD)`$. The scale bound gives $`S_f(h)\ll_{A,b}\epsilon^{1/4-\gamma/10}\log(2/\epsilon)`$, making the last term $`o(sD)`$ as well, a contradiction. For $`\epsilon`$ bounded below use $`D\le A`$. Reflection treats the other end. This proves (2).

In an almost cover, apart from $`o(1)`$ in retained mass in the iterated limit, the intervals cannot be almost entirely private on either end. For example let $`m_v=2\alpha_v/N`$ and let $`e_v`$ be the increase of strict safe length on dropping speed $`v`$ in an ordinary list. It is at most the singly covered portion of the winning intervals of $`v`$. Therefore

```math
\lim_{\tau\downarrow0}\limsup_{N\to\infty}\sum_{v:e_v\ge(1-\tau)m_v}m_v=0
```

whenever $`p\to0,\ M=O(1)`$. At least half the length of such a speed has right-half overlap fraction at most $`4\tau`$, by Markov. This gives no lower bound on $`e_v`$.

## 7. Exact obstruction [uses 1]

In the ladder, the retained centers are $`a/q`$ reduced with $`1\le q<N`$. A different interval of order $`r`$ cannot reach the center itself by spacing. To meet its right half in positive length requires a positive determinant strictly below $`(q+r)/N<2`$, hence determinant one. The unique candidate to the right has denominator $`N-q\le r<N`$ with $`ar\equiv-1\bmod q`$. It meets or touches the endpoint, and its extent to the right goes beyond that endpoint. Thus the right-half fraction is $`(q+r-N)/r`$, with zero for tangency. Exactly one such center for each $`q`$ coprime to $`N`$ has a bare right half. The $`q=1`$ convention includes the lift at zero. Their full interval lengths sum to $`2\sum_{q<N,(q,N)=1}1/(Nq)`$.

The pairs are precisely all coprime $`(q,r)`$ in the triangle $`q,r<N,\ q+r\ge N`$. Give each weight $`2/(Nq)`$. Möbius inversion on any fixed truncation $`q/N\ge\rho>0`$ gives area density $`1/\zeta(2)`$, by fixed-divisor Riemann sums and the summable $`O_\rho(d^{-2})`$ tail. The omitted weight is $`\le2\rho`$. The total tends to $`2/\zeta(2)`$. Dividing by it, the limiting fraction at threshold $`\eta`$ is

```math
\int_0^1\frac{\min(x,\eta(1-x)/(1-\eta))}{x}\,dx
  =\eta\log(1/\eta)/(1-\eta).
```

This proves (1). Exact controls compare both halves at 22,526 centers against independent sweeps, and include all ten project oracle cases. Results are finite checks only. Next see [the arbitrary-remainder argument](windows.md).

## 8. Replay and checks



Where the shared CPU wrapper is unavailable use the same Python command directly. The independent sweep checks terminal lengths, total mass against the project election formula, strict safe length against the project union oracle, both directions of contact, and the upper-half obstruction. The window tests include 20,515 contacts and 36,855 lift congruence tests. A finite arithmetic match is separate from the limiting argument.
