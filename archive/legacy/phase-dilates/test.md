# A finite phase test

[Results](README.md) · [Growth](growth.md)

## 1. Many close frequencies

For a finite set $`B\subset\mathbb R`$, write $`kB`$ for its $`k`$-fold sumset. Write $`e(s)=\exp(2\pi i s)`$. Let $`\sigma`$ be any probability on $`B`$ and $`Z`$ any set of real numbers. Assume that for each $`z\in Z`$ the total variation distance between $`\sigma`$ and its translate by $`z`$ is at most $`\Delta/4`$, where $`0<\Delta<1/2`$. Take positive integers $`k,U`$ with

```math
|kB|\le U,\qquad 4^k\ge 2U.
```

**Lemma 3.** In any list of $`R`$ real frequencies $`\theta_j`$ there is a set $`S`$ of at least $`R/(2U)`$ indices such that for each $`z\in Z`$ the phases $`\theta_j z\bmod1`$ for $`j\in S`$ lie in an arc of length $`\Delta`$.

Indeed for $`F(s)=\int e(sx)\,d\sigma(x)`$ we have

```math
4\|sz\| |F(s)|\le |1-e(sz)| |F(s)| \le \Delta/2,
```

where $`\|\cdot\|`$ denotes distance to the nearest integer. At $`|F(s)|>1/2`$ this gives $`\|sz\|<\Delta/4`$ for every $`z`$.

Let $`p`$ be the law of a sum of $`k`$ independent samples from $`\sigma`$. With all index pairs included,

```math
\begin{aligned}
  R^{-2}\sum_{i,j}|F(\theta_j-\theta_i)|^{2k}
  &=\sum_{b,b'}p(b)p(b')\left|R^{-1}\sum_j e(\theta_j(b-b'))\right|^2\\
  &\ge\sum_b p(b)^2\ge 1/U.
\end{aligned}
```

Terms with $`|F|\le1/2`$ contribute at most $`1/(2U)`$. Fix an $`i`$ having at least $`R/(2U)`$ favorable partners. For each $`z`$ take an arc centered at $`\theta_i z`$. This proves the lemma.

## 2. A progression including its shift

Write $`P=\{\sum_{i=1}^r a_i v_i: a_i\in\mathbb Z,\ |a_i|\le L_i\}`$, with positive integral $`L_i`$ and arbitrary real steps $`v_i`$. We allow $`r=0`$. For $`Z=b+P`$ use

```math
M=\lceil 4(r+1)/\Delta\rceil,\qquad
B=\{a b:|a|\le M,\ a\in\mathbb Z\}+MP.
```

Take independent uniform integer coefficients in the enlarged box, with half-lengths $`M`$ on the shift and $`M L_i`$ on the other steps. Use their image law for $`\sigma`$. Translation by a fixed representation of an element of $`Z`$ changes the coefficient law in total variation by at most

```math
\frac1{2M+1}+\sum_{i=1}^r\frac{L_i}{2M L_i+1}\le\frac{r+1}{2M}\le\Delta/4.
```

The image cannot increase this distance. Thus in Lemma 3 we can use

```math
U=(2kM+1)|(kM)P|. \tag{4}
```

Only the number of distinct elements of the enlarged progression enters (4). A properness assumption even at the original scale is unnecessary. In particular the argument allows high rank when enlargement creates many coincidences.
