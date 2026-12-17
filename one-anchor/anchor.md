# Reduction to three primes in each multiplier

[Main results and proof index](README.md)

Use the [weighted graph](README.md) and [the lemma excluding a specified own coefficient](no-own.md). The two caps are at $`x,y`$ on $`c`$ and at $`x,z`$ on $`b`$. The anchor coefficient $`a`$ may vanish, the two other speeds may have an arbitrary common factor after dividing out $`G`$, and parallel edges are allowed. We require neither primitive coefficients nor a weight bound at $`y,z`$. The upper bound $`|a|\le N^{\alpha+o(1)}`$ is used, as are the common speed and gcd hypotheses there.

**Theorem 1.** For every large graph of this kind, with $`\mu>5/2`$ and limiting height $`\alpha>0`$, the largest prime factors of $`|b|,|c|`$ each have limiting exponent at least

```math
\alpha-L=\mu-1-\alpha,\qquad L=2\alpha+1-\mu\ge0.
```

The conclusion means that a fixed positive gap below this bound on either side is impossible on any large family, even on a subsequence. There is no such assertion about $`a`$.

We show that a violation forces both multipliers to be products of three primes up to subpower factors. At a fixed $`x,y`$ any two of the primes in $`c`$ then determine one prime in $`b`$ up to subpower lists. The assignments in the reverse direction at $`x,z`$ match the first ones after indexing the primes. [Resampling](arrays.md) will exclude this configuration. We use [the divisor bounds in §4 of the exclusion proof](no-own.md) and [the height check in §1 of the iteration](../prime-cells/iteration.md).

## 1. The prime factors of an exceptional multiplier

The inequalities $`3/4<(\mu-1)/2\le\alpha\le1`$ follow from [the divisor bounds](no-own.md). Write

```math
h_0=1-\alpha,\quad \rho=\mu-5/2,\quad
J=\alpha+2-\mu,\quad
\Delta=\alpha-2L=3h_0+2\rho>0.
```

Then $`L<1/2<\alpha-L`$ and $`J<\alpha-L`$. Call a multiplier exceptional if its largest prime factor stays a fixed exponent gap below $`\alpha-L`$. We use dyadic restrictions to fix limiting exponents as needed.

Suppose $`c`$ is exceptional. By the absence of balanced splittings in [the divisor bounds](no-own.md), every divisor of $`|c|`$ has exponent at most $`L`$ or at least $`\alpha-L`$. We may apply this to any subsequently chosen divisor on any large restriction. Each prime factor has exponent at most $`L`$. The square deletion by the opposite cap allows us to take all prime factors of fixed positive exponent to multiplicity one.

For clarity, take the bounded list of prime factors above $`N^{\Delta/2}`$ and pass to their limiting exponents. Keep those of exponent at least $`\Delta`$, calling the set $`\mathcal P`$. The remaining prime exponents are uniformly bounded strictly below $`\Delta`$. Multiplying by these remaining primes successively cannot take a divisor of exponent at most $`L`$ to one of exponent at least $`\alpha-L`$. Otherwise take the first partial product above $`L+\Delta/2`$ on the exponent scale, and take limits for that product and its predecessor. The gap implies an increment of at least $`\Delta`$, impossible.

Call a subset of $`\mathcal P`$ small if its product has exponent at most $`L`$, and large otherwise. Exactly one of each subset and its complement is small. If both were small, adjoining all omitted prime factors to one side would preserve smallness and give $`\alpha\le2L`$. If both were large, their combined exponent would be at least $`2(\alpha-L)>\alpha`$. All singletons are small and the entire set is large. A minimal large subset is proper since removing any one prime leaves a large product. For two distinct minimal large subsets the exponents of both products are strictly between $`L`$ and $`\alpha`$, and their intersection is small. Their union therefore has exponent $`\alpha`$ by (1) in [the divisor bounds](no-own.md).

The complementary maximal small subsets are pairwise disjoint, and cover $`\mathcal P`$ since each singleton is small. There are at least three, since two small complementary subsets are impossible. Any two primes in distinct parts form a large pair, so all remaining primes lie in one part. A fourth part would leave two parts in that complement. With three parts, an extra element in any one of them gives the same contradiction on choosing the pair to meet that part. Hence there are exactly three singleton parts. The union property also shows that the omitted cofactor has exponent zero. Hence

```math
|c|=s_c P_1P_2P_3,\qquad [s_c]=0,\qquad
\Delta\le u_i=[P_i]\le L,\qquad \sum_i u_i=\alpha .\tag{1}
```

In particular $`\alpha\le3L`$, or $`5\alpha\ge3(\mu-1)>9/2`$, so $`\alpha>9/10`$.

