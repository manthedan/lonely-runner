# Dilation restores primitivity

[Main results and proof index](README.md)

## 1. The map on a large class

Continue with the notation from [Projection](projection.md). For the chosen prime $`p`$, count all ordered pairs of different assigned centers in classes with at least $`L`$ assigned centers, requiring the same class $`j`$ on both. Call this number $`U_p`$. We bound it by a count using the original reduced rows with all radii multiplied by $`2P`$.

At a class of level $`j`$ use a uniform unit $`r\bmod p^j`$, taking $`r=0`$ for $`j=0`$. Send the time and each assigned center to

```math
t'=pt+r/p^j,\qquad z'=pz+r/p^j,
```

subtracting a common integer as needed. A center $`n/q`$ from that class goes to a fraction of denominator **exactly** $`q`$. Indeed the numerator before translating by an integer becomes $`pn+r(q/p^j)`$. It is a unit at $`p`$ if $`j>0`$ and is coprime to the rest of $`q`$ by construction. The distance to time increases by a factor $`p`$. All centers in the class remain distinct as real lifts.

For each target pair its displacement $`D`$ at the target denominators in (2) is divisible by $`p`$, being $`p`$ times the analogous integer at the two original row denominators before reducing. Also $`j`$ is read from either target denominator. The change of time preserves probability for fixed $`r`$. At a given $`t'`$, use independent $`r`$ as above and $`k`$ uniform modulo $`p`$ in the inverse

```math
t=(t'-r/p^j+k)/p.
```

For a specified first center $`a/q`$ at the target we need the old center $`(a/q-r/p^j+k)/p`$ to have denominator dividing $`q`$. This forces

```math
a-r(q/p^j)+kq\equiv0\bmod p.
```

It fixes $`r\bmod p`$ for $`j>0`$, and $`k`$ otherwise. At most one source pair is possible for each fixed $`r,k`$. Thus inverse mass is at most $`1/(p-1)`$. All statements use common time and center lifts, so these counts also apply to rows wider than a period.

## 2. The tail

Let $`X^*`$ denote the reduced-row count with radii enlarged by $`2P`$, of mean $`L/16`$. Sum the preceding bound over primes in $`[P,2P]`$, using only images from classes with at least $`L`$ centers. It gives

```math
\sum_p\mathbb E U_p\le \frac2P
\mathbb E\left[1_{\{X^*\ge L\}}
  \sum_{\mathrm{ordered\ distinct\ terms}}\omega_P(D)\right].
```

By (8) we have $`\mathbb E[(X^*)^2 1_{\{X^*\ge L\}}]\ll_\delta L^{1+\delta}`$. Theorem 2 with integer $`j\ge1/\delta`$ gives $`O_\delta(L^2)`$ for the expected sum of $`\omega_P(D)^j`$ on the target pairs.

Apply Hölder on time and pairs, and use the prime number theorem to average the preceding estimate. Then

```math
\frac{1}{\#\{p\}}\sum_p\mathbb E U_p
  \ll_\delta \frac{\log P}{P^2} L^{1+2\delta}
  \ll_\delta B_M M^2 L^{-1+3\delta}. \tag{12}
```

Indeed $`\log P\ll_\delta B_M L^\delta`$.

At each prime, if $`X\ge K`$ but $`Z<K/2`$, at least $`K/2`$ assigned centers lie in classes with at least $`L`$ centers, since $`Y\ge X`$. Hence $`U_p\ge K(L-1)/2`$. Average and apply (11) and (12) to get

```math
\Pr(X\ge K)\ll_\delta B_M M^2 K^{-3+5\delta}.
```

Sum over bands $`[2^iK,2^{i+1}K)`$ for $`i\ge0`$ to prove (1).
