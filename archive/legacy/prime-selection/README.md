# Selecting prime factors of small hitting defects

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose $`V`$ is a set of at most $`N`$ positive integer speeds, with no restriction on their sizes. A hit at time $`t`$ means $`\|vt\|\le 1/N`$ for a speed $`v`$, where $`\|\cdot\|`$ denotes distance to an integer. For uniform $`t`$ modulo one put

```math
p(U)=\Pr(\text{no hit from }U),\quad
P=p(V),\quad u(P)=1/\log(2+1/P),\quad u(0)=0.
```

Use the same $`N`$ on all sublists.

For a positive integer $`Q`$ the defect $`D_v=Q/\gcd(Q,v)`$ is the denominator of $`v/Q`$ in lowest terms. The earlier [defect cutoff](../defect-cutoff/README.md) bounds the cost of requiring $`D_v\le R`$ on hitting speeds. With $`T=\log R`$, its error in addition to $`O(u(P))`$ decays faster than every negative power of $`T`$. Here we obtain a bound of the form

```math
\exp\left(-c\frac{(\log T)^2}{\log\log T}\right)
```

and allow the conditions on $`Q`$ and the speeds to count shared centers.

## 1. Simultaneous restrictions

For $`S\subseteq V`$ put $`\ell_z(S)=2/(Nv)`$ at a center $`z`$ modulo one whose least speed in $`S`$ is $`v`$, meaning $`vz\in\mathbb Z`$. Put $`\ell_z(S)=0`$ if $`S`$ has no such speed. Use the lengths

```math
M(S)=\sum_z\ell_z(S),\qquad
C_b(V,S)=\sum_{z:\,b\ell_z(S)<\ell_z(V)}\ell_z(V).
```

The sums use distinct centers. A speed of $`S`$ within a factor $`b`$ of the slowest speed at a center gives that center full credit.

**Theorem 1.** There is an absolute $`\delta_0>0`$ with the following property. Fix $`b\ge1`$. Let $`B_*>0`$ and let $`Q`$ be the least common multiple of a finite family of integers $`q\ge1`$, allowing the empty family with $`Q=1`$. Suppose

```math
C_b(V,\{v\le B_*\})\le1+\delta_0,\qquad
C_b(V,\{v:q\mid v\})\le1+\delta_0\qquad\text{for each }q,
```

where all sets of speeds are taken inside $`V`$. For all sufficiently large $`N`$ and $`T=\log R`$ sufficiently large, put $`A=\log T`$ and $`B=\log A`$. Then

```math
p(\{v:D_v\le R,\ v\le R B_*\})
  \ll_b u(P)+\exp\left(-\frac{A^2}{4000B}\right). \tag{1}
```

The speed condition may be dropped by taking $`B_*`$ larger than all speeds. In particular (1) applies when at most $`(1+\delta_0)N/2`$ speeds fail each condition, since $`C_b(V,S)\le2|V\setminus S|/N`$.

**Proof.** Use $`\delta_0`$ from [the simultaneous restrictions with shared credit, Theorem 2](../weighted-returns/README.md#3-simultaneous-restrictions). There exist a fixed integer $`D\ge2`$ and $`c_0>0`$ depending only on $`b`$ such that for all sufficiently large $`N`$ with $`P\le c_0`$, more than $`.51N`$ speeds satisfy both

```math
(Q/\gcd(Q,D!))\mid v,\qquad v\le D B_*.
```

Otherwise one could take $`N,D\to\infty`$ and $`P\to0`$ with at most $`.51N`$ such speeds. These speeds almost cover by the cited theorem at the two losses $`D!,D`$, contradicting the [positive miss for $`.51N`$ speeds](../uniform-turnover/transfer.md#1-a-common-comparison).

Consequently $`Q'=Q/\gcd(Q,D!)`$ has fewer than $`.49N`$ nonmultiples. Use [the selection estimate](closure.md) at $`Q'`$ with $`\delta=.02`$ and relaxation $`R/D!`$. The original defect divides $`D!`$ times the defect at $`Q'`$. Apply [the quantitative speed cutoff](../center-frequency/quantitative-scales.md#2-a-count-cutoff-beyond-half) to the resulting sublist, retaining speeds at most $`(R/D)D B_*`$. It still has fewer than $`.49N`$ speeds above $`D B_*`$. That cutoff costs at most a constant multiple of the current miss plus an error exponentially small in $`\sqrt{T\log T}`$. The bounded changes to $`T`$ fit within the factor two margin in the exponent. Larger values of $`P`$ need only a larger implied constant. This proves (1).

## 2. Conditional form

For arbitrary $`Q`$ let $`F`$ be any event measurable in $`Qt\bmod1`$. Write $`p_F(U)`$ for the probability that $`F`$ holds and all labels of $`U`$ miss. These are joint probabilities, with $`P_F=p_F(V)`$.

**Theorem 2.** Suppose $`M(V\setminus Q\mathbb Z)\le1-\delta`$ with $`0<\delta<1`$ fixed. Then for sufficiently large $`T`$,

```math
p_F(\{v:D_v\le R\})\ll_\delta
u(P_F)+\exp(-A^2/(2000B)).
```

Moreover if all primes of $`Q`$ are at least $`Y\ge2`$, then for every $`0<\gamma<1/2`$,

```math
p_F(V\cap Q\mathbb Z)\ll_{\delta,\gamma}
u(P_F)+Y^{-\gamma}.
```

Here the [sharpness example for arbitrary events](../defect-cutoff/sharp.md) still applies to the term $`u(P_F)`$. Its raw outside mass is at most $`1/2`$. Whether that loss is needed for actual miss events remains open.

## 3. Proofs and checks

* [Selecting frequent primes](closure.md) proves the product estimate under a bound on the number of nonmultiples of $`Q`$. Each omitted speed has many prime factors of its defect shared by few selected labels. The two terms of the [weighted projection estimate](../wide-grids/projection.md) allow summation over all choices of these factors. A polynomial dominating each miss indicator permits different tests for the groups without a sum of approximation errors.
* [The separate comparison](separation.md) records this last step as an inequality for two arbitrary lists. It applies an election across all the groups and uses the actual interval mass.
* [The conditional proof](events.md) gives Theorem 2. A random threshold bounds the excess mass from separate elections in groups of speeds. The comparison then applies after requiring $`F`$ in every miss test.

Run the following with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_selection.py
python3 -IB check_threshold.py
```

[The selection check](check_selection.py) tests the insertion rule and the polynomial construction on finite product spaces. [The threshold check](check_threshold.py) enumerates all threshold cells on sample moduli and compares the excess merged mass with its upper bound by the numerator prime factors. The scripts use only the standard library.
