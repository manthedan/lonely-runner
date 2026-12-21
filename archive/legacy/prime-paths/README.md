# Auxiliary primes along longer paths and short harmonic relations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Results

Use $`\lesssim`$ for upper bounds up to factors $`N^{o(1)}`$ and $`\asymp_*`$ for comparison in both directions up to these losses. All sequences use $`N\to\infty`$. Write $`[u]`$ for the limiting exponent $`\lim\log_N|u|`$ along a subsequence. For a fixed integer $`k\ge3`$ put

```math
\alpha_k=\left(3-\frac1{2k+2}\right)^{-1},
  \qquad b_k=\frac{2k-7/2}{3}.
```

Use the [weighted relation setting](../branch-paths/README.md#1-results). Thus take three lists of at most $`N`$ distinct positive integers each, of polynomial height. A record consists of one element $`x_i`$ from each list and a primitive integer vector $`(a_1,a_2,a_3)`$ with nonzero entries, $`a_1>0`$, satisfying

```math
a_1 x_1+a_2 x_2+a_3 x_3=0.
```

Write $`G=(x_1,x_2,x_3)`$, $`D=\max_i x_i/G`$ and $`u_i=(x_j,x_l)/G`$ for the complementary pair $`j,l`$. Use nonnegative record weights $`w`$ such that for each position $`i`$ and fixed pair of labels in the other two positions,

```math
\sum_{x_i,a:\ d\mid a_i}w(x,a)\lesssim 1/d
  \qquad (d\ge1).
```

**Theorem 1.** Assume $`u_i\lesssim1`$, $`[a_i]=\alpha`$ for all three entries and $`[D]=\mu`$, uniformly. If

```math
0<\alpha<\alpha_k,\qquad 1+\alpha<\mu\le1+b_k,
```

then the total weight is at most $`N^{2-\xi}`$ eventually for some fixed $`\xi>0`$.

**Corollary 2.** For the [actual shorter records](../dense-completion/README.md#4-actual-scores), put $`H=\max_i|a_i|`$. For every fixed $`\epsilon>0`$, the weight on

```math
H\le N^{8/23-\epsilon},\qquad
D\ge N^{1+\epsilon} H
```

is $`o(N^2)`$.

Indeed take $`k=3`$, so $`\alpha_3=8/23`$ and $`b_3=5/6`$. Apply the conversion and subsequence argument of [Branch Paths Corollary 2](../branch-paths/README.md#1-results), replacing its weighted theorem by Theorem 1 here. The [pairing bound](../pairing/README.md#2-consequences-for-the-single-grid-question) permits imposing $`D\lesssim N H^2`$, and $`2\alpha_3<b_3`$.

The results leave open the case $`\mu=1+\alpha`$, larger harmonic exponents and the unrestricted single-grid and Lonely Runner questions.

## 2. Graph form

Take positive scales with

```math
0<[h]\le b_k,\qquad P\ge1,\qquad [P]<\alpha_k,
  \qquad Y=N h,\quad X=Y P,\quad K=h P^2.
```

Use $`\asymp_*K`$ rows $`x\in\mathcal T`$ on the circle with spacing $`\gtrsim1/X`$. Require [the assignment bound](../dense-completion/assignments.md#1-an-assignment-ratio)

```math
\mathcal A(\mathcal T;X,K)\lesssim N^{-c} \tag{1}
```

for some fixed $`c>0`$. Thus every finite family of pairs $`(e,U)`$ with $`e`$ a positive integer and $`U\ge1`$ covers at most

```math
\lesssim N^{-c}\left(K+\sum e U\right)
```

rows by the arcs of radius $`U/X`$ about all fractions of denominator $`e`$.

Let $`1\le\ell\lesssim P`$. At each row take $`\gtrsim\ell`$ distinct positive integer labels $`p\asymp_*P`$ for which $`p x`$ modulo one lies in a chosen bin. The bins are a fixed set of $`\lesssim h\ell^2`$ members of a partition of the circle into equal intervals of width $`\asymp_*1/Y`$.

**Lemma 3.** On these hypotheses $`\ell\lesssim1`$.

**Proof of Theorem 1 given Lemma 3.** Use [the one-list argument](../branch-paths/README.md#2-graph-form) with Lemma 3 here as graph input. In detail, the [verification of its one-list bounds](../dense-completion/README.md#3-the-one-list-estimates) uses graphs with $`[h]=\nu-1`$ for $`1<\nu\le\mu`$ and $`0<[P]\le\alpha`$. These fit the new parameters by the hypotheses of Theorem 1. All strict comparisons in the reductions before and after the graph use $`\alpha<1/2`$, so the same proof gives the two inputs to [the conditional range theorem](../relative-heights/inputs.md#3-conditional-range).

## 3. Proof guide

1. [Normalize the multiplier graph](setup.md) by minimizing the label scale and maximizing the degree exponent there. A short-factor argument leaves one large prime per label. For degree below full, entropy supplies a family of pairs with few edges in each prescribed rational class.
2. [Project to larger bins](bins.md) for the product of two labels at a row. There can now be many possible integer branches at one auxiliary prime. We keep separate vertices for them, with a degree chosen after splitting.
3. [Count longer paths](paths.md). Between fixed endpoints each path gives a projective point. For each possible choice of the starting branch at an auxiliary label we recover the full path including its branches up to subpower multiplicity.
4. [A determinant calculation](lines.md) uses only one branch choice per point and prime. After finding ordinary lines, restore all the incidence counts. This uses the multiplicity bound for the number of representatives of one prescribed residue direction.
5. [Rational assignments](assign.md) that propagate along the path now give exact consistent values at both bins of a pair. This contradicts the entropy exclusion below full degree. At full degree, [paths at a fixed denominator](finish.md) contradict (1).

## 4. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

[The checks](check.py) exercise 630 paths of lengths six to fourteen, 74,340 prescription tests including 40,320 failures charged to endpoint denominators, 13,104 rational assignments to both bins and 1,260 fixed-denominator paths. They also verify the exponents at 1,008 scale choices. The proofs above cover the general statements.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
