# Explicit constants at the new endpoint

[Main results and proof index](README.md)

We apply [the nine-row bound](nine.md) to the raw weights of [the triple-height theorem](../triple-heights/central.md). The proof uses the displacement count and absolute score calculation of [the earlier frontier](../height-frontier/README.md). We give the changed parameters and numerical bounds.

## 1. The displacement interval

Take $`0<\epsilon\le2^{-13}`$ fixed and restrict attention to

```math
D>N^{\beta-\epsilon},\qquad \beta=\frac{78718438967}{28679389425}.
```

Work in the [polynomial normalization](../fixed-height/README.md), before random coloring, with mixed triples reordered so the discarded label is first. All hits in the indicated region are central. Use [the individual displacement reduction](../prime-cells/raw.md#1-from-individual-hits-to-the-opposite-divisor-bounds) at the three pairs. In particular put

```math
u=\frac{\gcd(x,y)}{\gcd(x,y,z)},\qquad R=H(x,y)/N.
```

At the first pair the absolute displacement satisfies

```math
1\le n=|k|f\le2R,\qquad f=|c|/u,\qquad k\in\mathbb Z\setminus\{0\}.
```

Here $`c`$ is the opposite coefficient in the chosen shortest relation and $`u\mid c`$. At each of the three pairs delete individual hits with displacement below the corresponding $`RN^{-\xi}`$ with $`\xi\to0`$ slowly enough to absorb the subpower loss in the third pair load. This costs $`o(N^2)`$ weight and the remaining triples satisfy the hypotheses of Theorem 1. In particular, on large families with exponents $`\mu=[D]`$ and $`\alpha=[h]`$, we have

```math
[u]=0,\qquad [f]=\alpha,\qquad [|k|]=\mu-1-\alpha.
```

By [the coefficient estimate](nine.md#4-a-linear-bound-near-the-endpoint),

```math
\beta-\epsilon\le\mu\le\beta,\qquad 0\le1-\alpha\le1.836(\beta-\mu).
```

Use the [prime and cofactor bounds](../height-frontier/frontier.md#1-varying-the-number-of-rows) for $`|c|=p s_c`$ with $`p`$ prime. If all cofactor exponents are positive, $`[s_c]\le(2\alpha+1-\mu)/2`$ and $`[p]\ge(\mu-1)/2`$. Otherwise $`[s_c]\le1-\alpha`$ and $`[p]\ge2\alpha-1`$. In both cases $`[p]>0.872`$ and $`[s_c]<0.128`$. Thus $`p`$ survives division by $`u`$. Moreover

```math
0.744<\beta-\epsilon-2\le\mu-1-\alpha
  \le\beta-2+0.836\epsilon<0.745.
```

It follows that after a further deletion of $`o(N^2)`$ weight we have $`2R\le N^2`$ and the following conditions on every remaining hit,

```math
\begin{aligned}
  \log_N f&\in I=[1-1.838\epsilon,\,1+0.002\epsilon],\\
  p\mid f,\quad p&\ge N^{p_0},\quad f/p\le N^{H_0},\qquad
    N^\lambda\le n/f\le N^{R_0},\\
  p_0&=0.872,\quad H_0=0.128,\quad
    \lambda=0.744,\quad R_0=0.745.
\end{aligned}\tag{1}
```

Indeed a fixed positive weight fraction violating any of the tests would give a large family on a subsequence and hence contradict a strict exponent margin above.

## 2. Counting integers with (1)

For any $`1\le X\le N^2`$, the number of positive integers $`n\le X`$ allowing (1) is at most $`(T'(\epsilon)+o(1))X`$ uniformly in $`X`$, where for every fixed positive integer $`K`$ and $`r=H_0 2^{-K}`$ one can take

```math
T'(\epsilon)\le
  \frac{r}{\lambda}+
  \frac{3.88\cdot1.782\,H_0^2}{\lambda p_0}
  \left(\frac{e\log 2}{2}\right)^K
  \left(C_K+\frac{1.84\epsilon}{r}E_K\right). \tag{2}
```

Here $`C_K,E_K`$ are the walk quantities from [the divisor estimate, §3](../height-frontier/divisors.md#3-a-walk-estimate-and-finite-formulas). We may use the infimum of the right side for $`T'`$, since this bounds the limit superior for every fixed $`K`$.

To check (2), repeat [the divisor proof](../height-frontier/divisors.md) with the parameters in (1). The harmonic sum over the part above $`N^{H_0}`$ costs at most

```math
1+\log 2+0.57(R_0/H_0-2)+o(1)<3.88.
```

Here $`R_0/H_0>3`$, as required for the bound in §1 of that proof. Removing a prime $`q>N^r`$ of $`n/f`$ leaves the primes in $`(N^r,N^{H_0}]`$ to be grouped in $`K`$ bins. Since $`p_0>H_0`$ and repeated primes above $`N^r`$ have already been deleted, neither removed prime $`p,q`$ occurs among the remaining factors. The prime reciprocal estimate for $`p`$ uses the lower cutoff $`p_0`$ and the interval length $`1.84\epsilon`$. The smooth term costs $`r/\lambda+o(1)`$ and the bin calculation and Poisson walk are unchanged. This gives (2).

For the uniform bound set $`a=\log 2`$, $`\theta=1-(1+\log a)/a`$, $`K=\lceil\log_2(H_0/\epsilon)\rceil\ge10`$ and $`v=r/\epsilon\in[1/2,1]`$. Use [the uniform walk estimates](../height-frontier/divisors.md#4-uniform-estimate)

```math
C_K\le192/(K+2)^{3/2},\qquad E_K\le32/(K+2)^{3/2}.
```

Multiplying (2) by $`(\log(1/\epsilon))^{3/2}\epsilon^{-\theta}`$ gives a smooth term below $`0.01`$ and a remaining term at most

```math
\frac{3.88\cdot1.782\,H_0^{2-\theta}a^{3/2}}{\lambda p_0}
  \left(192+\frac{32\cdot1.84}{v}\right)
  \left(\frac{13}{12-\log_2 v}\right)^{3/2}.
```

Indeed $`v^\theta\le1`$. For $`x=\log_2(1/\epsilon)\ge13`$ we have $`K=x+\log_2(H_0/v)`$ and $`H_0>1/8`$, so

```math
\frac{x}{K+2}\le\frac{x}{x-1-\log_2 v}
  \le\frac{13}{12-\log_2 v},
```

since $`1+\log_2 v\ge0`$. The upper bound for the remaining term is log-convex in $`\log v`$. At $`v=1/2,1`$ it is below $`37.9`$ using $`H_0^{2-\theta}<0.0196`$, $`a^{3/2}<0.578`$ and $`\log_2 H_0>-3`$. This proves

```math
T'(\epsilon)\le 38\,\frac{\epsilon^\theta}{(\log(1/\epsilon))^{3/2}}.
```

For two specific choices use (2) directly, bounding $`E_K`$ by $`U_K`$ via [the finite recurrences (7)](../height-frontier/divisors.md#3-a-walk-estimate-and-finite-formulas). The [rational calculation](check_nine_constants.py) gives

```math
\begin{aligned}
  K=73:\quad 32T'(2^{-77})&<0.01412,\\
  K=79:\quad 32T'(2^{-83})&<0.00905.
\end{aligned}
```

## 3. Converting the count to weight and score

At the first pair each possible $`n`$ costs at most $`1/(2R)`$ in normalized weight. Apply the count with $`X=2R`$ and sum over at most $`N^2`$ ordered pairs. This proves the tail estimate for the original weights in Theorem 2.

For explicit absolute constants use [the score normalization](../height-frontier/endpoint.md#3-keeping-track-of-the-absolute-score) before coloring. It gives expected score at least $`9461/640000-32/2^{20}-o(1)`$ and weights obtained by multiplying by $`N^2/96`$. The deletions of $`o(N^2)`$ weight cost $`o(1)`$ score. The same central-hit properties apply. For the remaining upper tail, the total score over completions of a fixed first pair is pointwise at most eight and requires distinct centers. Its displacement overlap is nonincreasing with total at most $`4/N^2`$. Since the count in §2 works for every prefix, [partial summation](../height-frontier/endpoint.md#2-the-two-ways-of-charging-a-pair) bounds the total score lost by $`32T'(\epsilon)+o(1)`$.

Now [the simultaneous restrictions and coloring](../height-frontier/endpoint.md#4-simultaneous-conclusions) give every positive weight constant strictly below

```math
\frac{9461/640000-32/2^{20}-32T'(\epsilon)}{96\cdot27\cdot2}.
```

The two numerical bounds give respectively $`10^{-7}`$ and $`10^{-6}`$. The projection to ordered pairs and restoration of the common scale in the original list are as in [the triple-height theorem](../triple-heights/README.md#2-proof).
