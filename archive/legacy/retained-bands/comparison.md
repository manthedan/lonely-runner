# Comparison on a set of missed times

[Main results and proof index](README.md)

Use the [notation of the theorems](README.md).

## 1. The two-time estimate

Suppose a list $`R\subseteq V`$ has $`M(R)\le1+o(1)`$. Let $`F`$ be any measurable set covered by its retained intervals except on measure $`o(1)`$. Write $`F_u=F\cap(F-u)`$ and let $`Z_u`$ be the event that a single retained interval of $`R`$ on the real line, among the periodic copies, covers both $`t`$ and $`t+u`$. Put

```math
S(u)=\sum_{v\in R}\alpha_v\min(vu,2/N).
```

Assume uniformly for $`u\ge0`$ that

```math
\Pr(F_u\cap Z_u)\le (M(R)-S(u))\Pr(F_u)+o(1). \tag{4}
```

Then $`|F|=o(1)`$.

Here are the details, adapting [the comparison in Projection cuts](../projection-cuts/turnover.md#1-a-comparison) to a general set $`F`$. If the conclusion fails, pass to a subsequence with $`|F|\to f>0`$. Taking $`u=0`$ gives $`M(R)\to1`$. Let $`K_u`$ count real intervals in the periodic list containing exactly one of the two times. On $`F_u`$ with both times covered and $`Z_u`$ false we have $`K_u\ge2`$. The two uncovered exceptions together have measure $`o(1)`$, uniformly in $`u`$. Therefore

```math
S(u)\Pr(F_u)\le\tfrac12\mathbb E_t K_u(K_u-1)+o(1).
```

The [retained change estimate](../uniform-turnover/product.md) gives, for every $`b>0`$ and $`\gamma=1/10000`$,

```math
\mathbb E_{u\in[b,2b]}\mathbb E_t K_u(K_u-1)
  \ll S(b)(S(b)^\gamma+N^{-\gamma}).
```

The masks restricted to $`R`$ still meet its assumptions.

Fix an integer $`J>2/f`$. For fixed $`0<a<1/2`$ take $`h>0`$ with $`S(h)=a`$ by continuity. For $`1\le j<J`$, monotonicity and concavity give $`a\le S(jh)\le Ja`$. Apply the estimates at displacement $`ju`$ with $`u`$ uniform on $`[h,2h]`$. We obtain

```math
\mathbb E_u\Pr(F_{ju})\ll (Ja)^\gamma+o_a(1).
```

But $`L=\sum_{j=0}^{J-1}1_F(t+ju)`$ satisfies $`L(L-1)\ge2(L-1)`$. Averaging gives

```math
J|F|-1\le\sum_{j=1}^{J-1}(J-j)\mathbb E_u\Pr(F_{ju}).
```

This is impossible upon taking $`N\to\infty`$ and then $`a\downarrow0`$.

## 2. Two useful geometries

Suppose the retained intervals on $`R\cup S`$ almost cover, with $`M(R)\le1+o(1)`$. We give two criteria implying $`d(S)=o(1)`$.

**Real separation.** Assume $`\max S/\min R\to0`$ when both are nonempty. Use the retained misses of $`S`$ for $`F`$. As in [Projection cuts §2](../projection-cuts/turnover.md#2-a-speed-cutoff), test at $`t+u/2`$ with intervals of lengths $`(2/(Nv)-u)_+`$ on the retained centers of $`R`$. Their count dominates the indicator of $`Z_u`$ and its mean is $`M(R)-S(u)`$. Enlarge these midpoint intervals about their centers by a factor $`L\to\infty`$ with $`L\le\sqrt N`$ and $`L\max S/\min R\to0`$, assigning weight $`1/L`$.

The new count has unchanged mean and variance $`o(1)`$ uniformly in $`u`$, by [the symmetric interval estimate (4)](../projection-cuts/scales.md#1-symmetric-intervals-and-triangles). Indeed all centers with a given reduced denominator have identical retained labels or are all absent, and at denominator $`q\mid v`$ the enlarged radius is at most $`L/(Nv)\le1/(2q)`$ for large $`N`$. The midpoint set $`F_u+u/2`$ has at most $`4N\max S`$ boundary points. Its $`2L/(N\min R)`$-neighborhood has measure at most $`\Pr(F_u)+o(1)`$. Every enlarged interval whose original met this set lies in that neighborhood. Integration and Cauchy–Schwarz give (4). If $`S`$ is empty, (4) follows directly by the union bound with $`F`$ the entire circle. This also proves that retained mass at most $`1+o(1)`$ can never almost cover by itself.

**Divisor separation.** Assume that for a positive integer $`Q`$, the retained misses on $`S`$ differ by measure $`o(1)`$ from a set $`F`$ measurable in $`Qt\bmod1`$. Suppose also

```math
\Pr_{j\bmod Q}\big(\exists v\in R:Q/\gcd(Q,v)\mid j\big)=o(1). \tag{5}
```

Again (4) follows. Use the [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) with the original masks on $`R`$ and intervals

```math
I_{v,n}=[-1,1]\cap([-1,1]-Nvu),
```

omitting empty intersections. The count has mean $`M(R)-S(u)`$ and dominates $`1_{Z_u}`$. The parameter $`\omega`$ there is bounded by the left side of (5), so the conditional expectation of this count given $`Qt\bmod1`$ has variance $`o(1)`$ uniformly in $`u`$. Since $`F_u`$ is measurable on this quotient, Cauchy–Schwarz gives (4). The retained intervals of $`R`$ almost cover $`F`$, so §1 applies.
