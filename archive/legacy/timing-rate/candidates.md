# Candidates and their coordinates

[Statement and proof index](README.md)

## 1. The predictable opportunities

Use the hypotheses of [the theorem](README.md#1-a-stationary-process-and-an-earlier-history). In the clock example, deterministic restriction of cluster marks to the two classes preserves the exact pair law. The clock actions give joint invariance under rational shifts of the two coordinates on this restriction, preserving the entire filtration of the tuple. Approximation on compact tag annuli gives invariance of the marginal under the two full translation groups. The dilation actions on the tuple are bijections preserving the law and the earlier field. The times charged by the natural compensator of the restricted process form a predictable graph with countable sections also in the tuple filtration. Thus [profile detection](../profile-clocks/profiles.md#1-a-statement-for-the-limiting-observations) applied to the actual points on this graph gives the earlier list. This argument uses only inclusion of filtrations.

Write $`A`$ for the natural compensator of $`X`$. The [off-diagonal identity](../profile-clocks/diffuse.md#1-a-density-for-the-diffuse-compensator) applies with the ordinary filtration. In particular

```math
\mathbb E[A\otimes A]=\eta\otimes\eta
  \quad\text{off equal times}.
```

For each $`l=p,r`$, the projection of the cluster intensity to $`\lambda_l`$ has no atoms, even on each finite window, by the raw bound and the nonzero tag. Thus no two opportunities can have a shared value of that coordinate, provided each has a single value.

Here are details proving the latter assertion. Restrict to $`\lambda_l`$ in a bounded ball $`B`$ and to marks with some root in a finite-measure label cut with $`|u_l|_l`$ bounded, and all outside-$`l`$ coordinates in a fixed compact subgroup $`d^{-1}\prod_{v\ne l}\mathbb Z_v`$. The resulting window $`V_B`$ has finite intensity. At each time $`s`$ let

```math
a_s(B)=A(\{s\}\times V_B).
```

The mean of $`\sum_{0<s\le1}a_s(B)^2`$ is finite since $`a_s(B)\le1`$ by simplicity and compensation on predictable time atoms. By stationarity it scales linearly with the length of the time interval. The law with $`A`$ transforms by the same dilations and translations as $`X`$, by uniqueness of the compensator. Each child ball $`B'`$ is obtained from $`B`$ by multiplying by $`l`$ and translating. The rest of the window is preserved by that transformation, so the corresponding mean for each child is $`1/l`$ of the original. Summing over all $`l`$ children, equality holds in

```math
a_s(B)^2\ge\sum_{B'}a_s(B')^2
```

almost surely at all atoms. Take all integer translates of the time interval and all balls in a countable exhaustion, and enlarge the root cuts. Almost surely each opportunity charges only one of the subballs at every subdivision. Completeness gives a single coordinate there, as desired. At an actual point of $`S`$ its coordinates agree with those of its opportunity, by compensation on the predictable complement of the charged coordinates.

All classifications, including opportunity measures and $`S`$, transport with $`X`$ under the symmetries. Here and below one may use a separate probability-one set for each fixed symmetry. The arguments with conditional kernels need only countably many rational translations and dilations.

## 2. Choosing the weight and enumerating the candidates

Take increasing sets of labels $`B_j`$ of finite $`\rho`$ measure with $`|u_p|_p`$ and $`|u_r|_r`$ bounded there, exhausting the labels of interest. Write $`V_j`$ for the mark event of at least one root with label in $`B_j`$ and finite coordinates

```math
a_l\in (j!)^{-1}\mathbb Z_l
  \quad(l\ne p,r).
```

This event is unchanged by the two translations and dilations by $`p,r`$. Its intensity with $`\lambda_p,\lambda_r`$ both integral is finite by the raw bound. Choose $`c_j>0`$ of sum at most one, small enough that $`w=\sum_j c_j\mathbf1_{V_j}`$ satisfies the required integral bound. Every nonempty mark has positive weight, up to a null set. For any such weight, translation invariance gives

```math
\int_{\{\lambda_p\in P,\lambda_r\in B\}}
w(C)\,d\tau(C)=c_w |P|\,|B| \tag{2}
```

for compact open balls $`P,B`$, using Haar measures giving their integer subgroups mass one. Indeed the weighted projection is a translation-invariant locally finite measure.

Use a conditional law of the whole process given $`\mathcal G_0`$ and project its expected $`w`$-weighted future $`S`$ onto the pair of coordinates. This measure is supported on a countable earlier list. Its mass on any fiber of either individual coordinate is at most one simultaneously, since the actual future process has this property and $`0<w\le1`$. Its positive atoms give a countable list $`(x_i,y_i)`$ with masses $`m_i`$ and all future $`S`$ points lie on the list almost surely. For measurability one may enumerate using the given countable list and the conditional law, dropping repeats and zero entries. Equivalently one can use a strictly positive deterministic temporal damping of finite total integral and a further positive weight on the pairs, taking atoms first and restoring the original masses. Only the set of entries is transported, allowing any reindexing.

Take the conditional law on the fiber of candidate $`i`$, namely the expected $`w`$-weighted future $`S`$ on this pair divided by $`m_i`$. It gives a probability measure of times and marks. Its time median $`h_i`$ is positive and finite. The variables $`m_i,h_i`$ and the pair are all earlier-measurable. The masses are preserved by the two translations and dilations by $`p,r`$. Under the translations the median is unchanged, and under either dilation $`D_l`$ it is multiplied by $`l`$. This follows from covariance of the conditional laws and the weight, with the cutoff zero fixed.

For $`\alpha>0`$, $`L>0`$ and balls $`P,B`$ as above, the expected number of candidates with

```math
m_i\ge\alpha,\quad h_i\le L,\quad
(x_i,y_i)\in P\times B
```

is at most $`2c_w L|P|\,|B|/\alpha`$. Indeed these candidates each contribute at least $`\alpha/2`$ to the conditional weighted count up to $`L`$, so (2) gives the bound. In particular the indicated restrictions form finite lists almost surely.

## 3. Distinct candidates in the two coordinates

We record a shell argument. Suppose each candidate is assigned nonnegative random weights $`b_{i,k}`$, $`k\in\mathbb Z`$, jointly with all observations. Assume $`\sum_k b_{i,k}<\infty`$ almost surely for each candidate. Suppose the weights are carried unchanged under either translation and under $`D_p`$, while $`D_r`$ carries the weight of index $`k`$ to index $`k+1`$ on the transformed entry. We claim they all vanish.

First divide the weights of each entry by $`1+\sum_k b_{i,k}`$. Restrict to $`m_i\ge\alpha`$ and consider

```math
\mathbb E\sum_i b_{i,k}\delta_{(h_i,x_i,y_i)}
  =\gamma_k(dh)\,dx\,dy.
```

Here the sum uses that restriction and the normalized weights. Translation invariance gives the factorization. It suffices to take rational translations by local finiteness and continuity on compactly supported continuous tests. Also $`\sum_k\gamma_k((0,L])\le 2c_w L/\alpha`$. The two dilations imply

```math
\gamma_k(pI)=p\gamma_k(I),\qquad
\gamma_{k+1}(rI)=r\gamma_k(I)
```

for positive-time sets $`I`$. Thus $`d\gamma_k(h)/h`$, expressed in the variable $`\log h`$, is periodic of period $`\log p`$. Its mass on each half-open period is finite and independent of $`k`$ by the second identity. These masses have finite sum, so all are zero. Exhaust $`\alpha\downarrow0`$ to prove the claim. One may interchange $`p,r`$ throughout.

For each $`i`$ put

```math
b_{i,k}=\sum_{j:\,x_j=x_i,\ \nu_r(y_j-y_i)=k} m_j.
```

The row sum is at most one by the individual fiber bound. The weights have the required transport and hence vanish. No two different candidates have the same first coordinate. Interchanging primes proves the same for their second coordinates.

Define $`T_i`$ as in [the theorem](README.md#2-the-list-of-possible-entries). The opportunity is uniquely specified when present by §1, and its time is measurable using the countable atoms of the compensator. In particular the symbols $`g(T_i/h_i)`$ are unchanged under either translation or dilation, always allowing reindexing.
