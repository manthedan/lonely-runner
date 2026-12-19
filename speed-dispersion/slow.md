# Poisson voids against slow observations

[Main results and proof index](README.md)

Work with dispersed $`D`$ and the fixed period $`M`$ of [Theorem 2](README.md#2-the-dispersed-part). Here no valuation condition is needed.

## 1. Center assignments and pairs

Allow one selected label at each center. At $`n/v`$ the selection and radius may use $`v`$ and

```math
g=\gcd(n,v),\qquad n/g\bmod M.
```

This covers the tests (3) after choosing the widest interval at each center, breaking ties by the least label. Indeed the labels $`w`$ giving that center are the multiples of $`v/g`$, with numerator residue $`(w/(v/g))(n/g)\bmod M`$. Comparing $`R_w/w`$ among them gives the assignment and the winning width. All restrictions below keep this assignment, even when some of the lists are omitted.

For fixed $`J`$ we have

```math
\#\{(v,w)\in D^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2). \tag{5}
```

Here is the argument. Write $`x_i`$ for the proportion relative to $`N`$ in dyadic interval $`[2^i,2^{i+1})`$. Thus $`\sum_i x_i\le1`$ and $`\max_i x_i\le\delta_N`$. On pairs between intervals $`i,j`$ as in (5) we have

```math
vw/\gcd(v,w)^2\le 2J^2N^2 2^{-|i-j|}.
```

By [the weighted GCD graph estimate (3)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) at $`y=0`$, the proportion of those pairs relative to $`N^2`$ is

```math
\ll_J 2^{-2|i-j|/5}(x_i x_j)^{3/5}.
```

For a fixed $`i-j`$ the sum of the last factor is at most $`\sum_i x_i^{6/5}\le\delta_N^{1/5}`$ by Cauchy–Schwarz. Summing in the difference proves (5).

Consequently the expected ordered pair count at distinct centers for two such observations equals the product of their means up to $`o(1)`$ by [the fixed-period pair calculation](../poisson-rows/levels.md#2-pair-means), which uses just (5) by [the fixed residue estimate](../poisson-rows/close.md#2-a-pair-estimate-with-fixed-residues). This holds with arbitrary deterministic restrictions of the selected labels and fixed bounded radii, uniformly for sequences of the stated tests. In particular for the selected count $`X`$ on $`D'\subseteq D`$,

```math
\mathbb E X\le 2R |D'|/N,\qquad
\mathbb E[X(X-1)]=(\mathbb E X)^2+o(1). \tag{6}
```

## 2. Averaging the first moment

We claim for the same $`D'`$ and any step function $`B`$ bounded by one with $`\#\partial B=o(N\min D')`$ that

```math
\mathbb E[B X]=(\mathbb E B)(\mathbb E X)+o(1). \tag{7}
```

Ignore the empty list case. This is a fixed-period variant of [averaging inside a set with few boundary points](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points).

Fix $`L>R+1`$. Average each summand at $`v`$ over shifts uniform on $`[-L/(Nv),L/(Nv)]`$ to get a sum $`Y`$. Its expectation is unchanged. In computing the expectation against $`B`$, undo the shifts on the summands and instead shift $`B`$ in each term. The total error is at most $`2\mathbb E[X\mathbf1_C]`$, where $`C`$ is the $`L/(N\min D')`$-neighborhood of the jumps. Its measure tends to zero, so the error tends to zero by (6) and Cauchy–Schwarz.

Each averaged interval is bounded by $`R/L`$ and is a symmetric nonincreasing function of the absolute phase error, supported within error $`L+R`$ in the $`N`$-scaled coordinate. Apply the pair estimate of §1 to threshold sets of these functions and integrate over the two thresholds. Their assignments still have cap one per center. Thus distinct centers contribute $`(\mathbb E X)^2+o_L(1)`$ to $`\mathbb E Y^2`$, and the remaining terms cost at most $`(R/L)\mathbb E X`$. This proves (7) by Cauchy–Schwarz on the variance of $`Y`$, sending $`N`$ to infinity first and then $`L`$ to infinity.

## 3. Successive blocks of speeds

Take any fixed integer $`k>4R+2`$. Order the labels in decreasing speed and cut into at most $`k`$ blocks of size at most $`\lceil N/k\rceil`$. Around each boundary discard the labels within a multiplicative factor $`C_N\to\infty`$ of the last speed before the cut. By dispersion we may choose $`C_N`$ increasing sufficiently slowly that the total removed is $`o(N)`$, since each fixed multiplicative range is covered by boundedly many dyadic intervals. The discarded labels cost $`o(1)`$ in expected count by the original assignment. The remaining blocks $`D_i`$ are now separated in the sense that $`\max_{j>i}\max D_j=o(\min D_i)`$, omitting empty blocks.

Write $`X_i`$ for their counts, $`\mu_i`$ for their means. Take $`B_0`$ as in Theorem 2 and put

```math
B_i=B_0\prod_{j>i}\mathbf1_{\{X_j=0\}}.
```

The additional jumps lie at endpoints of intervals from slower blocks, hence are at most $`2M\sum_{j>i}\sum_{w\in D_j}w=o(N\min D_i)`$ in number. Therefore (7) applies to $`B_i`$ and $`X_i`$. Using (6) and

```math
0\le\mathbf1_{\{x=0\}}-(1-x)\le x(x-1)/2
  \qquad(x\text{ a nonnegative integer})
```

we get

```math
\mathbb E[B_i\mathbf1_{\{X_i=0\}}]
  =(1-\mu_i)\mathbb E B_i+O(\mu_i^2)+o_k(1).
```

Iterate from the fastest block, using $`0\le1-\mu_i\le1`$. Since $`\sum_i\mu_i=\mu+o(1)`$ and $`\sum_i\mu_i^2\ll_R1/k+o(1)`$, replacing $`1-\mu_i`$ by $`e^{-\mu_i}`$ costs $`O_R(1/k)+o_k(1)`$ in total. Then let $`k`$ increase. We have proved

```math
\mathbb E[B_0 E]=e^{-\mu}\mathbb E B_0+o(1). \tag{8}
```

Here the proof holds for all the one-per-center tests allowed in §1. In particular the error is uniform over step functions with a prescribed bound $`o(N\min D)`$ on their number of jumps, since the argument permits any sequence of them.