## 2. Assignments of the other primes

Write $`d_i=P_jP_k`$ whenever $`\{i,j,k\}=\{1,2,3\}`$. These divisors have exponents $`\alpha-u_i\ge\alpha-L>L`$. By [the divisor bounds](no-own.md), choose $`B_i\mid |b|`$ specified by $`x,y,d_i`$ with

```math
u_i-h_0\le [B_i]\le J.
```

For $`i\ne j`$ their overlap is specified by $`x,y,P_k`$ on a further large family by [Rule 2](../high-primes/main.md), using the cap at $`x,y`$ on $`c`$. Thus $`[(B_i,B_j)]\le L-u_k`$. Therefore

```math
[\operatorname{lcm}(B_i,B_j)]\ge\alpha-2h_0-L=J+2\mu-5>J\ge L.
```

If $`b`$ had its required large prime, each $`B_i`$ would lie in the cofactor since $`J<\alpha-L`$, impossible. Thus $`b`$ is exceptional as well after passage to exponents and has the three-prime description (1).

Removing from $`B_i`$ the lcm of its overlaps with the other two leaves an exponent at least

```math
u_i-h_0-(L-u_j)-(L-u_k)=\Delta-h_0>0.
```

Thus each of the three assignments contains a prime of $`b`$ absent from the other two. There are exactly three primes of positive exponent, so each assignment contains exactly one of them. We use the labels

```math
|b|=s_b Q_1 Q_2 Q_3,\qquad [s_b]=0,\qquad
v_i=[Q_i]\in[\Delta,L],\qquad v_i\ge u_i-h_0.
```

We have on a further large family

```math
Q_i\ \text{specified by } x,y,P_j,P_k .\tag{2}
```

The specification uses the product $`d_i`$, and conversely the ordered indices cost at most a constant given the product. Neither $`x,y,P_j`$ nor $`x,y,P_k`$ specifies $`Q_i`$ on any large restriction, since $`v_i+u_j\ge\alpha-L-h_0>L`$ and likewise for $`k`$. This uses the upper bound $`L-[d]`$ from [the divisor bounds](no-own.md). In particular neither $`Q_j`$ nor $`Q_k`$ can be specified by $`x,y,d_i`$, by Rule 2 and their own specifications in (2). All statements have the symmetric versions at $`x,z`$ obtained by interchanging the two multipliers. The resulting reverse assignment may initially use a different permutation.

## 3. A maximal height and pair projections

If a counterexample exists at some fixed limiting $`\mu>5/2`$, choose one with maximal limiting $`\alpha`$ at this $`\mu`$, keeping any fixed polynomial bound on the original speeds. This is legitimate by taking a diagonal subsequence among the large graph sequences whose limiting heights approach the supremum. First apply §§1–2 in each sequence so that both largest prime exponents are $`\le L<1/2`$. The gap to the required exponent is then bounded away from zero uniformly since $`\alpha-L\ge\mu-2>1/2`$. For each successive height take an index large enough to make all subpower errors, exponent errors and the weight exponent loss tend to zero along the diagonal. Take limits for the three speed exponents relative to $`M`$ as well. If the diagonal limit for the anchor is negative, the anchor was slow in all sufficiently late sequences and the other two speed exponents tend to zero. All graphs built below use the same speed sets and bounds. Reapply §§1–2 to this chosen graph.

Take common signs, absorbing the sign of $`c`$ so that $`c>0`$. Restrict to common dyadic speed bands. We can make $`G`$ a single value at each $`x,y`$ and at each $`x,z`$ in turn, since $`G\mid x`$, and similarly fix the specified primes at their settings. We can keep the six prime roles in disjoint sets. Indeed each edge has six distinct primes since $`(b,c)`$ is subpower and both square parts have been deleted. Coloring all primes independently with six colors, a positive constant fraction of the total weight has the prescribed colors in the six roles for some coloring.

Fix $`i`$ and suppress it in $`d=d_i`$. At each $`x,y,d`$ pair edges in order with weights $`d w_1w_2`$. The total is large by Cauchy since $`\sum 1/d\le N^{2+o(1)}`$ over these settings, and both marginals are bounded by a subpower times the original weights by the opposite cap. Write the two equations using the common $`Q_i`$ as

```math
a_lX+Q_i R_l Y+d S_l Z_l=0,\qquad
|R_l|=s_{b,l} Q_{j,l}Q_{k,l},\qquad S_l=s_{c,l}P_{i,l}
  \quad(l=1,2).
```

Then

