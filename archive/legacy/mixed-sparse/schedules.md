# Sparse recovery

[Main results and proof index](README.md)

We transfer the [sparse argument on ordered slots](../ordered-slots/sparse.md) to [the fixed graph](parameters.md#2-a-graph-in-both-orientations). In that argument replace the base by $`X`$, its $`t`$ by $`\tau`$, its $`\alpha`$ by $`\alpha=1-\tau`$, and the graph density loss $`r`$ by $`z`$. Retain the numerical thresholds $`f_6,f_7`$ and $`T`$ of [our estimates](parameters.md#1-size-losses).

## 1. The local tests

On a subgraph as in [the comparison](factors.md#1-the-comparison), set

```math
a=1-u-z-T,\qquad
d_7=f_7\alpha+.11(\alpha-a),\qquad
d_6=f_6\alpha+.15(\alpha-a).
```

Thus $`.989<a\le\alpha`$. Make all tests on the **original slopes** even when using the further subgraph selected by factoring the entries. At a fixed column a value of the signed product of numerator and denominator specifies the slope up to subpower choices. Hence it has at most $`X^{o(1)}`$ occurrences by the row key condition. For the packing and radial exclusions use exponent $`a_*=\min(a,A_0)`$, scaling the neighbor weights by $`X^{a_*-(1-u-z)}`$ as in [the mixed local tests](../mixed-orders/mixed-orders.md#3-the-permissible-local-tests). The exclusions have negligible relative cost. As in the original argument all tests take place before choosing their prime on long fixed tuples of ordered distinct neighbors, excluding primes by the polynomial heights or the specified growing-degree bound, thinning and forgetting extra positions. With uniform degree exponents these steps preserve the full incidence exponent used in the comparison.

Above preceding auxiliary exponent $`d_i-\mu`$, for $`i=7,6`$, the [ordered local assertion](../ordered-slots/widths.md#2-the-local-assertion) on seven and six positions applies with coefficient exponent $`A_0`$ and packing exponent $`a_*`$. Indeed its respective thresholds are

```math
f_i A_0+\lambda_i(A_0-a_*),\qquad
\lambda_7=.11,\quad\lambda_6=.15.
```

These are below $`2A_0+a_*`$. They are also strictly below the available exponent by [the parameter comparison](parameters.md#1-size-losses), formula (1), since $`(A_0-a_*)\le\alpha-a`$. We may use an effective exponent just above each threshold in the [mixed determinant](../mixed-orders/mixed-orders.md#2-testing-lower-thresholds). Thus at the last two stages we retain exactly the [nine-position rule](../ordered-slots/sparse.md#1-the-initial-schedule-and-the-fixed-graph) with costs three and two.

## 2. Shortening a schedule

In each application below first make the selection of [the factor argument](factors.md#2-factoring-the-entries) with arbitrarily small fixed $`\epsilon>0`$. The savings needed below are strict and $`\epsilon`$ can be smaller than $`T`$. Put

```math
V=4\alpha-1+u+2z+\eta+T-\mu,\qquad
V_*=\max(.03,V-G).
```

The unmodified schedules have terminal exponent $`V`$ before margins. We have $`V>.29`$, $`V>d_6-\mu`$ and $`0\le G<.35`$. To transfer one, replace each cumulative exponent by its minimum with $`V_*`$, stopping at the first stage reaching that value. Add the successive increasing positive margins to the retained cumulative exponents.

All earlier tests remain valid. The test at a shortened stage uses only earlier classes, and only its *output* prime changes. That prime still has a fixed positive exponent. For the one growing-degree first test below, that exponent is at least $`.03`$ before margins. A recovery requiring all stages supplies the corresponding truncated recovery as well. In the uses below, the rule at a shortened stage recovers up to bounded lists its indicated positions, or up to the stated growing list at the first prime. We may omit a last position from the recovered block as in [the exterior convention](../fourth-stage/recovery.md#2-the-record-and-the-missing-position). More explicitly, if the truncation occurs at a one-variable pivot repeated on a candidate block, take any candidate as missing. If it occurs in the two final stages take a missing position of the last available support, avoiding the directly recorded extra slot whenever used. A reference among the other recovered positions can be used throughout. All preceding choices and the record can still be made without the missing row, after fixing the finite patterns. The projective residue of this row is recovered relative to the reference by combining the lists at the retained primes. All forgotten positions are bounded in number.

Each residue budget in the unmodified schedule is at least two. Hence, if $`S`$ was the original cost before margins including the indicated list costs for nonmissing positions, the new cost can be bounded by

```math
S-2(V-V_*)\le S-G
```

since $`2(V-.03)>.35`$. The endpoint exceeds $`V-2G`$ with margins. Applying (1) of [the comparison](factors.md#1-the-comparison) and sending margins to zero gives

```math
1\le v+nz+S+\eta+2\epsilon
  \le v+nz+S+\eta+2T. \tag{4}
```

This is exactly the original comparison for these applications. The final inequality uses $`\epsilon<T`$ throughout. In particular we need no approximation to a prescribed projective class on those portions of the schedule omitted after shortening.

## 3. Six rows and the rank obstruction

First use [the six-row criterion](../ordered-slots/sparse.md#2-six-rows), under its hypotheses (4). Suppose every six rows in that criterion support homogeneous relations of degree at most $`X^{\eta+o(1)}`$ on common columns. Pass to the uniform degree band there and then the further subgraph in §2. All equations still hold. Use cumulative exponents

```math
d_7-\mu,\qquad d_6-\mu,\qquad V
```

shortened as in §2. Here $`d_7-\mu>.11`$ and $`6\eta<.003`$, so the [minor and prime argument](../sparse-height/spread.md#1-a-criterion-for-varying-degrees) applies even at a shortened first prime.

As in the six-row criterion, with all pivots present use nine labels and a record cost at the first prime of at most four residues plus $`3\eta`$ by monomial reduction. The missing label has list cost $`\eta`$. A failed pivot instead uses five more labels and at most three residues plus $`8\eta`$ at the first prime, with the same missing list. Later stages use §1. Thus (4) with the unmodified prices gives in the first case

```math
1\le6+d_6+d_7-4\mu-8\tau+2u+v+13z+6\eta+4T.
```

The failed-pivot case adds at most $`-(d_7-\mu)+5z+5\eta<0`$ to this bound. The original arithmetic bounds either right side by $`6+F-4\mu+56.36T-(F+8.26)\tau<1`$ by [the fixed margins](parameters.md#1-size-losses). This proves the criterion.

It follows that the [sparse rational matrix obstruction](../ordered-slots/sparse.md#3-sparse-rational-matrices) applies in both orientations. To detail the interface, start with a subgraph of relative density at least $`X^{-T-o(1)}`$ on the padded rows and $`X^{1-v_0+o(1)}`$ columns with $`0\le v_0\le10T`$. Assume a representation by rational dot products of polynomial height in dimensions $`l,s`$ totaling at most seven. Use the same maximizing rectangle with power $`1/13`$ and put $`h=z+.01T`$ in that argument. Its concentration tests are consequences of the six-row criterion just proved, including when transposing. The dimension count, [common-divisor bound](../ordered-slots/tails.md) and extraction of an independent tensor block require only those tests, polynomial heights and the density hypotheses. All hold on our graph. In particular the two original integers in each slope already have gcd one. We obtain $`l+s=7`$ and a complete block of size $`ls`$ with the original numerator and denominator matrices of ranks $`l,s`$ and nonsingular entrywise product.

A complete block is in one matrix component and has $`ML\ge X^{m_0-o(1)}`$, with $`m_0>2.70`$. Its entries have uniform exponents $`p_0,q_0\le1`$ and the real and modular key conditions. Therefore [the mixed minor estimate](minors.md) gives a contradiction. This replaces the last determinant in the cited obstruction. The deduction excluding a full count of [marked incidences on eight through eleven labels](../sparse-height/rank.md#2-marked-incidences-on-eight-labels) now applies directly by its grouping and rational-pencil proof.

## 4. The forcing argument

Take a dyadic degree band on the fixed graph with $`u=0`$ and $`v+z\le T`$, available by its edge count. Again use the further subgraph of §2. Now $`\eta=0`$. Take the following unmodified schedule, with the shortening rule of §2.

```math
\begin{array}{c|cccc}
  &2.708-\mu &d_7-\mu &d_6-\mu& V\\\hline
  \text{residues}&5&4&3&2
\end{array}
```

In particular the first prime exponent $`.006`$ before margins is unchanged. A full recovery with $`n\le27`$ labels is impossible. Indeed

```math
S=2.708+d_7+d_6-3\mu+2V
```

is an upper bound on the unmodified cost. Substitution in (4), as in [the ordered forcing step](../ordered-slots/sparse.md#4-forcing-the-incidences), gives

```math
1\le6+2.708+F-5\mu+35.52T-(F+8.26)\tau<1.
```

We verify that this step still forces the forbidden marked incidences. In its [initial tests](../sparse-height/forcing.md#1-initial-equations) and its determinant on ten positions the available ratio of packing to coefficient exponents is $`a_*/A_0\ge1-2T`$. At the initial test we have available mixed exponent strictly above $`2.673 A_0`$, by (1) of [the parameter comparison](parameters.md#1-size-losses). At the first prime we have strictly above $`2.708 A_0`$ by the same comparison and the positive margin. Both can be taken just above the indicated values so that they stay below $`2A_0+a_*`$. Thus all the local inequalities in the forcing step hold, with orders computed by [the mixed determinant](../mixed-orders/mixed-orders.md). The local numerical bounds depend only on the two ratios to $`A_0`$ and are checked in [the original arithmetic](../ordered-slots/check_bounds.py). The packing and radial exclusions apply as in §1.

In more detail the initial nine- or ten-label test gives a support of size at most seven. At size at most six repeat one slot for nine candidates, obtaining the first two recovery stages and then using §1, with at most eighteen labels. At size seven fix the other six and at most three further labels, obtaining the variable block at the first prime with five residues. Any success on at most six variable slots using ten variable labels gives the second stage by repeating one active slot for nine candidates. Then §1 finishes, using at most $`9+10+8=27`$ labels altogether. Both recoveries permit stopping at the second prime with any one of the candidates missing. Hence neither case is possible.

What remains in the ordered forcing step uses the first prime only. The projection to the variable block, ten-slot normal procedure with cutoff just below $`a_*/4`$, and common-kernel packing give the order ratio strictly above $`.859`$ there. This is the same argument with signed product labels, scaled as in §1. The change of free variables and conjugate test are algebraic and so the seven-slot equations are multiaffine. Consequently [the two-function construction](../sparse-height/forcing.md#4-two-functions-on-six-variables) gives a full count of the marked incidences excluded in §3. The bounded rational lists have polynomial height and use the original slopes on the further subgraph. This is the final contradiction.
