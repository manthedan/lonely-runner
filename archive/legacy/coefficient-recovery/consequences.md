# Simultaneous bounds for specified divisors

[Main results and proof index](README.md)

Use the [coefficient theorem](README.md#1-the-weighted-setting) with $`\mu>2`$.

## 1. Every proper omission

Let $`d\mid |c|`$ with $`\rho=\alpha-[d]>0`$, and suppose a divisor $`F\mid |b|`$ is specified by $`x,y,d`$. Then

```math
[F]\le \alpha-(\mu-2). \tag{5}
```

Indeed use [the first path crossing](../prime-threshold/paths.md#3-the-interval-missed-by-every-even-path) exactly as in [Pairing](pairing.md#1-preparing-the-two-factors). In the notation there take $`f`$ at least $`[F]`$. If $`e=\alpha-f=0`$, then $`b`$ is specified since the remaining multiplier has subpower size. The coefficient theorem excludes this. Now $`S\ge e>0`$, and the first crossing gives $`\mu\le2+e`$, proving (5). In particular $`\alpha\ge\mu-2`$ on every large family, by taking $`d=F=1`$.

A prime larger in exponent than $`\alpha-(\mu-2)`$ cannot be specified even after supplying all but one positive-exponent factor of $`|c|`$. The prime need not be specified as a divisor in advance, since one may choose any listed prime factor that occurs on the edge.

## 2. A prediction estimate using all primes below a threshold

Write $`0<\nu\le\mu-2`$, choose $`0<\gamma<\nu`$, and write $`|c|=c_s c_r`$, where $`c_s`$ uses the primes through $`N^\gamma`$ with their full powers. Choose any prime $`p\mid b`$ with $`[p]=\beta>0`$. For every positive integer $`k`$,

```math
\alpha+k(\beta+\gamma)<1+\nu
  \quad\Longrightarrow\quad
[c_r]+\max\left(0,\frac{1-\alpha}{k}-\beta\right)\ge\mu-2. \tag{6}
```

Take a common limiting exponent for $`c_r`$. Indeed, we can assume $`\mu-2\le1`$ by (5). Apply [the prediction estimate](../mixed-paths/prediction.md) to obtain a divisor $`U`$ of $`c_s`$ specified by $`x,z,|b|/p`$ and with $`[c_s/U]`$ bounded by the maximum in (6). Use (5) with the positions interchanged and $`\rho=\beta`$ to obtain (6).

For example if $`[c_r]=0`$, every positive-exponent prime of $`|b|`$ satisfies

```math
\beta\ge\frac{1+\nu-\alpha}{k}-\gamma
  \quad\text{or}\quad
\beta\le\frac{1-\alpha}{k}-(\mu-2).
```

This rules out a collection of intervals for **each** such prime.

## 3. A power saving for prediction lists

Fix $`C,\nu,\kappa>0`$ and assume all labels are at most $`N^C`$, $`\mu\ge2+\nu`$ and $`[d]\le\alpha-\kappa`$. There is $`\xi=\xi(C,\nu,\kappa)>0`$ such that for all sufficiently large indices the following holds. Give every setting $`x,y,d`$ an arbitrary list of at most $`N^\xi`$ integers. Then the edges with $`b`$ on the corresponding list have total weight at most $`N^{2-\xi}`$. This formulation does not require a lower bound on total weight.

If no such constant works, for each $`j`$ take arbitrarily late counterexamples with $`\xi=1/j`$. Keep one sufficiently late index for each $`j`$ with all exponent errors and all losses in (1) at most $`1/j`$ in the exponent. By compactness take limiting exponents of the sizes and speeds. The speed condition persists, since the union of $`[x/M]=0`$ and $`[y/M]=[z/M]=0`$ is closed. The selected edges form a large family with $`[d]\le\alpha-\kappa`$, specifying $`b`$ by lists of subpower size, impossible by the theorem.

The same argument bounds lists of divisors $`F`$ exceeding the threshold in (5) by any fixed exponent gap, allowing $`\xi`$ to depend on that gap. More explicitly, require $`F\mid b`$ and $`F\ge N^{\alpha-(\mu-2)+\kappa'}`$ with $`\kappa'>0`$. A failure of a power saving would allow us to choose one such $`F`$ from the list at each retained edge, then take a further large restriction with a common limiting exponent for $`F`$ contradicting (5).
