# Simultaneous changes of the numerator digits

[Main results and proof index](README.md)

Use the measures and ranges of [Narrow Windows](windows.md). Write $`\Lambda`$ for the measure

```math
\frac1B\sum_{Q\in\mathcal P_B}\frac1Q\,
s^{-2}dt \quad\text{summed over ordered hits } (x,y,z)
\text{ at three distinct centers}. \tag{6}
```

Here $`s=T/Q`$. For the prime ranges in this argument we write $`v_r(a)`$ for the valuation of an integer $`a`$.

## 1. The product spaces

For each triple use all primes $`r\in\mathcal R`$ satisfying

```math
1\le e_r=v_r(z)\le\min(v_r(x),v_r(y)),\qquad r\nmid D_{xz}. \tag{7}
```

Write $`\mathcal R_0`$ for this set. For $`r\in\mathcal R_0`$ shifts of $`t`$ by multiples of $`1/r^{e_r}`$ send the three centers to their translates with labels and errors unchanged. All three integer displacements stay fixed, so the set (7) is invariant. On each resulting finite orbit under all such shifts, $`\Lambda`$ gives uniform conditional weights. Indeed one may first fix the three labels and their displacements and then use a fundamental interval for these shifts.

Use as coordinates the residues $`n_z\bmod r^{e_r}`$. Each corresponding shift acts transitively on that coordinate, preserving all others, since $`z/r^{e_r}`$ is a unit at $`r`$. Thus they are independent uniform residues. Represent each coordinate by three independent choices,
* a uniform inactive value, not divisible by $`r`$,
* a uniform active value, divisible by $`r`$,
* an activation bit with probability $`1/r`$ of being one.

Use the active value exactly when the bit is one. This is a lift of (6), equivalently adding to each actual triple a random unused residue in each coordinate. The orbit with both possible values fixed at each prime is called a marked orbit. Write $`\Lambda_*`$ for the measure on marked orbits, so adding the independent bits gives the lifted $`\Lambda`$. Use $`\Pr_*`$ for their conditional law.

At a center of a hit $`v`$ give $`v`$ its rank among the labels hitting at that center, in increasing order, starting at one. This is the rank among list multiples of the reduced denominator of that center since all smaller such multiples also hit. Fix an integer $`K\ge1`$ and define events

```math
\begin{aligned}
  A&=\{\text{rank of }z\le K\},\\
  D&=\{\text{at most }K\text{ hits outside the center of }z\},\\
  U_0&=A\cap D,\qquad V_0=A\setminus D.
\end{aligned}
```

The count in $`D`$ uses individual hits, including the two anchors. On each marked orbit $`A`$ is decreasing in the bits. Indeed activation only increases $`(n_z,z)`$ by divisibility. Also

```math
\Lambda(U_0)\ll K^3 \tag{8}
```

by $`\mathcal L(1)\ll1`$, since for two prescribed centers of $`x,z`$ there are at most $`K`$ choices each of $`z,x,y`$ on this event.

## 2. Internal changes

We claim

```math
\int \Pr_*(U_0)\Pr_*(V_0)\,d\Lambda_*=o(1). \tag{9}
```

For fixed marked orbit denote by $`L_r`$ the conditional probability over all bits other than $`r`$ that both settings at $`r`$ satisfy $`A`$ but they give different values of $`1_D`$. Then

```math
\Pr_*(U_0)\Pr_*(V_0)
  \le\sum_{r\in\mathcal R_0}r^{-1}(1-r^{-1})L_r.
```

In fact reveal the bits in any order and telescope the covariance of $`1_{U_0},1_{V_0}`$ by their conditional expectations. At one step its increment is the expectation over the preceding bits of $`r^{-1}(1-r^{-1})`$ times the product of the two differences in conditional means at one and zero. The negative part of this product is bounded by the sum of the positive parts of the differences. Each positive part is bounded by the conditional probability of a change up for the corresponding event over the remaining bits with identical values in the two tests. Such an increase requires both endpoints in $`A`$, by monotonicity, and the two possible increases are disjoint. This proves the inequality since the covariance is $`-\Pr_*(U_0)\Pr_*(V_0)`$.

Call labels of level at least $`e_r`$ high for this change. All high hits translate with the bit change, preserving whether they are outside the center of $`z`$. Thus on each changing edge counted by $`L_r`$ at most $`K`$ high hits are outside that center, and the side where $`D`$ fails has a hit $`w`$ outside it with $`v_r(w)<e_r`$.

