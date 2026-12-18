# Counting the displacements at the new endpoint

[Main results and proof index](README.md)

## 1. The qualitative endpoint

The [long-path reduction, §§1–4](../long-paths/reduction.md#1-a-score-with-small-pair-loads) applies with $`b`$ from [Theorem 1](README.md#1-weighted-triples) in place of its earlier height exponent. In particular, with the scores, caps and deletions there, at triple height $`D\ge N^{b-o(1)}`$ the total central weight with $`h\ge N^\lambda`$ is $`o(N^2)`$ for each fixed $`\lambda>0`$. This statement concerns the actual hit weights with an absolute pointwise completion bound at one designated pair, as in that proof.

Indeed after restricting the first pair to one with that bound, all the necessary weighted hypotheses hold by the same displacement cuts. Write

```math
R=H(x,y)/N,\qquad u=\gcd(x,y)/\gcd(x,y,z),\qquad
1\le n=|k|f\le2R,\qquad f=|c|/u\in\mathbb Z
```

for a positive displacement at that pair and its relation to the opposite coefficient. If a positive normalized amount of this weight remains, Theorem 1 allows us to restrict to $`D=N^{b+o(1)}`$, $`h=N^{1+o(1)}`$, up to $`o(N^2)`$ weight. Any violation at a fixed margin with positive normalized weight would give a contrary large family in joint dyadic bands. Thus

```math
R=N^{b-1+o(1)},\qquad f=N^{1+o(1)},\qquad |k|=N^{b-2+o(1)}.
```

Since $`b>5/2`$, the complementary divisor $`|k|`$ exceeds $`N^{1/2}`$ for all large $`N`$. The [short exponent interval estimate](../triple-heights/divisors.md) gives only $`o(R)`$ possible displacements uniformly, and the absolute weight bound $`O(1/R)`$ per displacement yields the contradiction. This explains why the weighted threshold can be used even with the $`o(1)`$ loss in the exponent. The other height tests in the cited reduction require only $`b>5/2`$.

## 2. A quantitative version for the raw weights

We give the constants of [Theorem 2](README.md#2-almost-covers) in the notation of [the earlier quantitative count](../branches/endpoint.md). Fix $`0<\epsilon\le 2^{-13}`$. In that setting the raw weights at $`D>N^{b-\epsilon}`$ have the same displacement representation and satisfy Theorem 1 after negligible deletions, by the same [opposite-divisor reduction](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds).

For every large family there with limiting exponents $`\mu,\alpha`$ we obtain

```math
b-\epsilon\le\mu\le b,\qquad
0\le1-\alpha\le1.409(b-\mu),\qquad
[f]=\alpha,\qquad [|k|]=\mu-1-\alpha.
```

The [cofactor estimates](../height-frontier/frontier.md#1-varying-the-number-of-rows) provide a prime divisor $`p`$ of $`|c|`$ with $`[p]\ge(\mu-1)/2`$ and $`[|c|/p]\le (2\alpha+1-\mu)/2`$ when all three cofactor exponents are positive. Otherwise $`[p]\ge2\alpha-1`$ and $`[|c|/p]\le1-\alpha`$. This prime survives division by $`u=N^{o(1)}`$. Since

```math
.7098<b-\epsilon-2\le\mu-1-\alpha\le b-2+.409\epsilon<.7101,
```

the following tests cost only $`o(N^2)`$ weight by the same limiting-family argument.

```math
\begin{aligned}
  &2R\le N^2,\qquad
    1-1.4095\epsilon\le\log_N f\le 1+.0005\epsilon,\\
  &p\mid f,\qquad p\ge N^{p_0},\qquad f/p\le N^{H_0},\qquad
    N^\lambda\le n/f\le N^{R_0},\\
  &p_0=.8549,\quad H_0=.1451,\quad \lambda=.7098,\quad R_0=.7101.
\end{aligned}
```

Use [the repeated-visit bound](../branches/endpoint.md#2-the-walk-calculation) for the proportion $`T(\epsilon)`$ of such $`n`$ in prefixes of length at most $`N^2`$ in upper limit. Put $`a=\log2`$, $`w=1.410\epsilon`$, $`r=H_0 2^{-K}`$ and $`y=w/r`$. The bound on the rough factor is now

```math
1+\log 2+.57(R_0/H_0-2)<3.350.
```

Thus in (2) of that proof use these parameters and replace $`3.400`$ by $`3.350`$. The [rational check](check_displacement.py) gives the following strict upper bounds.

| $`\epsilon`$ | $`K`$ | $`32T(\epsilon)`$ below |
| --- | --- | --- |
| $`2^{-50}`$ | 46 | $`.1025747`$ |
| $`2^{-51}`$ | 47 | $`.0946540`$ |
| $`2^{-59}`$ | 55 | $`.0502879`$ |
| $`2^{-76}`$ | 72 | $`.0137679`$ |
| $`2^{-80}`$ | 76 | $`.0102268`$ |

For the uniform bound set $`x=\log_2(1/\epsilon)`$ and $`\theta=1-(1+\log a)/a`$. Use [the preceding uniform estimate](../branches/endpoint.md#3-uniform-estimate). For $`13\le x\le20`$ and $`20\le x\le26`$ the old bounds $`0.134,0.059`$ still hold with $`K=10,16`$ respectively, omitting the subtractions. After multiplying by $`(xa)^{3/2}2^{x\theta}`$ the upper bounds are below $`25`$. For $`x\ge26`$ use $`K=\lceil\log_2(H_0/(2\epsilon))\rceil`$ and $`v=r/(2\epsilon)\in[1/2,1]`$. The smooth term after multiplication is below $`.01`$. Since $`H_0>1/8`$ the same bound on $`x/(K+2)`$ applies. Using $`H_0^{2-\theta}<.02491`$, $`a^{3/2}<.578`$, $`2^\theta<1.063`$ and $`v^\theta\le1`$, the remaining term is at most

```math
\frac{3.350\cdot1.782\cdot .02491\cdot .578\cdot1.063}{\lambda p_0}
  \left(192+\frac{32\cdot1.410}{2v}\right)
  \left(\frac{26}{24-\log_2 v}\right)^{3/2}.
```

By log-convexity in $`\log v`$ it suffices to test the endpoints, both below $`37.95`$. This proves the uniform bound with constant $`38`$.

Finally use [the two projections from displacements](../branches/endpoint.md#4-from-displacements-to-pairs-and-triples). The raw weight per displacement at the first pair is at most $`1/(2R)`$, giving the stated tail. For the pair and triple constants use the prefix bound by partial summation as there. With

```math
\Lambda=13/124-32/2^{20}-32T(\epsilon),
```

the values in Theorem 2 obey $`32\delta_{\mathrm{pair}}<\Lambda`$ and $`96\cdot27\cdot2\delta_{\mathrm{weight}}<\Lambda`$. This proves all the claims of that theorem.
