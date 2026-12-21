# Counting displacements at the new endpoint

[Main results and proof index](README.md)

Apply the [weighted upper bound](sliding.md) to the raw weights of the [triple-height theorem](../triple-heights/central.md). We follow the [earlier displacement argument](../height-frontier/divisors.md), counting repeated visits to the minimum of its walk more precisely. This retains the [three-time score constants](../turnover/endpoint.md) at the new height exponent.

## 1. Parameters of the displacement count

Take $`0<\epsilon\le2^{-13}`$ fixed and consider

```math
D>N^{\beta-\epsilon},\qquad \beta=\frac{9317864}{3414235}.
```

Work in the [polynomial normalization](../fixed-height/README.md), before coloring, with mixed triples reordered so the discarded label comes first. Every hit in this region is central. Make the [individual displacement reduction](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds) at all three pairs. In particular at the first pair, write

```math
u=\frac{\gcd(x,y)}{\gcd(x,y,z)},\qquad R=H(x,y)/N.
```

The positive displacement satisfies

```math
1\le n=|k|f\le2R,\qquad f=|c|/u,\qquad
k\in\mathbb Z\setminus\{0\},
```

where $`c`$ is the opposite coefficient in the chosen shortest relation and $`u\mid c`$. Delete hits with displacement below the corresponding $`R N^{-\xi}`$ at any pair, with $`\xi\to0`$ sufficiently slowly to absorb the subpower loss at the third pair. This costs $`o(N^2)`$ weight and gives the hypotheses of Theorem 1. On large families with limiting exponents $`\mu=[D]`$ and $`\alpha=[h]`$ we have

```math
[u]=0,\qquad [f]=\alpha,\qquad [|k|]=\mu-1-\alpha.
```

By the [coefficient estimate](sliding.md),

```math
\beta-\epsilon\le\mu\le\beta,\qquad
0\le1-\alpha\le7.745(\beta-\mu).
```

