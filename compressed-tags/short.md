# A graph at the square scale

[Main results and proof index](README.md)

Use $`\lesssim,\gtrsim,\asymp_*`$ with uniform subpower losses as $`N\to\infty`$. All parameters are polynomial. At resolution $`1/X`$ with size parameter $`K`$, the **assignment bound** on a set of rows means the following. For some fixed $`c>0`$, for any finite family of pairs $`(q,U)`$ with $`q\ge1`$ integral and $`U\ge1`$ real, the number of rows $`x`$ lying in

```math
\mathcal C_X=\bigcup_{(q,U)}\bigcup_{a\in\mathbb Z}
\{x:\|x-a/q\|\le U/X\}
```

is at most $`\lesssim N^{-c}(K+\sum q U)`$. We use $`\|s\|`$ for distance to the nearest integer.

## 1. The graph lemma

Suppose $`1\le P\le N^{3/8-\epsilon}`$ for fixed $`\epsilon>0`$. Take $`\asymp_* K`$ rows on the circle with spacing $`\gtrsim1/X`$ and the assignment bound, with

```math
K=P^2,\quad Y=N,\quad X=P Y.
```

From a partition into equal bins of width $`\asymp_*1/Y`$, select $`\lesssim\ell^2`$ bins with $`1\le\ell\lesssim P`$. Suppose each row admits $`\gtrsim\ell`$ distinct positive integers $`p\asymp_*P`$ with $`p x`$ in a selected bin.

**Lemma 1.** Then $`\ell\lesssim1`$.

