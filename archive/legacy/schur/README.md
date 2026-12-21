# Many Schur triples and a common difference

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`V`$ be a set of at most $`N`$ distinct positive integer speeds. Write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V),\qquad
H(v,w)=\max(v,w)/\gcd(v,w)
```

for uniform time modulo one and distance to the nearest integer. Fix $`\mu>b_*`$ for the [five-prime exponent](../three-omissions/README.md#1-weighted-triples), $`b_*=2.704189443\ldots`$. For example one may take $`\mu=2.7042`$.

We prove that an almost cover either has many pairs of smaller reduced height or has a positive density of solutions to the particular equation

```math
x+y=z.
```

Moreover the same $`y`$ can serve as a common difference, with fixed rational factors, in several prescribed dense subsets of a single part of $`V`$.

## 1. The alternative

**Theorem.** Fix $`k\ge1`$, positive rational numbers $`r_1,\ldots,r_k`$ and $`0<\tau\le1`$. There are constants $`C<\infty`$, $`\delta>0`$, $`N_0`$ such that the following holds whenever $`N\ge N_0`$ and $`p_N(V)<\delta`$. At least one of these assertions holds.

1. At least $`\delta N^2`$ ordered pairs in $`V^2`$ have $`H(v,w)\le N^{\mu-\delta}`$, and some positive integer $`g`$ satisfies

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N).
```

2. There is $`A\subseteq V`$ with $`|A|\ge\delta N`$ such that for **every** choice $`B_i\subseteq A`$ with $`|B_i|\ge\tau|A|`$, there are at least $`\delta N^{k+1}`$ ordered tuples

```math
(y,x_1,z_1,\ldots,x_k,z_k),\qquad
y\in A,\quad x_i,z_i\in B_i,\quad z_i-x_i=r_i y, \tag{1}
```

with all entries distinct and every pair of entries having $`H>N^{\mu-\delta}`$.

For $`k=1`$, $`r_1=1`$, $`\tau=1`$ the second alternative gives the Schur triples. In general at least $`(\delta/2)N`$ distinct speeds $`y`$ each occur in at least $`(\delta/2)N^k`$ of the tuples, by the bound $`N^k`$ at any one speed. The theorem imposes no upper bound on the speeds. It does not rule out either alternative.

