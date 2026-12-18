# Entropy when one pair has larger weight

[Main results and proof index](README.md)

We adapt the [entropy argument for three bounded pairs](../rescaled-triples/entropy.md). The main change is to split the distribution using mutual information. This permits one pair to have large weight and gives both valuation estimates needed in the argument.

## 1. A cell from the prime estimates

Use a cell from [the slope selection](factors.md#4-the-slopes) of weight at least $`N^2\exp(-T^{.79})`$. We use its assigned factors and prime family throughout. In the notation of [the original lemma](../rescaled-triples/entropy.md#1-statement) the hypotheses now take the following form.

* The triple bound is $`1/h`$, and all pair bounds are at most $`K=\exp(T^{.75})`$. There is one scalar equation per triple and the vector equation holds with the same coefficients.
* The factorization is $`|a_i|=D_i U_i C_i`$ with $`D_i`$ prescribed by $`x_i`$, $`C_i\le\exp(2T^{.88})`$, and $`U_i`$ the product on $`\mathcal P`$ of the powers $`p^{k_i(p)}`$. Here $`|\mathcal P|\le T^{566}`$, no $`D_i`$ contains any of these primes, $`|a_i|/D_i\le\exp(T^{50})`$ and $`|\log(D_i/m)|\le T^{50}`$. Omit primes larger than $`\exp(T^{50})`$ since their $`k_i`$ vanish.
* There is a fixed set of positions $`I`$. For $`i\in I`$ each slope at a fixed opposite pair has load at most $`\exp(-T^{.85})`$. For $`i\notin I`$ the number of slopes at each such pair is at most $`\exp(T^{.86})`$ and $`U_i\le\exp(T^{.88})`$.

We prove that except on a fraction $`O(T^{-.02})`$ of the weight of this cell,

```math
\log(h/D_i)\le T^{.92}\qquad (1\le i\le3).
\tag{1}
```

Write $`d=|I|`$. When $`d\le1`$ leave the cell intact and proceed to §4. Otherwise use the following partition.

## 2. Obtaining the two median properties

At any node in the partition take probability proportional to the weights and put

```math
\Phi=\sum_{\{i,j\}\subset I} I(x_i;x_j),
```

where $`I(Y;Z')`$ denotes mutual information and the sum runs over unordered pairs of distinct positions. Initially $`\Phi\ll T^{.79}`$ because the individual label entropies are at most $`\log N`$ and the largest pair probability is at most $`K\exp(T^{.79})/N^2`$.

For each prime let $`m_p`$ be a median of the minimum coordinate valuations $`s_i(p)`$ under the average of the $`d`$ label laws for $`i\in I`$. Let $`\ell_p,r_p`$ be the fractions strictly below and strictly above it in that average. Recompute these medians in each node. Put $`\tau=T^{-1000}`$. We require the following two properties.

1. For either strict side of a median having average probability $`q\ge\tau`$, the probability that some indicated labels are on that side and some are outside it is at least $`10^{-4}q`$.
2. The probability $`s`$ that **all** indicated labels are strictly above the median satisfies

```math
s\le B^{100} r_p^2+\tau.
\tag{2}
```

If the first property fails split by the event $`E`$ of membership on that side for any one indicated label. Its probability is within $`10^{-4}q`$ of $`q`$, since all indicated membership bits agree except on the crossing triples. Hence $`H(E)\ge(1-10^{-4})H_{\mathrm{b}}(q)`$ by concavity of binary entropy $`H_{\mathrm{b}}`$ and its symmetry. For each indicated position the corresponding bit predicts $`E`$ with probability of error at most $`10^{-4}q`$, so

```math
H(E\mid x_i)\le H_{\mathrm{b}}(10^{-4}q)\le H(E)/10.
```

For the last inequality use $`q\le1/2`$, $`H_{\mathrm{b}}(q)\ge q\log(1/q)`$ and $`H_{\mathrm{b}}(t)\le t\log(e/t)`$. By [the splitting identity (1)](factors.md#2-a-partition-to-control-shared-primes) the drop in each summand of $`\Phi`$ is at least $`H(E)-H(E\mid x_i)-H(E\mid x_j)`$, so the drop controls the entropy cost.

If the second property fails, split by the event $`E`$ that all the indicated labels are strictly above the median. Let $`r_i`$ be their separate upper probabilities with average $`r_p`$. Each label contributes at least $`s\log(1/r_i)`$ information about $`E`$. By the same identity, the average drop in $`\Phi`$ is at least

```math
(d-1)s\sum_{i\in I}\log(1/r_i)-\binom d2 H(E)
  \ge\binom d2 s\left(\log(s/r_p^2)-1\right).
```

This is at least $`s`$ for large $`T`$, whereas $`H(E)\le s\log(e/\tau)=O(Bs)`$. This step uses the simultaneous upper event even for $`d=3`$.

Split whenever a property fails. Each child has smaller finite support. The chain rule and telescoping give entropy $`O(BT^{.79})`$ for the final node index. Nodes of conditional probability less than $`\exp(-T^{.82})`$ within the starting cell then cost a fraction $`O(BT^{-.03})`$. In each surviving node the total weight $`M`$ satisfies

```math
M\ge N^2\exp(-T^{.83}).
\tag{3}
```

Work in such a node for the remainder of the proof. All powers of $`T`$ in the prescribed bounds of §1 remain valid.

## 3. The determinant and projected events

Use the abbreviations

```math
U=\mathbb E\sum_{i\in I}\log U_i,\qquad H_0=U+T^{.88},\qquad K_p=\ell_p+r_p^2+\tau.
```

As in [the bound for changes of valuation](../rescaled-triples/entropy.md#5-a-bound-for-changes-of-valuation), set $`A_i=a_i/D_i`$ and use vectors $`D_i V_i`$. This preserves the relevant prime valuations and gives $`\mathbb E\log\max|A_i|\ll H_0`$. For distinct $`i,j\in I`$ take two independent completions at position $`j`$ given $`x_i,x_l`$. Distinct slopes force all primes with low valuation at $`i`$ and high valuations at both completions into the nonzero determinant $`A_i A_l'-A_i'A_l`$. Equal slopes have probability at most $`N^2\exp(-T^{.85})/M`$ by the fixed-pair slope bound. Since there are at most $`T^{566}`$ primes of logarithm at most $`T^{50}`$, their total error is at most

```math
T^{616}\exp(-T^{.85}+T^{.83})=o(1).
```

Consequently formula (4) of that argument holds unchanged with the present $`H_0`$.

For a median cut with low mass $`u>0`$ and crossing probability $`b'`$, Cauchy gives the same contribution at least $`(b')^2/(d(d-1)u)`$ before the prime logarithm. With $`u=\ell_p`$ the first median property controls $`\ell_p`$ when it is at least $`\tau`$, and with $`u=1-r_p`$ it controls $`r_p^2`$ when $`r_p\ge\tau`$. The omitted terms and the extra $`\tau`$ cost $`O(T^{616}\tau)`$ in total. Thus

```math
\sum_{p\in\mathcal P} K_p\log p\ll H_0.
\tag{4}
```

For $`i\in I`$ again split the event $`k_i(p)>0`$ into $`E_0`$ with $`s_i(p)<m_p`$ and $`E_1`$ with $`s_i(p)\ge m_p`$. Let $`w_{ip}`$ be their combined probability. For either part of probability $`w>0`$, use the projections onto the $`d`$ pairs opposite the indicated positions. The product of the $`d`$ projection probabilities is

```math
O\left(B^{100}(K_p+w_{ip})^{d-1}\right).
\tag{5}
```

Indeed for $`E_0`$ each of the $`d-1`$ required pairs involving $`i`$ has projection probability at most $`d\ell_p`$. For $`E_1`$ the projection onto the opposite pair requires both those valuations to be strictly above the median. On every triple with this projected pair, either $`s_i(p)`$ is also strictly above it or $`k_i(p)>0`$. The projection therefore has probability at most $`B^{100}r_p^2+\tau+w_{ip}`$ by (2). When $`d=3`$, each of the other two projections has probability at most $`3r_p`$, since another indicated label there must be strictly above the median. For $`d=2`$ use the trivial bound one on the remaining projection. This proves (5).

## 4. Comparing the entropies

For $`d\le1`$ use the whole starting cell as one node, with $`U,H_0`$ defined by the same formulas and (3) automatic. Set $`\eta=10^{-4}`$. In all cases we have

```math
\sum_{\{j,l\}}H((U_1,U_2,U_3)\mid x_j,x_l)
  \le (1-\eta/2)U+O(T^{.88}).
\tag{6}
```

Here are the details of the changes to [the original encoding argument](../rescaled-triples/entropy.md#6-encoding-the-hidden-factors).

At any pair opposite $`i\notin I`$, choose a slope from its list of at most $`\exp(T^{.86})`$ entries and the two residual factors $`C_j,C_l`$. As in [pairs with few slopes](../rescaled-triples/entropy.md#3-pairs-with-few-slopes), coprimality recovers $`U_j,U_l`$. The remaining $`U_i`$ costs at most $`O(T^{.88})`$. This treats all pairs for $`d=0`$. For $`d=1`$ the remaining pair can use the unconditional entropy bound for the only indicated $`U_i`$, with error $`O_\eta(T^{566\eta})`$ in place of $`O_\eta(T^{201\eta})`$. The other two $`U`$ factors are already small.

For $`d=2,3`$, (5) yields the original inequality (6) there, since each binary part of probability $`w`$ costs at most $`w\log(e q/w)`$ given a pair with projection probability $`q`$. Consequently the cost across the $`d`$ indicated pairs is at most

```math
w\log(1/w)+(d-1)w\log((K_p+w_{ip})/w)+O(w\log B).
```

Sum over the two parts, primes and indicated positions. As before the first terms cost at most $`(1-\eta)U+O_\eta(T^{566\eta})`$ by summing $`p^{-1+\eta}`$. The total $`F=\sum_{p\in\mathcal P,i\in I}w_{ip}`$ is at most $`T^{.05}+20U/\log T`$ by separating small primes. Thus $`F\log B=o(H_0)`$. By (4) and concavity the second terms cost at most

```math
2F\log(C H_0/F)\le (\eta/10)H_0+O_\eta(F)
```

for an absolute $`C`$, with zero for $`F=0`$. Geometric coding of positive exponents as in the cited argument costs at most $`3\eta U/100+O_\eta(F)`$. Together these give (6).

Finally the entropy of the three coefficients given any pair of labels is at least

```math
\mathbb E\log h+\log(M/N^2)\ge\mathbb E\log h-T^{.83}
```

by the individual weight bound and unique recovery of the last label. Specifying the three $`U`$ factors, the residual factors $`C_i`$, the signs and the one missing $`D_i`$ suffices for an upper bound. The missing $`D_i`$ costs at most $`\mathbb E\log D_i+O(\log T)`$ by [the original reference law](../rescaled-triples/entropy.md#2-the-entropy-comparison). Therefore summing over the three pairs gives

```math
U\le \mathbb E\sum_i\log(h/D_i)\le (1-\eta/2)U+O(T^{.88}).
```

The middle expression is $`O(T^{.88})`$. Markov loses only a fraction $`O(T^{-.04})`$ in imposing (1). Including the partition loss from §2 proves the claim.
