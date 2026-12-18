# Choosing a scale after grouping reciprocal multiples

[Main results and proof index](README.md)

Suppose the [theorem](README.md) fails. Take a sequence with total weight bounded below by a fixed positive constant times $`N^2`$, after normalization in [Pair congruences](congruences.md). All logarithms are natural.

## 1. Groups and ratios

Apply the following version of the [class and slope estimates](../short-span/slopes.md). In each position partition the speeds into groups $`I`$ with positive rational centers $`u_I`$. Each speed $`v\in I`$ has label $`\lambda_v=u_I/v=b_v/d_v`$ in lowest terms. Require $`H(\lambda_v)=\max(b_v,d_v)\le H_*=\exp((\log N)^{1/2000})`$. Put

```math
F(\lambda_v)=\log b_v+2\log d_v,\qquad
q_v=\log m_I-\theta F(\lambda_v),
  \qquad m_I=|I|,\quad\theta=1-10^{-8}.
```

Choose a partition maximizing $`\sum_v q_v`$ in each position. The choices are finite. Centers within each position are distinct by merging. We have $`m_I\le H_*^2`$ by counting labels. Moving any subset $`S`$ in one position to a common center $`u`$ gives

```math
\sum_{v\in S}(q_v+1)\ge |S|\log |S|-\theta\sum_{v\in S}F(u/v)
\tag{1}
```

whenever $`H(u/v)\le H_*`$ on $`S`$, by the derivative bound on $`m\log m`$.

Write $`I_i`$ for the group of $`x_i`$, $`m_i=m_{I_i}`$, $`b_i=b_{x_i}`$ and $`d_i=d_{x_i}`$. Put $`\rho_i=a_i/\lambda_{x_i}`$ so $`\sum_i \rho_i u_{I_i}=0`$. For each complementary pair $`j,k`$ in fixed order take $`\beta_i=\rho_j/\rho_k`$, and let $`p_i(I_j,I_k,\beta_i)`$ be the sum of weights at that pair of groups and that slope, divided by $`m_jm_k`$. Put

```math
L=\max_i(-\log p_i(I_j,I_k,\beta_i)).
```

All these loads refer to the full family, with $`\sum_\beta p_i(I,J,\beta)\le1`$ by the pair bound.

For any subfamily with weight $`N^2 e^{-D}`$, take expectation proportional to its weights. The conclusion needed is

```math
\mathbb E\sum_i
  \left(\log H(\beta_i)+|\log(m_i/h)|+
  |F(\lambda_{x_i})-\log m_i|+\log d_i+
  |\log(b_i/m_i)|+\log(h/|a_i|)\right)
  \ll 1+D+\mathbb E L. \tag{2}
```

This follows from [Lemma 2 and (7), (14), (19)](../short-span/slopes.md). We detail precisely the changes. The proof counts separately at each position using at most $`N`$ labels per position and the sums $`\sum_I m_I\le N`$. In (8) there, all edges at a fixed pair and slope still have unique third labels once the coefficients are fixed. The only group move used for the main estimates is in the proof of (15), with $`u/v=|a_i|\le H_*`$, so (1) suffices.
The larger fixed $`\theta`$ changes the implicit constant in (16). It replaces $`1/255`$ by $`(1-\theta)/\theta`$ in (17), still sufficient since $`58(1-\theta)/\theta<1/2`$. The bound for $`|\log(b_i/m_i)|`$ follows from the bounds on $`F`$ and $`\log d_i`$.

## 2. Finding the scale

The weight with $`L`$ bounded by any fixed constant is $`o(N^2)`$. Otherwise by (2) on that subfamily some positive proportion also has $`|\log(m_1/h)|+\log(h/|a_3|)`$ bounded. At fixed $`x_1,x_2`$ only boundedly many $`\beta_3`$ occur, and each fixes the original slope $`a_1/a_2`$. Then $`\log|a_3|=\log m_1+O(1)`$ and $`m_1\to\infty`$ uniformly. The fixed-slope window estimate in [§1](congruences.md#1-residues-of-the-numerators) with $`U=\log m_1`$ gives a contradiction.

We may also remove the edges with $`L>20\log H_*`$ at cost $`o(N^2)`$. Indeed each adjusted slope has height $`\le H_*^3`$ and there are $`O(H_*^6)`$ such slopes per group pair. For any one of the three indices the sum over pairs of groups of $`m_jm_k`$ is at most $`N^2`$.

Consequently, along a subsequence we may choose $`T\to\infty`$ with

```math
T<L\le2T,\qquad T\le20\log H_*,\qquad
B=\log T
```

carrying at least $`N^2 B^{-2}`$ weight. Indeed use dyadic $`T`$, for which the normalized thresholds have a summable tail. In particular $`N\ge \exp(T^{1000})`$ for large $`T`$.

Put $`J=T^{1.1}`$. By (2) and Markov keep at least half the weight on which every quantity inside the sum in (2) is at most $`J`$. Choose one common index attaining the maximum in $`L`$ and permute it into the first position, keeping at least a third. In particular the weight per adjusted slope at $`I_2,I_3`$ is at most $`e^{-T}m_2m_3`$.

Use intervals $`[kJ,(k+1)J)`$ to group the logarithms of the sizes $`m_i`$. Indices in an edge differ by at most three. Bins of total size less than $`N B^{-4}`$ in the first position contribute at most $`7N^2 B^{-4}`$ in aggregate by the first two position pair cap, summing first over partners. There are at most $`B^4`$ remaining first bins, so one of them retains at least $`N^2 B^{-7}`$ weight. For $`m=\exp(kJ)`$ from its left endpoint we have

```math
1\le m\le H_*^2,\qquad
|\log(m_i/m)|,\ |\log(h/m)|,\ |\log(b_i/m)|\le6J,\quad
d_i\le e^J,\quad H(\beta_i)\le e^J. \tag{3}
```

We keep these restrictions in the sequel.
