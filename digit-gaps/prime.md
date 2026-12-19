# One prime at a time, with all valuations

[Statement and proof index](README.md)

Use the notation and assumptions of [the erasure lemma](erasing.md). In addition suppose that

```math
\#\{(v,w)\in B^2:H(v,w)\le RN\}=o(N^2)
  \quad\text{for every fixed }R>0,\qquad
H(v,w)=\max(v,w)/\gcd(v,w).
\tag{3}
```

Take a fixed prime $`p`$. Write $`v=p^e u`$ with $`p\nmid u`$, allowing $`e`$ to depend on the label and $`N`$.

## 1. Modify the numerator test

The center $`m/v`$ is elected when no $`w\in A\cup B`$ with $`w<v`$ satisfies $`v/\gcd(v,w)\mid m`$. In the modified rule ignore each smaller $`w`$ for which $`p\mid v/\gcd(v,w)`$. The new indicator of acceptance depends only on $`v`$ and $`\gcd(m,u)`$, so is unaffected by multiplication of $`m`$ by $`p`$, or by addition of a multiple of $`u`$. A change of acceptance requires $`p\mid v`$ and $`p\mid m`$, hence costs at most $`1/p`$ in the fraction of numerators.

Use $`\chi_{v,r}`$ for the original elected indicator at radius $`r/N`$ and $`\widetilde\chi_{v,r}`$ for this modified test, with $`r>0`$ fixed and $`N>2r`$. Use $`\chi_v,\widetilde\chi_v`$ at $`r=1`$. Thus

```math
0\le\int(\widetilde\chi_{v,r}-\chi_{v,r})\le 2r/(Np).
\tag{4}
```

The modified counts need not be counts of distinct centers.

## 2. Comparing one digit with its average

Define the label-dependent average

```math
P_v f(t)=\frac1p\sum_{j=0}^{p-1}
f(t+j/p^{e+1}).
```

It satisfies

```math
P_v\widetilde\chi_v(t)=p^{-1}\widetilde\chi_{v,p}(pt).
\tag{5}
```

Indeed a shifted hit with numerator $`m`$ corresponds to $`|pvt-k|\le p/N`$ with $`k=pm-ju`$. This preserves the gcd with $`u`$. Given $`k`$, precisely one $`j`$ in the sum makes $`k+ju`$ divisible by $`p`$. The same identity holds with the shifts negated.

For any sublist $`T\subseteq B`$, keeping the original election,

```math
\left\|\sum_{v\in T}P_v\widetilde\chi_v-\mu_T\right\|_1
  \le \sqrt{2/p}+2/p+o(1)
\tag{6}
```

uniformly for fixed $`p`$. In fact the original count $`Y=\sum_{v\in T}\chi_{v,p}`$ has mean $`p\mu_T`$ and variance $`p\mu_T+o(1)`$ by [the marked pair estimate (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). Apply that estimate to $`T`$ or set the weights to zero off $`T`$. Its hypothesis follows from (3). The kernel for the two intervals of half-widths $`p/(Nv)`$ and $`p/(Nw)`$ is their overlap under translation. It is even, nonincreasing at nonnegative shifts, of total integral $`4p^2/(N^2vw)`$. On dividing the widths by the larger base width $`2/(N\min(v,w))`$ and the kernel by the smaller base width, the support, sup norm and variation are all bounded in terms of $`p`$. Thus the two signs of displacement in the estimate give $`\mathbb E Y(Y-1)=p^2\mu_T^2+o(1)`$, since distinct elected centers exclude zero displacement. Now use (5), replace the modified count by the original one at cost at most $`2/p`$ by (4), and apply Cauchy–Schwarz to $`Y/p`$.

## 3. Many individual labels

Let

```math
d_{v,p}=\frac N2\int g(t)
  \left(\widetilde\chi_v(t)-P_v\widetilde\chi_v(t)\right)\,dt,
  \qquad v\in S.
```

Then (4) and (6), applied separately to the labels on which $`d_{v,p}-d_v`$ has each sign, imply

```math
\frac1N\sum_{v\in S}|d_{v,p}-d_v|
  \le\sqrt{2/p}+4/p+o(1).
\tag{7}
```

The choice of $`g`$ is fixed here, and it suffices for this bound that $`0\le g\le1`$.

Choose any two distinct sufficiently large fixed primes, depending in size only on $`c`$. For large $`N`$, at least $`cN/8`$ labels $`v\in S`$ satisfy all of

```math
d_v\ge c/4,\qquad
d_{v,p}\ge c/8\quad\text{for each of the two primes}.
\tag{8}
```

Indeed by (7) one may make the number of exceptions with discrepancy exceeding $`c/8`$ below $`cN/16`$ for each prime. We may also require $`2/p\le c/16`$. At most $`N^{1/2}`$ of the labels have $`v\le N^{1/2}`$. For each remaining label satisfying (8) we may choose a prime of the two for which

```math
p^e\le\sqrt v,\qquad u\ge\sqrt v,
```

since the two prime powers have product at most $`v`$. Keeping a most frequent choice gives one fixed prime of the two for at least $`cN/32`$ labels at each sufficiently large $`N`$. The choice can depend on $`N`$. No bound on $`\max B`$ was used.
