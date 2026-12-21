# Occupied components and a displacement

[Main results and proof index](README.md)

Use the [component events](components.md#3-test-events-on-a-component), the [two projections](projection.md#2-two-projections) and the [product lemma (9)](transfer.md). Write $`Y=\sum_C S_C`$, $`m=\mathbb E Y`$ and $`(a)_j=a(a-1)\cdots(a-j+1)`$. We prove for both choices of test

```math
\mathbb E (Y)_2=m^2+o(1),\qquad
\mathbb E\left[(Y)_2\min((Y-2)_+,10)\right]\le m^3+o(1). \tag{11}
```

## 1. Upper bounds via nonnegative tests

Since $`S_C`$ is dominated by the sum of the raw tests at its component, (9) gives $`\mathbb E (Y)_3=O(1)`$ by summing over triples of distinct components. Thus $`Y^2`$ is uniformly integrable.

Put $`G_C=F_C^2`$. By (6), $`\sum_C \mathbb E G_C=m+o(1)`$ and the sum of expected absolute differences from $`S_C`$ tends to zero. For $`Y\le L`$ with $`L`$ fixed, replace the factors $`S_C`$ in the ordered products on two or three distinct components by $`\min(S_C,G_C)`$. The total loss for degree $`j`$ is bounded by $`j L^{j-1}\sum_C|S_C-G_C|`$ there. The products so obtained are bounded above by products of $`G_C`$. Summing their expectations without the restriction on $`Y`$ gives an upper bound $`m^j+o(1)`$ by (9). This suffices also for the clipped third expression, since it is at most $`(Y)_3`$. On $`Y>L`$ both expressions in (11) are bounded by $`10 Y^2`$, so the upper bounds follow on letting $`L`$ increase.

## 2. Lower second moment via a linear test

Let $`F=\sum_C F_C`$, $`F_{-C}=F-F_C`$. The diagonal terms of both $`\mathbb E[YF]`$ and $`\mathbb E F^2`$ are

```math
\sum_C\mathbb E S_C F_C=\sum_C\mathbb E F_C^2
  =m+o(1).
```

By (9), the off-diagonal part of $`\mathbb E F^2`$ is $`m^2+o(1)`$ since $`\mathbb E F_C=\mathbb E S_C\le m_C`$ and $`\max m_C=o(1)`$. For the off-diagonal part of $`\mathbb E[YF]`$, first note

```math
\sum_{C,i}\mathbb E A_{Ci} F_{-C}^2=O(1).
```

Indeed the square expands into tests $`F_D^2`$ on one other component and products $`F_D F_L`$ on two distinct other components, so (9) applies with bounded sums of means. Consequently

```math
\begin{aligned}
  \left|\sum_C\mathbb E S_C F_{-C}-\sum_{C,i}\mathbb E J_{Ci}F_{-C}\right|
  &\le\left(\sum_{C,i}\|M_{Ci}-J_{Ci}\|_2^2\right)^{1/2}
    \left(\sum_{C,i}\mathbb E A_{Ci} F_{-C}^2\right)^{1/2}\\
  &=o(1)
\end{aligned}
```

by the support property of $`J_{Ci}`$ and (5). The second sum on the left is $`m^2+o(1)`$ by (9) and $`\sum_i\mathbb E J_{Ci}=\mathbb E S_C`$. Thus

```math
\mathbb E Y^2\ge2\mathbb E[YF]-\mathbb E F^2
  =m+m^2+o(1).
```

This proves (11) without any bound on the number of overlapping hits inside one component.

## 3. Counting changes

Now take a single set of phases, so $`m\le2`$. For nonnegative integers $`a`$ write

```math
g(a)=(a)_2\min((a-2)_+,10)-6(a)_2+16a-16.
```

It equals $`(a-1)(a-4)^2`$ through $`12`$, and equals $`4(a)_2+16a-16`$ thereafter. It is $`-16`$ at zero, vanishes at $`1,4`$, and is at least two at all other nonnegative integers. By (11)

```math
\mathbb E g(Y)\le(m-2)((m-2)^2+4)+o(1)\le o(1)
```

and hence $`\Pr(Y\notin\{1,4\})\le9\Pr(Y=0)+o(1)`$.

If $`m<1/2`$, the miss is at least $`1/2`$. Otherwise, for a displacement $`\Delta\in\mathbb T^d`$ let $`K`$ count the components at which occupancy changes from $`s`$ to $`s+\Delta`$. Its mean as a function of $`\Delta`$ is continuous by translation continuity and vanishes at zero. Averaging over $`\Delta`$ gives

```math
2\sum_C (\mathbb E S_C)(1-\mathbb E S_C)
  =2m-o(1)
```

using $`\max m_C=o(1)`$. Choose $`\Delta`$ giving $`\mathbb E K=1/2`$. The symmetric-difference case of (11) applies with the second phases shifted by the given row applied to $`\Delta`$. Thus

```math
\Pr(K=1)\ge\mathbb E K-\mathbb E(K)_2
  \ge 1/4-o(1).
```

One change makes the two occupation counts differ by one, impossible if both are in $`\{1,4\}`$. The two times have identical laws, giving $`\Pr(K=1)\le18\Pr(Y=0)+o(1)`$. This proves the miss bound $`1/72-o(1)`$, also for the original rows by [the deletion cost](components.md#1-two-edges-give-many-normals).
