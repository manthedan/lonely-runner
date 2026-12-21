# The trilinear integral on bounded levels

## 1. Statement

Consider three positions $`V_1,V_2,V_3`$ with all the hypotheses of [Assignment §1](assignment.md#1-data) for the pairs $`(1,2),(1,3)`$. In particular (1) there is only needed for these two pairs. Impose also

```math
hM^4\le N^2 H^{-\epsilon}.
```

Take $`\gamma>0`$ sufficiently small as in [Aggregate §1](aggregate.md#1-statement). For $`i=2,3`$ write

```math
Z_{i,p}(t)=\frac1p\sum_{j=0}^{p-1}G_i(t+j/p).
```

This retains frequencies divisible by $`p`$, so $`B_{i,p}=G_i-Z_{i,p}`$ as in [Individual](individual.md#1-statement), even if a label itself is divisible by $`p`$. Put

```math
\mathcal K(t)=\sum_{P\le p\le2P}
\alpha_p D_{1,p}(t)
\big(G_2(t)G_3(t)-Z_{2,p}(t)Z_{3,p}(t)\big).
```

Since $`D_{1,p}`$ has only frequencies divisible by $`p`$, integrating the two cross terms $`Z_{2,p}B_{3,p}, B_{2,p}Z_{3,p}`$ against it gives zero. Hence

```math
\int\mathcal K(t)\,dt=
  \sum_p\alpha_p\int D_{1,p}(t) B_{2,p}(t) B_{3,p}(t)\,dt. \tag{1}
```

**Theorem 5.** For some fixed $`\eta>0`$, writing $`\mathcal L`$ for the set of angles at which

```math
|G_2|,\ |G_3|,\ |D_{1,p}|,\ |Z_{2,p}|,\ |Z_{3,p}|
  \le H^\eta\quad\text{for every }p,
```

we have

```math
\int_{\mathcal L}|\mathcal K|
  \ll H^{-\eta} M/N. \tag{2}
```

This concerns the expression on the **left** of (1). Passing from one side to the other there uses the full circle. Large values outside $`\mathcal L`$ are not estimated by (2).

## 2. Large individual terms

Omit $`t`$ and write $`D_p=D_{1,p}`$, $`A=\sum_p\alpha_p D_p`$. We use the bounds

```math
\int\left(|A|^2+\sum_p |D_p|^2
  +\sum_{i=2,3}\left(|G_i|^2+\sum_p|Z_{i,p}|^2\right)\right)
  \lesssim M/N. \tag{3}
```

Indeed each nonzero frequency $`m v`$ appears with subpower multiplicity, and has only subpower many primes dividing it. Use Parseval and divisor counting.

Call a term high if $`|D_p|\ge H^{-\zeta}`$ for $`0<\zeta<\min(\gamma/8,\delta_1/4)`$ fixed, where $`\delta_1`$ is the smaller of the savings in [Theorem 3](individual.md#1-statement) for the two pairs. Let $`\eta`$ be sufficiently small, first taking $`\eta<\delta_1/20`$. In this proof a negligible cost means $`O(H^{-2\eta} M/N)`$.

For $`i=2,3`$ the integral on $`\mathcal L`$ of

```math
H^\eta \sum_{p\ {\mathrm{high}}}|D_p B_{i,p}|
```

is negligible. Indeed where $`|B_{i,p}|\ge H^{-\delta_1}`$ use Theorem 3 and the pointwise cost $`2H^{3\eta}`$ per summand. Else use

```math
\sum_{p\ {\mathrm{high}}}|D_p|\le H^\zeta\sum_p|D_p|^2
```

and (3). In particular all high terms of $`\mathcal K`$ have negligible total cost on $`\mathcal L`$, by expanding the product difference as $`B_{2,p}G_3+Z_{2,p}B_{3,p}`$.

## 3. The remaining products

Let $`S`$ be the sum of the other terms in $`A`$, as in [Theorem 4](aggregate.md#1-statement). For those primes the product involving $`Z_{2,p}Z_{3,p}`$ in $`\mathcal K`$ costs $`\lesssim H^{-\zeta} M/N`$ on integration by (3). It remains to bound the integral of $`|S G_2 G_3|`$ on $`\mathcal L`$.

Let $`\beta>0`$ be half the savings exponent of Theorem 4. Except on a set $`E`$ of measure $`\le H^{-\beta} M/N`$, we have $`|S|< H^{-\beta}`$ or $`|G_2|<H^{-\beta}`$. In the first case the cost is $`\lesssim H^{-\beta}M/N`$ by (3). In the second case use

```math
|S|\le |A|+\sum_{p\ {\mathrm{high}}}|D_p|.
```

The term $`|A G_2 G_3|`$ costs $`\lesssim H^{-\beta} M/N`$ by (3). In the high terms replace $`G_3`$ by $`Z_{3,p}`$ at negligible cost by §2, then use $`|G_2|< H^{-\beta}`$ and (3) with Cauchy on $`D_p,Z_{3,p}`$. This gives the same bound up to the negligible cost.

On $`E\cap\mathcal L`$ use the same estimate for $`|S|`$. The term with $`|A|`$ now costs $`\lesssim H^{2\eta-\beta/2} M/N`$ by (3) and the measure bound. In the high terms we may again replace $`G_2 G_3`$ by $`Z_{2,p}Z_{3,p}`$ by §2. Choose

```math
0<a<\min(\beta/4,\zeta).
```

The terms with $`|D_p|<H^{-a}`$ cost $`\lesssim H^{-a} M/N`$ using (3). The remaining terms cost $`O(H^{3\eta-c} M/N)`$ by [Aggregate §6](aggregate.md#6-large-individual-terms-on-a-small-set) with this $`a,\beta`$ and the pointwise bound on $`\mathcal L`$. Take $`\eta`$ also smaller than $`\min(\zeta,\beta,a,c)/20`$. This proves (2).