```math
\frac{a_1R_2-a_2R_1}{d}X+R_2S_1 Z_1-R_1 S_2 Z_2=0 .\tag{3}
```

The first coefficient is integral by $`(d,X)=1`$, since the primes in $`d`$ have positive exponents and $`(c,X)`$ is subpower. The other coefficients have exponent

```math
\beta=\alpha+u_i-v_i,
```

and the first has size at most $`N^{\beta+o(1)}`$.

No $`Q_{j,2}`$ or $`Q_{k,2}`$ can be specified by the entire first edge on a large pair restriction. Otherwise at each $`x,y,d`$ select one such first-edge list covering maximal second-edge weight. This would give a corresponding specification by $`x,y,d`$ on a large family since $`d\sum w_1\le N^{o(1)}`$ there, contrary to §2. Hence $`(R_1,R_2)`$ can be made subpower by listing divisors of $`R_1`$. Also $`(S_1,S_2),(S_1,Z_2),(S_2,Z_1)`$ are subpower after the usual deletions, using the two orders of the cap at $`x,y`$ with $`d n\mid c_l`$ for each divisor $`n`$ of the other $`S`$ or label. With the initial hypotheses these give

```math
(R_2 S_1,R_1 S_2),\quad(R_2 S_1,X Z_2),\quad(R_1 S_2,X Z_1),
  \quad (X,Z_1),\quad(X,Z_2)=N^{o(1)}.
```

The opposite cap on $`R_1S_2`$ at $`x,z_1`$ follows by splitting a divisor $`n=n_1n_2`$ between $`R_1,S_2`$. Sum first edges using $`n_1\mid b_1`$ at $`x,z_1`$, then second edges using $`dn_2\mid c_2`$ at $`x,y`$, which cancels the multiplier $`d`$. The number of splittings is subpower. The reverse cap follows symmetrically. Speeds retain the required comparisons with $`M`$. Thus (3) defines another two-cap graph, retaining pair histories as parallel edges.

This graph has $`\beta\le1`$ since $`v_i\ge u_i-h_0`$. Its two multipliers have only prime factors of exponent at most $`L<1/2`$ apart from subpower remainders. Hence it is another counterexample at the same $`\mu`$. Maximality forces $`\beta\le\alpha`$, or $`u_i\le v_i`$. The same holds for every $`i`$, and the two sums of exponents are $`\alpha`$. Therefore

```math
u_i=v_i\quad (i=1,2,3).\tag{4}
```

The argument applies to every subsequent maximal-height graph, including (3) whenever (4) holds.

## 4. Alignment and transfer in a projected graph

Revisit (3). Its opposite multiplier at $`x,z_1`$ is $`R_1 S_2`$, and its own multiplier is $`R_2 S_1`$. The two primes $`Q_{j,1},Q_{k,1}`$ in the former specify one of the three primes in the latter given $`x,z_1`$, by applying §2 to this maximal graph. These parameters are known from the first edge. By §3 the specified prime cannot be $`Q_{j,2}`$ or $`Q_{k,2}`$. Thus it must be $`P_{i,1}`$. Projecting back to original edges gives

```math
P_i\ \text{specified by }x,z,Q_j,Q_k.\tag{5}
```

If the earlier reverse assignment of §2 used a different pair of primes, Rule 2 would give a specification by $`x,z`$ and a single one of them, which was excluded. This proves alignment for every $`i`$. The argument applies to any maximal graph or large restriction supporting the three-prime structure. In particular (2) and (5) can be taken simultaneously on all large restrictions after the initial choices are fixed.

In (3), the other two unspecified own primes must now correspond bijectively to the remaining two pairs of opposite primes. By (4) applied in the projected graph, the exponents of matched **omitted** and own primes are equal. In the following list, a specification is allowed after a further large restriction of the ordered pairs. Exactly the same existence argument applies starting with any large restriction of them, including any marginal dominated up to subpowers by $`d w_1 w_2`$.
For distinct $`i,j,k`$ the two forms are as follows.

* **Different indices.** The prime $`Q_{j,2}`$ is specified by $`x,z_1,Q_{k,1},P_{i,2}`$ and $`Q_{k,2}`$ is specified by $`x,z_1,Q_{j,1},P_{i,2}`$.
* **Same indices.** The prime $`Q_{j,2}`$ is specified by $`x,z_1,Q_{j,1},P_{i,2}`$ and $`Q_{k,2}`$ is specified by $`x,z_1,Q_{k,1},P_{i,2}`$. This option requires $`u_j=u_k`$, by the matching of exponents.

The symmetric alternatives hold for projections starting with (5) at $`x,z`$. The [resampling argument](arrays.md) uses both orientations.