We use [Active Lifts](../active-lifts/README.md#1-results) with its row count exponent $`k`$ equal to two. This is a change in the allowed range of $`P`$ for this value of $`k`$. We need only its high-degree construction, since in the complementary range we can count pairs of edges through a row directly.

## 2. Primes and the two ranges

Suppose along a subsequence $`\ell`$ grows by a fixed power. Minimize $`\lim\log_N P`$ over such counterexamples at fixed assignment exponent, fixed $`\epsilon`$ and fixed positive lower bound on $`\lim\log_N\ell`$. This is attained by [diagonal selection](../dense-completion/entropy.md#1-two-minimal-exponents) with $`h=1`$. Put

```math
\nu=\lim\log_P N,\quad\beta=3-\nu<1/3,\qquad
\lambda=P/\ell,\quad t=\lim\log_P\lambda,\quad R=\ell^2.
```

Use subsequences throughout and limiting exponents to base $`P`$. Keep $`\asymp_*\ell`$ labels at each row by discarding extras.

Apply the common-divisor and small-factor steps of [Prime Paths, Setup §1](../prime-paths/setup.md#1-degree-and-prime-factors). As explained in [Active Lifts, Normalization §1](../active-lifts/normalize.md#1-fixed-hypotheses-first), these work at $`h=1`$. Here are the scale checks.

* The common-divisor compression uses $`K/Y=P^2/N`$ saving a power. If a common scale $`D`$ of divisors grows by a power and at $`\gtrsim K`$ rows a divisor at this scale divides $`\gtrsim\ell`$ labels apiece, compression gives the same data at $`P/D`$ with $`K/D^2`$ rows. The assignment exponent persists and minimality rules this out.
* At a first factor scale $`D`$ with $`0<\lim\log_P D\le.6`$, the intermediate projection uses $`K P/X=P^2/N`$ saving a power and the [Dense Completion graph lemma](../dense-completion/README.md#1-a-graph-lemma) uses $`h'=K/D^2`$ growing by a power, $`N'=D X/K`$, $`D^3/N'\lesssim P^{2.2}/N`$ saving a power. These are exactly the comparisons in the cited small-factor step. Thus the multipliers have a prime factor of subpower cofactor after negligible deletions.
* Pass to primes with one common cofactor on a subpower fraction of edges and replace the rows by their multiples by this cofactor. Spacing, assignment and the original degree scales persist at subpower precision after pruning. At fixed bin and label we can require multiplicity $`\lesssim\lambda`$ by the centered projection estimate as there.

Suppose $`t>0`$ and $`2t>\beta`$. Use [Terminal Tags, Theorem 1](../terminal-tags/README.md#1-a-graph-statement) at input and output resolutions $`1/X,1/Y`$ with $`J=K`$, $`D=P`$, $`B=\ell`$, $`W=R`$, up to subpower factors. Indeed $`W/D^2=P^{-2t+o(1)}`$ and $`W D/Y=P^{\beta-2t+o(1)}`$ both save powers. To impose the dyadic prime range, choose a common dyadic band retaining $`\gtrsim K\ell`$ edges and use its lower end for $`D`$, scaling $`B`$ by $`D/P`$ and using $`D Y\asymp_* X`$ for the resolution parameter. Such a subpower change preserves the assignment bound by enlarging the widths. We have the prohibited number of edges.

Thus $`0\le 2t\le\beta_+=\max(0,\beta)`$, in particular $`t<1/6`$. For a label $`r`$ at $`x`$ and its bin $`y`$ write $`r x-y=I+O(P^{o(1)}/Y)`$ for real representatives in $`[0,1)`$. A class at $`y`$ for a rational $`f`$ of height at most $`P^{1000}`$ specifies $`f\equiv-I\bmod r`$ with unit denominator. Use the [pair selection](../active-lifts/normalize.md#2-pairs-and-classes) to get $`\gtrsim R P^2`$ pairs of distinct labels at rows, with first label $`r`$ at bin $`y`$ and second label $`q`$ at bin $`b`$. If $`t>0`$, at fixed $`y,q,f`$ there are fewer than $`P^{1-\xi}`$ pairs having first edge in that class, with some fixed $`\xi>0`$. The selection uses $`2\xi<1-t`$ and $`2+n^2\xi<nt`$, possible with $`n`$ fixed large before choosing $`\xi`$. When $`t=0`$ take all pairs.

## 3. High degree

Use [Active Lifts, High degree §§1–2](../active-lifts/dense.md#1-paired-edges-at-full-count), with the following verifications. Pair at common $`y,q`$ and distinct first labels $`r_1,r_2`$, giving $`\gtrsim R P^3`$ tuples. This count uses just Cauchy on $`y,q`$ and the multiplicity bound $`\lesssim\lambda`$ at fixed $`y,r,q`$. Lift the two rows in each system $`r_1,r_2`$ by the [common lift](../active-lifts/systems.md#1-the-vertices). The new rows have local count $`\lesssim1`$ at resolution $`1/T`$, $`T=P X=P^{5-\beta+o(1)}`$, the right vertices at $`1/X`$. The integer branch identities use $`P/Y`$ saving a power. As there we obtain degree exponents $`j,\rho`$ on the two sides and left count exponent $`s`$ in a system with

```math
s\le2,\qquad j\ge1-2t,\qquad
\rho\ge1-\beta_++2t.
```

Indeed the bound on right vertices across systems uses $`1+RP/Y\lesssim P^{\beta_+-2t}`$. All estimates within a retained system apply uniformly, by choosing a system with worst loss.

For [Candidates §§1–4](../active-lifts/candidates.md) take the same graph in both positions. The multiplicity at a fixed right vertex and label saves a power by $`\rho>t`$. We have

```math
g=2(j+\rho)-s\ge2-2\beta_+>\max(0,1+\beta).
```

Hence $`P^4/T`$ and $`(P^6/T)P^{-g}`$ save powers. The size bound at (11) there is $`W\lesssim P^{4-g}`$, so

```math
W^2/T\lesssim P^{-1+5\beta_+}\lesssim P^{2/3}.
```

In particular $`\omega=0`$ suffices in the candidate count. Thus we get one rational per lifted vertex with the exact equation and branch congruence on a subpower fraction of edges.

Return by [High degree §§3–4](../active-lifts/dense.md#3-class-sizes-at-the-second-bins). For clarity use $`P^{2/3+2t}`$ as threshold for the size of a large class, strictly below the exponent $`\rho`$. This is allowed since $`2/3+2t<1`$. At each second bin there are $`\lesssim P^{1/3-t}`$ such classes by their subpower pair intersections and $`1+t<2(2/3+2t)`$. The resulting ambiguity costs $`\lesssim R P^{2/3-2t}P^2`$ tuples, negligible. The further cost for removing first labels dividing denominators of one of the possible values at their row uses $`\ell/P^j\lesssim P^t`$ and $`3t<1`$. We still have $`\gtrsim R P^3`$ tuples with the assignments. If $`t>0`$, the fixed $`y,q,f`$ exclusion rules them out. If $`t=0`$, the return uses only polynomial heights and [Prime Paths, Finish §2](../prime-paths/finish.md#2-a-path-count-without-initial-closeness), where the path length can be any sufficiently large fixed integer. It contradicts the assignment bound. This proves Lemma 1.

## 4. Replicating all branches

**Lemma 2.** Keep the hypotheses of Lemma 1 but allow $`0<h\lesssim1`$ with $`P/(Nh)`$ saving a fixed power. Put $`K=h P^2`$, $`Y=Nh`$, $`X=P Y`$, change the row count to $`\asymp_*K`$ and the permitted output count to $`\lesssim h\ell^2`$. Use the assignment bound at these $`X,K`$. Then again $`\ell\lesssim1`$.

Let $`R=\lceil1/h\rceil`$. Replace every row and every selected bin by its $`R`$ preimages under multiplication by $`R`$ on the circle. The resolution parameters and size bounds all increase by $`R`$ since the spacings and bin widths are divided by $`R`$. Each original label at a row works on every new row over it, by commutation of integer multiplication. Since $`R h\asymp_*1`$ these are the data of Lemma 1 once we transfer the assignment bound.

Use a family $`(q,U)`$ at resolution $`1/(R X)`$, writing $`S=\sum q U`$. It suffices to consider $`S\le R K N^{c_1}`$ for a sufficiently small fixed $`c_1>0`$, since otherwise the trivial count $`\lesssim R K`$ suffices. In particular

```math
qU/X\le R K N^{c_1}/X
  \lesssim N^{c_1}P/(Nh)
```

saves a power for this choice. Group the family according to $`d=(q,R)`$. At a covered lift $`(x+j)/R`$, with $`x`$ an original row and $`0\le j<R`$, we have

```math
|q x+qj-Ra|\le qU/X
```

for some integer $`a`$. Thus $`x`$ is covered by $`(q/d,U)`$ at resolution $`1/X`$. For fixed $`q,U,x`$, at most $`d`$ indices $`j`$ work since $`Ra-qj`$ is determined.

A row can meet many pairs in the same group. To account for this let $`M_x`$ count the covering pairs $`(q/d,U)`$ for $`x`$, counting indices of pairs in the group of $`d`$. The number of covered lifts of $`x`$ from this group is at most $`\min(R,d M_x)`$. Keep each of those compressed pairs independently with probability $`d/R`$, using one random family for all rows. Then

```math
\Pr(x\ \text{covered})=1-(1-d/R)^{M_x}
  \gg\min(1,d M_x/R).
```

The expected assignment cost at the original scale is $`\sum_{(q,R)=d} qU/R`$. Apply the original assignment bound and multiply by $`R`$. This group covers at most

```math
\lesssim N^{-c}\left(R K+\sum_{(q,R)=d} qU\right)
```

new rows. Sum over the subpower number of divisors of $`R`$. This proves the required assignment bound after decreasing the exponent to $`\min(c,c_1)`$ and allowing subpower adjustments. Lemma 1 proves the result.
