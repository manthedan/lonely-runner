# The displacement count and the constants for almost covers

[Main results and proof index](README.md)

We apply [Theorem 1](README.md#1-a-bound-for-weighted-triples) and the [count of displacements by repeated visits to the minimum](../tangent-rank/endpoint.md). The interval of exponents is narrower here because fewer labels are needed at the first prime.

## 1. Initial parameters

Use the raw weights of [the triple-height theorem](../triple-heights/central.md) in the [polynomial normalization](../fixed-height/README.md), before coloring and with the discarded label first on mixed triples. Fix $`0<\epsilon\le2^{-13}`$ and consider

```math
D>N^{\beta-\epsilon}.
```

These hits are central. Apply the [individual displacement reduction](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds) at all three pairs as in [the previous count](../tangent-rank/endpoint.md#1-parameters-of-the-displacement-count). It deletes $`o(N^2)`$ weight and permits use of Theorem 1. In particular at the first pair put

```math
R=H(x,y)/N,\qquad u=\frac{\gcd(x,y)}{\gcd(x,y,z)}.
```

For the positive displacement $`n`$ we have

```math
1\le n=|k|f\le2R,\qquad
f=|c|/u\in\mathbb Z,\qquad k\in\mathbb Z\setminus\{0\},
```

where $`c`$ is the opposite coefficient of a chosen shortest relation. On a family of weight $`N^{2-o(1)}`$ with limiting exponents $`\mu=[D]`$ and $`\alpha=[h]`$ in the notation of [the weighted reduction](main.md#1-weighted-reduction),

```math
[u]=0,\qquad [f]=\alpha,\qquad [|k|]=\mu-1-\alpha,\qquad
\beta-\epsilon\le\mu\le\beta,\qquad
0\le1-\alpha\le1.946(\beta-\mu).
```

For $`|c|=p s_c`$ with $`p`$ prime, the [cofactor estimates](../height-frontier/frontier.md#1-varying-the-number-of-rows) give $`[s_c]\le(2\alpha+1-\mu)/2`$ and $`[p]\ge(\mu-1)/2`$ if all cofactor exponents are positive. Otherwise $`[s_c]\le1-\alpha`$ and $`[p]\ge2\alpha-1`$. In either case $`[s_c]<0.1431`$ and $`[p]>0.8569`$. The prime survives division by $`u`$. Also

```math
0.7138<\beta-\epsilon-2\le\mu-1-\alpha\le\beta-2+0.946\epsilon<0.7142.
```

Thus after deleting a further $`o(N^2)`$ weight we may impose $`2R\le N^2`$ and

```math
\begin{aligned}
  \log_N f&\in[1-1.947\epsilon,\,1+0.003\epsilon],\\
  p\mid f,\qquad p&\ge N^{p_0},\qquad f/p\le N^{H_0},\qquad
    N^\lambda\le n/f\le N^{R_0},\\
  p_0&=0.8569,\qquad H_0=0.1431,\qquad
    \lambda=0.7138,\qquad R_0=0.7142.
\end{aligned}\tag{1}
```

A fixed positive fraction of weight violating any test would yield limiting exponents contradicting these bounds or $`H\le D`$ and $`\beta<3`$.

## 2. The walk calculation

For $`1\le X\le N^2`$ we bound the number of positive integers $`n\le X`$ permitting a factorization in (1) by $`(T(\epsilon)+o(1))X`$ uniformly in $`X`$. Write

```math
w=1.95\epsilon,\qquad a=\log2,\qquad
r=H_0\,2^{-K},\qquad y=w/r
```

for any fixed integer $`K\ge1`$. The harmonic sum over the part with prime factors above $`N^{H_0}`$ in [the displacement estimate](../height-frontier/divisors.md#2-removing-two-primes-and-grouping-the-rest) is eventually at most

```math
1+\log2+0.57(R_0/H_0-2)+o(1)<3.400
```

since $`R_0/H_0>3`$. The distinguished prime $`p`$ is above this cutoff and all prime factors of $`f/p`$ are at most $`N^{H_0}`$. The exponent interval for $`p`$ at fixed cofactor has width $`w`$ and lower endpoint at least $`p_0`$ after intersection with the threshold in (1).

Use [the earlier walk formula, equations (2)–(4)](../tangent-rank/endpoint.md#2-repeated-visits-to-the-minimum) with these parameters. For the walk quantities $`C_j,U_j`$ of [the finite recurrences](../height-frontier/divisors.md#3-a-walk-estimate-and-finite-formulas), set $`W_j(y)=C_j+yU_j`$. Keeping the first three subtractions for consecutive visits gives for $`K\ge3`$

```math
T(\epsilon)\le
  \frac r\lambda+
  \frac{3.400\cdot1.782\,H_0^2}{\lambda p_0}
  \left(\frac{ea}{2}\right)^K
  \left(W_K(y)-\sum_{j=1}^3 2^{-j}q_j W_{K-j}(y)\right),
  \qquad
(q_1,q_2,q_3)=(e^{-1},e^{-2}/2,2e^{-3}/3).\tag{2}
```

Here $`T`$ can be taken to be the limit superior of the largest proportion in question. The same $`y`$ is used in each term. [Exact rational enclosures](check_score.py) for the recurrences and constants give the following bounds.

| $`\epsilon`$ | $`K`$ | Upper bound on $`32T(\epsilon)`$ |
|---:|---:|---:|
| $`2^{-51}`$ | 47 | $`0.09588`$ |
| $`2^{-59}`$ | 55 | $`0.05088`$ |
| $`2^{-76}`$ | 72 | $`0.01391`$ |
| $`2^{-80}`$ | 76 | $`0.01033`$ |

## 3. Uniform estimate

Put $`x=\log_2(1/\epsilon)`$ and $`\theta=1-(1+\log a)/a`$, so $`ea/2=2^{-\theta}`$ and $`\theta<0.087`$. We claim

```math
T(\epsilon)\le40\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}.
```

For $`13\le x\le20`$ use $`K=10`$ and for $`20\le x\le26`$ use $`K=16`$. Dropping the subtractions in (2) and evaluating at the left endpoint of each interval by monotonicity gives less than $`0.134`$ and $`0.059`$ respectively. Multiplying by $`(xa)^{3/2}2^{x\theta}`$ at the right endpoints gives less than $`25`$ in both cases.

For $`x\ge26`$ take $`K=\lceil\log_2(H_0/(2\epsilon))\rceil`$ and put $`v=r/(2\epsilon)\in[1/2,1]`$. As in [the previous uniform estimate](../tangent-rank/endpoint.md#3-uniform-estimate), use the full consecutive-visit expression before truncating its subtractions. The [uniform walk bounds](../height-frontier/divisors.md#4-uniform-estimate) bound this expression by $`(192+32y)/(K+2)^{3/2}`$. Multiply by $`(xa)^{3/2}2^{x\theta}`$. The smooth term contributes at most $`2(xa)^{3/2}2^{-(1-\theta)x}/\lambda<0.01`$, decreasing in this range. Because $`H_0>1/8`$ we have

```math
\frac{x}{K+2}\le\frac{x}{x-2-\log_2 v}\le\frac{26}{24-\log_2 v}.
```

Using $`v^\theta\le1`$, the other term contributes at most

```math
\frac{3.400\cdot1.782\,H_0^{2-\theta}a^{3/2}2^\theta}{\lambda p_0}
  \left(192+\frac{32\cdot1.95}{2v}\right)
  \left(\frac{26}{24-\log_2 v}\right)^{3/2}.
```

This expression is log-convex in $`\log v`$, since the logarithm of each nonconstant factor is convex in that variable. At $`v=1/2,1`$ it is below $`39.84`$, using $`H_0^{2-\theta}<0.02426`$, $`a^{3/2}<0.578`$ and $`2^\theta<1.063`$. This proves the uniform estimate.

## 4. From displacements to pairs and triples

Use [the two applications of the displacement count](../tangent-rank/endpoint.md#4-from-the-displacement-count-to-pairs-and-triples). For raw weight, each first-pair displacement costs at most $`1/(2R)`$. Applying our count with $`X=2R`$ at at most $`N^2`$ pairs proves the tail estimate of Theorem 2.

For the explicit constants the [three-time surplus](../turnover/three-times.md) leaves score at least $`13/124-32/2^{20}-o(1)`$ after the previous deletions and before coloring. Our preliminary deletions cost $`o(1)`$ score. The new upper-tail count holds on every prefix, so partial summation as in that application loses at most $`32T(\epsilon)+o(1)`$ score. Hence one can take any

```math
0<\delta_{\mathrm{pair}}<\frac{\Lambda}{32},\qquad
0<\delta_{\mathrm{weight}}<\frac{\Lambda}{96\cdot27\cdot2},
```

where $`\Lambda=13/124-32/2^{20}-32T(\epsilon)`$. The [two projections](../turnover/endpoint.md#2-the-two-projections) give the pair count before coloring and the triple conclusions after coloring and simultaneous restrictions. All four rows of Theorem 2 satisfy these inequalities by the table above. This proves the theorem.
