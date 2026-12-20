# Extracting a large sum of bounded rank

[Theorem and proof guide](README.md) · [The lift](lift.md)

## 1. Triple counts

Suppose for a contradiction we have $`\asymp_* P^2`$ sublattices as in [Theorem 1](README.md#1-statement), discarding any excess. Put $`S=P^g,\ n=P^{g+2/3}`$. For each lattice use the full section

```math
E_L=K\cap L.
```

It spans three dimensions by the triple condition. Thus for $`t\ge1`$

```math
|tK\cap L|\lesssim t^3 S.
\tag{2}
```

Indeed the three independent vectors in the section give a covering by translates of $`3K`$ by this lattice. A fundamental domain inside $`3K`$ can be obtained by taking nearest points in the norm with unit ball $`K`$, breaking ties by a fixed translation-invariant ordering of lattice points. Compare volumes in $`(t+3)K`$ and use $`\det L=p\det\Lambda`$.

Call an ordered triple **good** if it is independent over the reals with each pair independent modulo $`p`$. We are given $`\gtrsim S^3`$ good triples per section. Even among real independent triples of rank two modulo $`p`$ with some pair possibly dependent modulo $`p`$, the same triple of $`Y`$ can count for only $`O_g(1)`$ sublattices. Its determinant in lattice coordinates is a nonzero integer of magnitude $`\lesssim P^{1+g}`$ by the volume of the simplex with fourth vertex the origin. The prime must divide this determinant. For any such prime the residue span determines the sublattice. Consequently $`|Y|^3\gtrsim P^2 S^3`$ and $`|Y|\asymp_* n`$.

## 2. Bounded sums

For any fixed $`k`$ and any $`k`$ of our sublattices, allowing repetitions, we have

```math
|Y+E_{L_1}+\cdots+E_{L_k}|\lesssim n.
\tag{3}
```

For each $`L`$ take a maximal disjoint family of translates of $`Y_L`$ by elements of $`E_L`$. By (2) with $`t=2`$ there are $`\lesssim 1`$ such translates. Maximality covers $`E_L`$ by that many translates of $`Y_L-Y_L\subset Y-Y`$. Now apply the Plünnecke–Ruzsa inequalities to $`Y`$ with doubling $`P^{o(1)}`$. Concretely, for fixed nonnegative $`a,b`$, the sum of $`a`$ copies of $`Y`$ minus $`b`$ copies has size at most $`(|Y+Y|/|Y|)^{a+b}|Y|`$.

Pass to a subsequence on which for every fixed $`k\ge1`$

```math
F_k=\lim \log_P\max_{L_1,\ldots,L_k}|E_{L_1}+\cdots+E_{L_k}|
```

exists. By (3) this increasing sequence is bounded by $`g+2/3`$. As the harmonic series diverges, there exist a fixed $`k`$ and a fixed $`\eta>0`$ such that

```math
F_{k+1}-F_k<\eta,\qquad
(3k+3)\eta<\min(\delta,g,1)/1000.
\tag{4}
```

Choose maximizing sections at this $`k`$ and put $`C=E_{L_1}+\cdots+E_{L_k}`$. In particular $`C=-C`$ and $`|C+E_L|\le P^\eta |C|`$ for all $`L`$ eventually.

## 3. Counting differences in the same section

Fix $`L`$. Take the set $`F`$ of members of $`Y_L`$ that start at least half the average number of good triples. Then $`|F|\gtrsim S`$ and each starts $`\gtrsim S^2`$ good triples, by (2) and the lower bound on good triples. By Cauchy–Schwarz,

```math
\sum_u |F\cap(u+C)|^2
  \ge P^{-\eta}|C|\,|F|^2,
```

since $`|F-C|\le P^\eta |C|`$. A given ordered pair counts at most $`|C|`$ times, so $`\gtrsim P^{-\eta} S^2`$ ordered pairs in $`F`$ have difference in $`C-C`$. We may drop proportional pairs by the saving $`P^{-\delta}`$ on a real line.

For each remaining pair $`y,y'`$, we have $`\gtrsim S`$ choices of $`z\in Y_L`$ making the triple real independent and of rank two modulo $`p`$. Indeed in every good triple starting at $`y`$, at least one of its partners lies outside the real span of $`y,y'`$ and gives an independent residue pair with $`y`$. Each such partner occurs at most $`2|Y_L|`$ times. This works even when $`y,y'`$ have dependent residues. The bounded multiplicity gives

```math
P^{-\eta}P^2 S^3\lesssim |Y|^2 |C-C|.
```

Here one chooses the first and third entries freely and the difference of the first two from $`C-C`$. Each full section has bounded doubling, since the lattice points of $`2K`$ in any one residue class modulo $`4L`$ inject into $`E_L`$ by subtracting a representative and dividing by four. For the sum $`C`$ the same argument in the product lattice gives $`|C-C|\le4^{3k}|C|`$: fix one representation by elements of $`2K\cap L_i`$ for each sum, group by the $`k`$ residues and subtract and divide by four within each group. Thus

```math
|C|\gtrsim P^{-\eta}n.
\tag{5}
```

Choose $`u_1,u_2,u_3`$ independently and uniformly in $`Y-C`$, of size $`\lesssim n`$ by (3). Each good triple has probability $`\gtrsim P^{-3\eta}`$ of having its $`i`$-th point in $`u_i+C`$ for each $`i`$, by (5). Put $`U=\bigcup_i(u_i+C)`$. The expected count summed over the lattices is $`\gtrsim P^{2-3\eta} S^3`$. By (2) and the number of lattices, some choice gives at least $`P^{2-4\eta}`$ lattices each with

```math
\#\{\text{good triples in }Y_L\cap U\}\ge P^{-4\eta}S^3.
\tag{6}
```

Retain these lattices and points. We have $`u_i\in(k+1)K\cap\Lambda`$ for each $`i`$.
