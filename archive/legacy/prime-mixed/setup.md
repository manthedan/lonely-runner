# Equal valuations at most primes

[Theorem](README.md) · [Change of time](transfer.md)

## 1. The mixed count and the residual

First take fixed bounded intervals $`I_1,I_2,J`$ and bit selections, with arbitrary endpoint conventions. Suppose (1) fails, and write $`\Delta`$ for the left side minus the right side. Use the tests in one layer, with just its own presentation. For a nonzero layer take the single offset for that layer and use coordinate one. For the zero layer omit the offsets. The no-relation condition persists by substitution.

We recall the inputs on these data. Use the [height-free conditional moments](../prime-moving/height.md) with the ordinary frame at every principal level and the [polynomial coefficient systems](../plane-colors/limits.md#1-building-one-system-of-observations), denoting these observations together by $`\mathcal Z`$. We can use the [affine sparse moments](../slope-colors/affine.md#1-statement) throughout, in particular for arbitrary fixed numerator restrictions depending on the sparse label. Given $`\mathcal Z`$, the intensity of ordered sparse pairs at distinct centers with their scaled errors is the product of the two elected single intensities. The same holds when testing different sublists, retaining the election.

For upper bounds the single intensities are dominated by the raw measure. At finite lists the latter is $`1/N`$ per label times Lebesgue measure on its error and uniform measure on its numerator modulo any fixed integer. This follows by integration over time, dropping the election. Consequently conditional bounds in the limiting law can use the following rule.

> In any fixed finite test of an ordered distinct-center pair, bound its intensity by sampling its two labels independently, with mass $`1/N`$ per allowed label in each position, then using Lebesgue measure for errors and independent Haar digits for both numerators. These choices are independent of $`\mathcal Z`$.

All assertions about labels in this rule use limiting masses on finite partitions. This is sufficient even with tests chosen using $`\mathcal Z`$, by first applying the bounds to every cell. We extract simultaneously for the countably many such finite tests in this proof. At fixed tests the same rule applies with any of the internal elections used below.

For the structural bit in its horizontal box use the decomposition of [the plane theorem](../plane-colors/limits.md#1-building-one-system-of-observations). Thus in the limiting law it is a $`\mathcal Z`$-measurable term plus the value $`\xi_i`$ at column $`i`$ of a bounded *horizontal residual* retained in the limit. Use the [full layer theorem](../prime-colors/README.md#1-setting-and-theorem). Given $`\mathcal Z`$, these residuals are centered, bounded by one, and independent between the different rational lines of the layer. In the affine case every column there lies on a different line. In the zero layer we retain all the needed multiples as marks on primitive columns. The same original residual function is used after each change of scale, so the equality of its horizontal indices preserves its values.

By the conditional pair law, writing $`T^*`$ for the set of ordinary columns in the full box satisfying the vertical tests without the bit,

```math
\Delta=\mathbb E\left[Y\sum_{i\in T^*}\xi_i\right].
\tag{2}
```

The zero column is always omitted. The ordinary full count in a fixed window has finite mean, and the conditional pair mean is bounded. All expressions of this kind are interpreted in limiting laws. Operations described at finite lists can first cap the number of ordinary columns in the indicated gate. At fixed caps the sparse pairs are uniformly integrable by [the distinct-center tail bound](../ratio-root/unequal.md#1-statement), since all scaled widths at a fixed step are bounded. In the limit remove the caps by the conditional pair law. This convention will apply also at transformed gates, whose ordinary selection is measurable at fixed levels.


## 2. Profiles

For every prime $`p`$ put

```math
e_p=e_{N,p}=\min(\nu_p(h_N),\min_i\nu_p(s_{N,i})),
```

with $`\nu_p(0)=\infty`$. Use the [rank profiles and bounded discrepancy kernel](../prime-moving/README.md#2-a-necessary-condition-without-1) of the two sparse sublists. At fixed primes the two cuts $`\nu_p(x)<e_p`$ and $`\nu_p(x)>e_p`$ at a sparse label $`x`$ are well defined almost everywhere on the limiting profiles after extraction. By the cited Theorem 2 and [the upper profile bound](../prime-pressure/README.md#1-the-profiles), the kernel is supported on pairs of profiles each satisfying

```math
\sum_{p:\nu_p(x)\ne e_p}\frac1p<\infty. \tag{3}
```

Both results apply to the same kernel, since its values on the generating rank rectangles determine it almost everywhere. Hence we can restrict both sublists to these profile sets while retaining a nonzero discrepancy. As in [the rank restriction](../prime-moving/ranks.md#1-choosing-two-parts), realize these measurable restrictions by sublists along the sequence, using finite approximations and the product-mass bound for changes. Keep the original election on all of $`W`$. We continue to use the notation above for the restricted tests, including $`\Delta\ne0`$. We now have (3) almost everywhere on both label measures.

## 3. Random products

Take $`H`$ a large integer. Put

```math
\mathcal P=\{p\text{ prime}:\ \sqrt H<\log\log p\le H\},
  \qquad 1+w=e^{12}.
```

All these primes are taken coprime to $`m`$, as holds for sufficiently large $`H`$. Choose a squarefree product $`n`$ of primes of $`\mathcal P`$, allowing $`1`$, with probabilities

```math
\pi_n=c_H\,\frac{w^{\omega(n)}}n,\qquad
c_H=\prod_{p\in\mathcal P}(1+w/p)^{-1}. \tag{4}
```

Here $`\omega(n)`$ counts its prime factors. Inclusion is independent with probabilities $`w/(p+w)`$. For either sparse sublist the integrated mass of labels failing $`\nu_p(x)=e_p`$ somewhere on $`n`$ tends to zero. Indeed the failure probability at each profile is at most

```math
\min\left(1,w\sum_{p\in\mathcal P:\nu_p(x)\ne e_p}1/p\right)
```

and we use (3) and bounded convergence. We also have

```math
\sum_n\pi_n\sum_{p\mid n}1/p\le w\sum_{p\in\mathcal P}p^{-2}=o(1).
\tag{5}
```

Every pool is fixed for the limit in $`N`$, followed by $`H\to\infty`$.