The underlying [density theorem](profile.md#1-profile-theorem) uses the [short primitive vector](../central-rays/README.md) and [incidence with one arbitrary mark](../nil-incidence/README.md). A new feature is a density conclusion after imposing polynomial nilmanifold conditions on the horizontal index of that vector. The [conditional version](profile.md#6-the-conditional-densities) holds on any countable system of the indicated marks, also giving a consequence for primitive horizontal indices. For (1) we will need just linear phases.

## 2. A subset meeting all neighborhoods of zero defined by linear phases

Work first in the polynomial-height setup of [the profile theorem](profile.md#1-profile-theorem). Use its subsequence, fixed $`\alpha,\kappa,T`$, horizontal basis $`P=P_N`$ and speed form $`\Phi_N`$. For $`1\le |n|\le T`$ consider the sets

```math
A_{n,N}=\{j\in\mathbb Z^d:\|Pj\|<\alpha,\ n\Phi_N(j)\in S\}.
```

We will show that one of them, on a further subsequence, has the following property. Write $`D_N=A_{n,N}`$ for this set of indices.

For every fixed $`m\ge1`$ and $`\epsilon>0`$ we have

```math
\liminf_N\ \inf_{\theta_1,\ldots,\theta_m\in\mathbb R^d}
  \frac1N\#\{j\in D_N:
\|\theta_i\cdot j\|_{\mathbb R/\mathbb Z}<\epsilon
\text{ for } 1\le i\le m\}>0. \tag{2}
```

In particular $`|D_N|\gg N`$.

First the union has this property. Use a continuous bump supported on $`\|Pj\|<\alpha`$ and the displayed phase inequalities and equal to one on the smaller region with both radii halved. This is a test from [the profile theorem](profile.md#1-profile-theorem) for any sequence of the frequencies. Its total weight is $`\gg N`$ uniformly. Indeed take all $`\gg N`$ indices in $`\|Pj\|<\alpha/4`$, using the shrinking mesh, and partition their $`m`$ phases into fixed cubes of side less than $`\epsilon/2`$ in the torus. The differences from one index of a most populated cube to the other indices there give distinct indices in the smaller region. Now apply (2) of the profile theorem and the bound $`2T`$ for its multiplicity count. The choice of a sequence witnessing failure would contradict the result, so the stated infimum is allowed.

If the first set fails (2), take a subsequence with frequencies and fixed parameters witnessing failure, so the count for this set is $`o(N)`$. Repeat through the finite list, preserving all earlier failures. If every set fails, concatenate their frequency lists and take the smallest of the finitely many tolerances. The union then also fails. This proves (2) on a subsequence for one fixed signed integer $`n`$. Put

```math
A=\{n\Phi_N(j):j\in D_N\}.
```

This is a subset of the given speeds and the map from $`D_N`$ is one-to-one for large $`N`$.

## 3. Fourier argument for a common difference

Use the reduced basis to put all indices in $`|j_i|\le L_i`$ with $`L_i\to\infty`$ and $`\prod_i L_i\asymp N`$. Write $`r_i=a_i/b_i`$ with positive integers $`a_i,b_i`$. Embed the box by ordinary reduction into the group

```math
G=\prod_{i=1}^d\mathbb Z/M_i\mathbb Z
```

where $`M_i\asymp L_i`$ are chosen coprime to every $`b_j`$ and larger than $`(2b_j+a_j+2)L_i`$ for every $`j\le k`$. One may use moduli congruent to one modulo the product of the $`b_j`$. Write $`r_i h`$ for the endomorphism of $`G`$ given by applying $`a_i`$ and the inverse of $`b_i`$. If indices $`u_i,v_i,h`$ lie in the box and $`v_i-u_i=r_i h`$ in $`G`$, then $`b_i(v_i-u_i)=a_i h`$ in the integer lattice, by the choice of moduli.

Let $`E_i\subseteq D_N`$ be the preimages of the prescribed $`B_i`$. Their densities in $`G`$ are bounded below by some constant $`c>0`$ uniformly in the choices for all large $`N`$. For $`h\in G`$ put

```math
K(h)=\prod_{i=1}^k \mathbb E_{u\in G} 1_{E_i}(u)1_{E_i}(u+r_i h).
```

Use the Fourier expansion $`K(h)=\sum_\chi c_\chi\chi(h)`$ with normalized counting measure. Each correlation has nonnegative Fourier coefficients, since before the substitution its coefficients are squared Fourier magnitudes and the substitution collects these by the induced character map. Multiplying the correlations convolves the nonnegative coefficients. In particular

```math
c_\chi\ge0,\qquad \sum_\chi c_\chi=K(0)\le1,
  \qquad c_1\ge c^{2k}=:a>0. \tag{3}
```

We claim that $`\mathbb E_{h\in G}1_{D_N}(h)K(h)`$ stays bounded below by a positive constant. Otherwise take a sequence of choices making it tend to zero. Order the characters by decreasing $`c_\chi`$, with arbitrary tie breaking, and take a subsequence such that the coefficient in each fixed position $`j`$ has a limit $`\lambda_j`$. We have $`\sum_j\lambda_j\le1`$. Choose $`J>1/a`$ such that $`\sum_{j>J}\lambda_j<a/8`$. The trivial character is among the first $`J`$ by (3).

Restrict $`D_N`$ to $`D_N'`$ where the real part of each of the first $`J`$ characters is greater than $`1/2`$. Their phases are linear forms on the original indices, so the density $`d_N'`$ of $`D_N'`$ in $`G`$ stays above some $`d_0>0`$ by (2). Fix $`K_0>J`$ with $`1/\sqrt{K_0}<a d_0/4`$. The real contribution of the first $`J`$ characters to $`\mathbb E 1_{D_N'}K`$ is at least $`a d_N'`$. The absolute contribution from positions $`J<j\le K_0`$ is at most $`(a/4)d_N'`$ for all large $`N`$ by the limiting choice of $`J`$. Finally the sum of squared coefficients beyond $`K_0`$ is at most $`1/K_0`$ by (3) and the ordering. Thus the absolute contribution of those positions is at most $`1/\sqrt{K_0}`$ by Parseval and Cauchy–Schwarz. This proves the claim since $`K`$ is pointwise nonnegative. The use of two cutoffs allows the density $`d_0`$ to depend arbitrarily on $`J`$.

Multiplying the claim by $`|G|^{k+1}`$ gives $`\gg N^{k+1}`$ choices of $`(h,u_1,\ldots,u_k)`$ with $`h\in D_N`$ and both $`u_i,u_i+r_i h\in E_i`$ for every $`i`$. The no-wrap observation and injectivity give the same number of tuples (1).

## 4. Pair restrictions and arbitrary heights

Any specified pair of entries in (1) has at most $`N^{k-1}`$ completions. A pair within $`(y,x_i,z_i)`$ determines both $`y`$ and $`x_i`$. For a pair in two different rows other than $`y`$, choose $`y`$ and the $`k-2`$ unused starting points. In particular excluding equality and any $`o(N^2)`$ exceptional pairs costs only $`o(N^{k+1})`$ tuples.

Suppose now that the theorem fails. Take a sequence with $`\delta=1/j`$, $`C=j`$ and $`N\to\infty`$. As in [Central layers, §3](../central-layers/README.md#3-quadratic-patterns-and-arbitrary-heights), take a sublist still almost covering and normalize by its gcd to get polynomial height, using [fixed height](../fixed-height/README.md). Only $`o(N^2)`$ pairs there have height at most $`N^{\mu-1/j}`$, since otherwise the divisor bound at a vertex of positive degree proportion supplies the grid in the first alternative on restoring the scale.

Apply §§2–3 and the pair restrictions above on a further subsequence. The sets $`A`$ have size $`\gg N`$, and the lower bound for tuples holds uniformly over the allowed choices of the subsets. Restoring the original scale preserves (1), distinctness and the pair heights. All the implicit positive lower bounds are fixed on this subsequence, contradicting failure for large $`j`$.

## 5. Exact checks

Run the [finite checks](check_schur.py) with Python 3.10 or later.

```sh
python3 -IB check_schur.py
```

They verify 65,536 products of autocorrelations with 458,752 Fourier tail comparisons, 52,632 rational difference tests including 1,492 solutions, 7,394 primitive marker incidences and 3,888 polynomial substitutions. These are finite checks of identities used in the argument. The limiting estimates are separate.
