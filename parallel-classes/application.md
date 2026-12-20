# Applying the incidence theorem

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-applications). Start with [the previous range](../dual-triples/README.md#2-consequences) and take

```math
40/107\le\alpha<3/8,\qquad
13/40\le\beta_0=3-1/\alpha<1/3,\qquad
\omega=5\beta_0-1<2/3.
```

Use the proof of [Anchor Determinants](../anchor-determinants/README.md#2-proof). We specify all the range changes.

## 1. Two legs at one vertex

In [the initial estimates (5)–(6)](../anchor-determinants/groups.md#1-initial-ranges), $`1/\alpha>2.6`$, $`2-3\alpha-3/4>0`$ and $`1-3\beta_0>0`$ preserve the required margins. For $`1/4\le\beta\le\beta_0`$ we now have

```math
k\le 2+(3-\beta)\alpha<2+(11/4)(3/8)<3.032,\qquad
k+c\beta\le3+c\beta_0\quad(c\ge1).
```

At high degree $`t\le 2\beta-1/2<1/6`$ and at unequal degrees $`\sigma\le\beta-t<1/12`$.

In [the common candidate problem](../anchor-determinants/groups.md#2-the-common-candidate-problem) the exponent of $`W^2/T`$ is at most $`5\beta_0=1+\omega<2`$. In the notation of [the two-sided selection](../anchor-determinants/groups.md#3-matching-on-both-sides), if both $`a_i\le J-1`$ then $`H_i=J-a_i\ge1`$ and $`\tau_1=\tau_2=\tau`$, $`m=2\tau`$ with $`0<\tau\le\omega`$. Taking the primitive candidates $`(b,n)`$ with $`b>0`$ and the different first-side groups gives $`\gtrsim P^{H_1+\tau}`$ incidences in a centered parallelogram of area $`\lesssim P^{1+\omega}`$. [Theorem 1](README.md#1-incidences) with its $`J`$ equal to $`H_1`$ contradicts this. Thus (7) there still gives a group band with $`a>J-1`$.

## 2. The two graph cases

For [high degree](../anchor-determinants/high.md) use $`2/3`$ as the large class threshold since $`\rho\ge1-\beta+2t>2/3`$. We have $`1+t<4/3`$, so there are $`\lesssim P^{1/3+t}`$ such classes per bin. The ambiguity comparison uses $`2/3+2t<1`$, and $`3t<1`$ suffices for the other deletion. After the lift,

```math
g'>4-3\beta-k\ge1-3\beta_0>0,\qquad
g'-(2+\beta-k)>2-4\beta>0.
```

The upper exponent for $`(W')^2/T'`$ is $`7\beta_0-1<4/3`$. The right degree exponent is at least $`\rho>2(1/3)`$, giving the second candidate argument.

For [unequal degrees](../anchor-determinants/mixed.md), the case of few right vertices uses $`7\beta_0-2<1/3`$ and $`-1+3\beta<0`$. In the other case apply (11) there with

```math
\psi<(1+2\beta)/3<5/9.
```

The reverse count has $`g'>5-3\beta-k-\psi>\max(0,3+\beta-k)`$ since $`k+3\beta\le3+3\beta_0`$ and $`2-4\beta-\psi>0`$. The upper exponent for $`(W')^2/T`$ is

```math
7\beta_0-2+2\psi<13/9.
```

Thus both uniqueness tests with denominator $`P^2T`$ save a power. A fixed leg has $`\lesssim P^{4/9}`$ candidates, so the final pairing argument uses $`B\ge2-\beta-\psi>1>2(4/9)`$. The return to the original exclusion is unchanged.

## 3. Triples and a single grid

For [the two corollaries and the grid argument](../anchor-determinants/README.md#2-proof), we have $`1/\alpha>8/3>2.6`$ and $`2\alpha<3/4`$. For $`H^{1/\alpha}\le N`$ this gives $`H^2/N\le H^{-2/3}`$ and $`H^5/N^2\le H^{-1/3}`$. In the weighted reduction $`\gamma<\mu-1\le\alpha<1/2`$. These are the required hypotheses for the transfers there. In [the angular estimate](../explicit-grid/README.md#2-using-the-angular-estimate) we still have $`1/\alpha>5/2+1/20`$ and $`h_1 M\le N^{2\alpha}<N^{3/4}`$. Taking

```math
\max(s,15/11)<a<A<1+\alpha_0<1+\alpha<11/8
```

leaves room for subpower enlargements from $`\alpha_0`$ to $`\alpha`$ and yields the asserted single-grid range by [the pair-height argument](../explicit-grid/README.md#3-the-pair-height-obstruction).
