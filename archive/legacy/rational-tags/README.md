# Rational assignments at unrestricted common neighbors

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a graph of prime multiples, a second prime can act on a row without belonging to its assigned list. The resulting common-neighbor counts matter at the limiting scale of [Parallel Classes](../parallel-classes/README.md#2-applications). We bound some of these counts using only information on the unrestricted edges. The main step is to propagate a rational value through two alternating products. This makes the value at an original row independent of the prime used to recover it.

## 1. Two levels of bins

Let $`P\to\infty`$. The notation $`\lesssim,\gtrsim,\asymp_*`$ allows uniform factors $`P^{o(1)}`$. A count retains its exponent if it keeps at least a $`P^{-o(1)}`$ fraction. All cardinalities and scales are polynomial in $`P`$, and we may pass to subsequences. Put

```math
\begin{gathered}
8/3\le k\le3,\qquad 1/4\le t\le1/3,\qquad
K\asymp_*P^k,\quad \ell\asymp_*P^{1-t},\quad R=K(\ell/P)^2,\\
Q\asymp_*P^{k-1/3},\qquad Y=P Q,\qquad X=P Y,\qquad T=P X.
\end{gathered}
```

Use representatives in $`[0,1)`$ for the circle and write $`\|\cdot\|`$ for distance to the nearest integer. Every label is a prime $`\asymp_* P`$. A set of points at resolution $`H`$ has mutual distances $`\gtrsim1/H`$. A bin is represented by its center.

* Start with $`\lesssim K`$ rows $`x`$ at resolution $`X`$ and $`\lesssim R`$ bins $`b`$ at resolution $`Y`$. Original edges $`(x,p,b)`$ satisfy $`\|p x-b\|\lesssim1/Y`$. There is at most one edge per row and label, with $`\lesssim\ell`$ edges per row and $`\lesssim P^t`$ per bin and label.
* At each of $`\lesssim R`$ product bins $`z`$ at resolution $`Q`$ take $`\lesssim P`$ vertices $`a=(r,b)`$ with $`\|r b-z\|\lesssim1/Q`$, with $`\lesssim1`$ choices at fixed $`z,r`$.
* Take an auxiliary set of bins $`y`$ at resolution $`Y`$. At any $`z`$ an unrestricted neighbor $`(p,y)`$ of $`a=(r,b)`$ has $`p\ne r`$ and a witnessing original edge $`(x,p,b)`$ with $`\|r x-y\|\lesssim1/Y`$. The label $`r`$ need not be selected at $`x`$.

Use any set of these adjacencies and keep a witness per adjacency. Suppose the number of vertices $`a`$ at given $`(z,p,y)`$ is $`\lesssim P^c`$. Across all witnesses let $`M(y)`$ count distinct $`(x,r)`$ at $`y`$. Assume

```math
M(y)\lesssim P^{c'},\qquad t\le c\le c'\le1,
  \qquad c'-c\le1/3-t. \tag{1}
```

Consider $`\asymp_* R P^{2-D}`$ different ordered triples $`v=(z,a_1,a_2)`$ with $`r_1\ne r_2`$. Each has $`\asymp_*P^\rho`$ common unrestricted neighbors, where

```math
\rho=t+c+D,\qquad D\ge0. \tag{2}
```

One may count a chosen subset of the common neighbors. Suppose the ordered systems $`(r_1,r_2)`$ in use number $`\asymp_*P^{2-e}`$, each with $`\asymp_*R P^{-D+e}`$ triples $`v`$. Then $`0\le e\le D`$ since $`b_1`$ leaves subpower choices of $`z`$ and $`b_2`$ in each system. This uniformity can be obtained on a dyadic band preserving the exponent of the triple count.

## 2. A restriction on the exponents

**Theorem 1.** Under these hypotheses the following strict inequalities cannot hold together.

```math
c+3t+2D-e>4/3,\qquad
\rho>t+1/2,\qquad t+\rho+2c>13/6. \tag{3}
```

**Corollary 2.** In particular

```math
c\le\max\{4/3-3t,13/18-2t/3\},\qquad
c'\le\max\{5/3-4t,19/18-5t/3\}. \tag{4}
```

Indeed $`13/18-2t/3\ge1/2`$. Exceeding the first bound in (4) implies (3) by (2) and $`D\ge e`$. Use (1) for the second. At $`t=1/3`$ both upper bounds equal $`1/2`$.

The hypotheses apply to [Finer Rows, Graphs §§1–3](../finer-rows/graphs.md#1-two-sets-of-neighbors) at $`\beta=1/3,\ \sigma=0`$ in the stated ranges. Use the counts (8), (10), (11) there and the common band of system sizes, before specializing to just one system. The result is conditional on reaching these counts. It applies also to limits with these exponents when all uniform losses are subpower.

[Branches](branches.md) uses four steps in the unrestricted graph and [Clique Rows](../clique-rows/README.md) to assign rational values. [The denominator bound](budget.md) uses the aggregate over the systems to obtain a unique assigned rational at each retained row. [Choosing pairs again](closure.md) gives the contradiction, allowing an entirely different distribution of product bins in the new choice.

## 3. Finite checks

Run the [arithmetic checks](check_tags.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_tags.py
```

* On 5,500 simultaneous lifts the script tests 16,500 rational assignments. Across both positions it finds 12,584 instances of a reduced denominator smaller than the starting $`d`$ and 9,128 negative values in (11).
* There are 7,536 four-edge paths and 392 triples of denominator and endpoints. Every triple occurs on multiple paths. There are 4,429 pairs of residues solving the corresponding congruences.
* With the denominators, grid and tolerance varied over 5,776 tests, the ambiguity count uses 10,312 nonzero determinant values summed over the tests. It counts 38,692 ordered pairs of fractions with a common grid point, including grid-point multiplicity. There are 1,478 such pairs with noncoprime denominators before including that multiplicity.
* In 16,452 product tests there are 11,128 original assignments outside $`[0,1)`$ across the two positions. The script checks 5,482 classes $`(z,g)`$ and 106,599 common vertices counted over unordered pairs of distinct classes. The largest number of bins at fixed product cell, prime and residue is six.
* On a mesh of 20,601 exponent tuples with $`\rho\le1`$, the three strict tests hold in 3,737 cases, including all 1,662 violations of the bound on $`c'`$ in (4) at the largest allowed $`c'`$ in (1). In 326 cases the least of the three margins is zero.

These are diagnostics for the identities and exponent comparisons. They do not establish the asymptotic theorem.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