Apply the [prime and cofactor estimates](../height-frontier/frontier.md#1-varying-the-number-of-rows) to $`|c|=p s_c`$ with $`p`$ prime. If all cofactor exponents are positive, then $`[s_c]\le(2\alpha+1-\mu)/2`$ and $`[p]\ge(\mu-1)/2`$. Otherwise $`[s_c]\le1-\alpha`$ and $`[p]\ge2\alpha-1`$. Thus in both cases $`[s_c]<0.1356`$ and $`[p]>0.8644`$. The prime $`p`$ survives division by $`u`$. Also

```math
0.7289<\beta-\epsilon-2\le\mu-1-\alpha
  \le\beta-2+6.745\epsilon<0.730.
```

It follows that after a further deletion of $`o(N^2)`$ weight we may assume $`2R\le N^2`$ and

```math
\begin{aligned}
  \log_N f&\in I=[1-7.747\epsilon,\,1+0.003\epsilon],\\
  p\mid f,\quad p&\ge N^{p_0},\quad f/p\le N^{H_0},\qquad
    N^\lambda\le n/f\le N^{R_0},\\
  p_0&=0.8644,\quad H_0=0.1356,\quad
    \lambda=0.7289,\quad R_0=0.730.
\end{aligned}\tag{1}
```

Indeed a fixed positive weight fraction violating any test would give a large family on a subsequence, contradicting the strict margins above. The bound on $`2R`$ uses $`H\le D`$ and $`\beta<3`$.

## 2. Repeated visits to the minimum

For $`1\le X\le N^2`$ we bound the number of positive integers $`n\le X`$ allowing a factorization as in (1) by $`(T(\epsilon)+o(1))X`$ uniformly in $`X`$. Write

```math
w=7.75\epsilon,\quad a=\log 2,\quad b=1/(2a),\quad
K\ge1,\quad r=H_0 2^{-K},\quad y=w/r
```

with $`K`$ a fixed integer. Use the [divisor estimate through formula (5)](../height-frontier/divisors.md#2-removing-two-primes-and-grouping-the-rest) with the parameters in (1). Its harmonic sum over the part supported on primes above $`N^{H_0}`$ now costs at most

```math
1+\log 2+0.57(R_0/H_0-2)+o(1)<3.623
```

eventually since $`R_0/H_0>3`$. In that argument the distinguished prime $`p`$ is above $`N^{H_0}`$ and all prime factors of $`f/p`$ are at most $`N^{H_0}`$. The reciprocal sum over $`p`$ uses the lower cutoff $`p_0`$ and interval length $`w`$. The smooth contribution is at most $`r/\lambda+o(1)`$.

For independent Poisson counts $`a_i`$ of mean one put

```math
V_j=j-\sum_{i=1}^j a_i,\qquad
  -D_*=\min_{0\le j\le K} V_j,\qquad
J=\min\{j:V_j=-D_*\},\qquad Z=a^{D_*}b^{V_K+D_*}.
```

Formula (5) therefore allows the bound

```math
T(\epsilon)\le
  \frac r\lambda+
  \frac{3.623\cdot1.782\,H_0^2}{\lambda p_0}
  \left(\frac{ea}2\right)^K
\mathbb E\left[ Z\left((1+y)2^{-J}
  +b\sum_{i=1}^J2^{i-J}a_i\right)\right].\tag{2}
```

We may take the infimum over fixed $`K`$ since these estimates bound the limit superior.

Let $`j_1<\cdots<j_s`$ be all visits to the minimum, including time zero when applicable, and put $`j_0=0`$. To compute the term with $`a_i`$ apply the Poisson identity

```math
\mathbb E[a_i F(\mathbf a)]=\mathbb E[F(\mathbf a+\mathbf e_i)].
```

Inserting one count at $`i`$ lowers the walk by one from that time onwards. The new first minimum occurs at a time at least $`i`$ exactly when some original visit to the minimum lies at or after $`i`$. Indeed if no such visit occurs, all later values had been at least one above the minimum. If such a visit exists, the first of them becomes the new first minimum. The new $`Z`$ is then $`a`$ times its original value, since $`D_*`$ increases by one and $`V_K`$ decreases by one.

For $`j_{h-1}<i\le j_h`$ this gives the factor $`ab\,2^{i-j_h}=2^{i-j_h-1}`$. Its sum over this interval is $`1-2^{j_{h-1}-j_h}`$, also correct when $`j_1=0`$ and the first interval is empty. Hence the expectation in (2) equals

```math
\mathbb E\left[Z\left(
  \sum_{h=1}^s(1+y2^{-j_h})-
  \sum_{h=2}^s2^{j_{h-1}-j_h}(1+y2^{-j_{h-1}})\right)\right].\tag{3}
```

For the walk quantities $`A_j,B_j,C_K,U_K`$ in the [finite formulas](../height-frontier/divisors.md#3-a-walk-estimate-and-finite-formulas), set

```math
W_n(y)=C_n+yU_n=\sum_{i=0}^n A_i B_{n-i}(1+y2^{-i}).
```

The first sum in (3), weighted by $`Z`$, has expectation $`W_K(y)`$ by reversing the increments before each visit. For two consecutive visits at $`i,i+d`$, the middle walk is strictly positive at all interior times and ends at zero relative to its start. Let $`q_d`$ be the probability of this event over $`d`$ steps. The weighted expectation of that pair's indicator is

```math
A_i q_d B_{K-i-d}.
```

Indeed the prefix ends at its minimum and the suffix stays nonnegative relative to the common minimum. These three conditions on disjoint sets of increments characterize the specified consecutive visits, with earlier and later visits allowed. The two factors in $`Z`$ depend respectively on the prefix and suffix on this event.

Consequently (3) equals

```math
W_K(y)-\sum_{d=1}^K 2^{-d}q_d W_{K-d}(y).\tag{4}
```

The parameter $`y`$ stays fixed throughout. For an upper bound we keep only the first three subtractions. Directly

```math
q_1=e^{-1},\qquad q_2=e^{-2}/2,\qquad q_3=2e^{-3}/3.
```

The corresponding count sequences are $`(1)`$, $`(0,2)`$, and either $`(0,0,3)`$ or $`(0,1,2)`$.

With the [finite recurrences](../height-frontier/divisors.md#3-a-walk-estimate-and-finite-formulas) for $`A_i,B_i`$, substituting in (2) gives the following strict bounds. The [rational calculation](check_score.py) rounds upward in the leading term and downward in the subtractions.

| $`\epsilon`$ | $`K`$ | Upper bound on $`32T(\epsilon)`$ |
|---:|---:|---:|
| $`2^{-52}`$ | 46 | $`0.09708`$ |
| $`2^{-60}`$ | 54 | $`0.05139`$ |
| $`2^{-77}`$ | 71 | $`0.01400`$ |

## 3. Uniform estimate

Write $`\theta=1-(1+\log a)/a`$, so $`ea/2=2^{-\theta}`$. We prove

```math
T(\epsilon)\le51\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}.
```

For $`13\le x=\log_2(1/\epsilon)\le20`$ take $`K=10`$. Use $`W_{10}(y)`$ alone in (2), with $`y`$ evaluated at $`\epsilon=2^{-13}`$ by monotonicity. This gives $`T(\epsilon)<0.251`$. Multiplication by $`(xa)^{3/2}2^{x\theta}`$ gives less than $`45`$.

For $`x\ge20`$ choose $`K=\lceil\log_2(H_0/(8\epsilon))\rceil`$, so $`K\ge10`$ and $`v=r/(8\epsilon)\in[1/2,1]`$. The [uniform walk estimates](../height-frontier/divisors.md#4-uniform-estimate) give an upper bound for (3) of

```math
C_K+y\mathbb E[Z2^{-J}]\le
  (192+32y)/(K+2)^{3/2}.
```

Here the first inequality uses (3) with only the first visit retained in its $`y`$ term and all subtractions independent of $`y`$ dropped. Multiply (2) by $`(xa)^{3/2}2^{x\theta}`$. The smooth term is below $`0.01`$ since $`8(xa)^{3/2}2^{-(1-\theta)x}/\lambda`$ decreases for $`x\ge20`$. Also

```math
\frac{x}{K+2}\le\frac{x}{x-4-\log_2 v}\le\frac{20}{16-\log_2 v},
```

using $`H_0>1/8`$. Since $`v^\theta\le1`$, the other term is at most

```math
\frac{3.623\cdot1.782\,H_0^{2-\theta}a^{3/2}8^\theta}{\lambda p_0}
  \left(192+\frac{32\cdot7.75}{8v}\right)
  \left(\frac{20}{16-\log_2 v}\right)^{3/2}.
```

This is log-convex in $`\log v`$. At $`v=1/2,1`$ it is below $`50.98`$ using $`\theta<0.087`$, $`H_0^{2-\theta}<0.0221`$, $`a^{3/2}<0.578`$ and $`8^\theta<1.2`$. This proves the uniform estimate.

## 4. From the displacement count to pairs and triples

At the first pair, each displacement $`n`$ costs at most $`1/(2R)`$ in normalized weight. Use the count with $`X=2R`$ and sum over at most $`N^2`$ pairs. This proves the raw tail estimate of Theorem 2.

For the explicit constants follow the [three-time application](../turnover/endpoint.md). After the polynomial normalization, pairs of height at most $`LN`$ have count $`o_L(N^2)`$ for every fixed $`L`$ by the [low-height deletion](../triple-heights/central.md#2-the-capped-mixed-term). Thus the [three-time surplus](../turnover/three-times.md) applies. Retain the expected score after its baseline and the [other deletions](../height-frontier/endpoint.md#3-keeping-track-of-the-absolute-score), before coloring. This score is at least

```math
\frac{13}{124}-\frac{32}{2^{20}}-o(1).
```

The weights are obtained by multiplying by $`N^2/96`$. Our further individual-hit deletions cost $`o(1)`$ score. In the remaining upper tail each first pair has pointwise score at most eight over completions and requires distinct centers. The displacement overlap is nonincreasing with total at most $`4/N^2`$. The bound in §2 applies to every prefix. Thus [partial summation](../height-frontier/endpoint.md#2-the-two-ways-of-charging-a-pair) bounds the total score lost by $`32T(\epsilon)+o(1)`$.

Put

```math
\Lambda=\frac{13}{124}-\frac{32}{2^{20}}-32T(\epsilon).
```

Each first pair accounts for at most $`32/N^2`$ expected score. The [two projections](../turnover/endpoint.md#2-the-two-projections) now give the conclusions of Theorem 2 whenever

```math
0<\delta_{\mathrm{pair}}<\frac{\Lambda}{32},\qquad
0<\delta_{\mathrm{weight}}<\frac{\Lambda}{96\cdot27\cdot2}.
```

Indeed the pair count uses the score before coloring, and the weighted triple conclusion uses the coloring and simultaneous restrictions, which retain factors $`1/27`$ and $`1/2`$. All three rows of the theorem satisfy these strict inequalities by the table in §2. The heights and relations are preserved on returning to the original speeds.
