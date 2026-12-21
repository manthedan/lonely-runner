# Iterating over earlier intervals

[Statement](README.md) · [Covariance](bins.md)

## 1. Starting the bounds

On both parts of [the rectangle](normal.md#2-the-rectangle),

```math
\mu_i\{a_p=1\}=o(1)
  \quad(p\to\infty,\ p\in\mathcal P). \tag{15}
```

We show this for the part called $`\mathcal Y`$, interchanging the two parts to obtain the other case. Take $`A`$ to consist of all the high labels in $`\mathcal Y`$ at $`p`$. Apply (4) of [Insertion](insert.md#2-recovery-of-the-discrepancy) and the one-prime form of [the covariance estimate](bins.md#3-the-one-prime-estimate). First let $`p\to\infty`$, then $`\epsilon\downarrow0`$. This gives $`\Delta_p(A)=o(1)`$.

For the labels in $`\mathcal X`$ below threshold use (2) and the product bound. For those above threshold the discrepancy is also $`o(1)`$ by [the two-high comparison](../marked-profiles/shifts.md#2-two-high-labels-and-a-unit-after-normalization), with $`p\nmid v'_p`$. The complementary column restriction costs $`O(1/p)`$ by its unmarked intensity. In this use the time shift has denominator $`p^{k_p+1}`$, and both sparse roles are divisible by that power. The [height substitution](../prime-moving/height.md) applies to the conditional moments and the broad interval estimate used there. Thus

```math
\gamma \mu_y(A)\le\Delta(\mathcal X,A)=o(1),
```

which proves (15).

## 2. A power on the earlier mass

Fix $`r\ge3`$ and exclude from $`\mathcal Y`$ a set of arbitrarily small measure as in (5). For all sufficiently large $`p\in\mathcal P`$ and all remaining $`A`$ of high labels at $`p`$,

```math
\Delta_p(A)\ge 3\gamma\mu/4.
```

Indeed (2) and (15) on $`\mathcal X`$ give a loss $`o(1)\mu`$ by the bounded density of discrepancy. Take $`A`$ also satisfying [the earlier bound (11)](bins.md#covariance-when-the-auxiliary-product-changes) for some $`b\le2`$. Combining (5) and (12), fixing $`\epsilon`$ sufficiently small first and allowing constants depending on this choice, gives

```math
\mu\ll \sqrt{\mu}\,(b+p^{-c_r})^{(r-1)/2}+p^{-c_r}.
```

Absorb half the linear term by the elementary product inequality to conclude

```math
\mu\le C_r(b^{r-1}+p^{-c_r}). \tag{16}
```

This is uniform also for very small parts $`A`$.

For a remaining profile put

```math
U_h=\sum_{\substack{p\in\mathcal P\\ h\le t(p)<h+1}}
a_p/p.
```

By (15) and the bounded reciprocal mass, $`\int U_h\,d\mu_y=o(1)`$. Also (16) gives, on this remaining part,

```math
\int 1_{\{U_{h-T_0}\le b\}}\,U_h\,d\mu_y
  \le C'_r(b^{r-1}+\exp(-c_r e^h)). \tag{17}
```

We have used only the high labels at each tested $`p`$ with the indicated earlier bound, a finite profile restriction within the remaining part.

## 3. First failures

Choose $`r`$ so large that there exists $`\beta`$ with

```math
\alpha<\beta<\frac{\log(r-1)}{T_0}.
```

This is possible since $`T_0=\lceil\log r\rceil+5`$. For a large fixed $`L`$ and starting integer $`n`$ use the thresholds

```math
u_h=\exp(-L e^{\beta(h-n)}),\qquad h\ge n.
```

The measure of failure of $`U_h\le u_h`$ anywhere on the first $`T_0`$ integers starting at $`n`$ tends to zero as $`n\to\infty`$ at fixed $`L`$, by the single integrals. At any later first failure we have $`U_{h-T_0}\le u_{h-T_0}`$. Apply (17) and Markov's inequality. Since $`c_r e^h\ge (r-1)L e^{\beta(h-T_0-n)}`$ for all these $`h`$ once $`n`$ is large, the measure of a first failure at $`h`$ is at most

```math
2C'_r \exp\left(-L e^{\beta(h-n)}
((r-1)e^{-\beta T_0}-1)\right).
```

These bounds sum to an arbitrarily small quantity by taking $`L`$ large first. On every profile with no failure the tail in [the claimed series (1)](README.md#1-the-profiles) on $`\mathcal P`$ is bounded by

```math
\sum_{h\ge n}u_h\exp(e^{\alpha(h+1)})<\infty.
```

The set discarded for (5) was arbitrarily small. This contradicts the failure on almost every $`\mathcal Y`$ profile, as required.