First charge edges failing on the inactive side. Their total contribution at $`r`$ is at most $`1/r`$ times the measure of these sides, since their bit weight in the lifted measure is $`1-1/r`$. There is irregularity at $`r`$ there. Indeed if levels are constant at every center, the three centers of $`x,z,w`$ are distinct and the minimum occurs just once. At fixed $`r`$ and fixed distinguished centers of $`x,z`$ there are at most $`K`$ choices of $`z`$ by $`A`$ and at most $`K^2`$ choices of $`x,y`$ since both are high. Thus by (5) of [Narrow Windows](windows.md) the total charge on these edges is

```math
\ll K^3\sum_{r\ge U}r^{-1-c}=o(1).
```

On activated failing sides charge the full bit weight $`1/r`$. Here $`r\mid n_z`$ and $`r\nmid n_x`$ since $`r\nmid D_{xz}`$. Thus all hits at the center of $`x`$ are high, so $`x`$ has rank at most $`K`$ and $`w`$ is at neither of the centers of $`x,z`$. We are in $`E(P)`$ of [Narrow Windows](windows.md) for each $`P\le r`$.

Group $`r`$ in $`[P,P^2)`$ starting with $`P=U`$. At each pair of hits $`x,z`$ at distinct centers let $`W_P(z)`$ count the primes in this interval dividing both $`z`$ and $`n_z`$. Under the ordered individual pair measure on $`x,z`$ we have

```math
\int W_P(z)^2\,d\nu\ll1.
```

Indeed the divided pair estimate in [Common Factors, Projection §1](../common-factors/projection.md#1-windows-and-pair-integrals) gives a cost $`O(1/m)`$ when the label and numerator are divisible by $`m`$. Use single primes and products of two distinct primes, then the bounded reciprocal sum on the interval. For each $`r`$ there are at most $`K`$ choices of the high label $`y`$ on the sides being counted. The measure of the event $`E(P)`$ with both $`x,z`$ of rank at most $`K`$ is at most $`K^2\mathcal L(E(P))`$ in $`\nu`$. Thus the total contribution in this interval is bounded by

```math
K\int W_P(z)1_{\{E(P),\ \text{ranks of } x,z\le K\}}\,d\nu
  \ll K^2\mathcal L(E(P))^{1/2}.
```

By (4) with exponent six this sums to $`o(1)`$ over the intervals. This proves (9).

## 3. Keeping enough admissible values

Write $`R_s`$ for the total count of individual hits. We claim uniformly for $`0<\tau<1`$ that

```math
\Lambda\{R_s\le K,\ \Pr_*(A)\le\tau\}
  \ll K\tau+o(1). \tag{10}
```

The lifted $`\Lambda`$ is used here. To prove (10), consider the ordered pair $`x,z`$ alone with its pair measure $`\nu`$, using the same product construction on

```math
\mathcal R_1=\{r\in\mathcal R:
1\le e_r=v_r(z)\le v_r(x),\quad r\nmid D_{xz}\}.
```

For a triple add random unused values at these extra primes also. At a triple outside $`E(U)`$, every $`r\in\mathcal R_1\setminus\mathcal R_0`$ is inactive. Indeed $`v_r(y)<v_r(z)`$ and activation would give the witness $`z,y,x`$. The product on the marked triple orbit agrees with that on the marked pair orbit after fixing these extra bits to zero. Thus $`\Pr_*(A)`$ is at least the pair-orbit probability of $`A`$, since $`A`$ is decreasing in **all** the pair bits.

At $`R_s\le K`$ the actual $`A`$ holds and there are at most $`K`$ choices for $`y`$. The pair measure of actual $`A`$ on marked pair orbits with probability at most $`\tau`$ of this event is at most $`\tau\nu(1)`$ by conditioning. The exception from $`E(U)`$ costs at most $`K^3\mathcal L(E(U))=o(1)`$ by (4). This proves (10).

If $`\Pr_*(A)>\tau`$ but $`\Pr_*(U_0)\le\tau/2`$, then $`\Pr_*(V_0)>\tau/2`$. Thus by (9) the $`\Lambda`$-mass of actual $`U_0`$ on these marked orbits is $`o(1)/\tau`$. Combining with (8) and (10) proves [Theorem 2](README.md).
