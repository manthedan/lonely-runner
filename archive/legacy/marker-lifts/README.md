# A quadratic modular lifting theorem for matrices of bounded rank

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We study small rational representatives of ratios of two lists of units modulo a large integer. If the integral numerators and denominators admit matrix completions of bounded rank, the threshold for a common rational lift is at most quadratic in the list size. The modulus may have arbitrary prime powers.

The two lists can be sampled independently. A determinant removes the unknown ratio between the two random multipliers. We then use auxiliary polynomials and differentiation to recover a pairing common to the numerator and denominator matrices.

## 1. Statement

Let $`Y,Z`$ be lists of at most $`N`$ distinct unit residues apiece modulo an integer $`M\ge N^{2+\xi}`$, where $`\xi>0`$ is fixed. On $`N^{2-o(1)}`$ edges of their product suppose

```math
y_i B_{ij}\equiv z_j C_{ij}\pmod M,\qquad
a_{ij}=B_{ij}/C_{ij},\qquad
|B_{ij}|,|C_{ij}|\le N^{1+o(1)}
```

with nonzero integers $`B_{ij},C_{ij}`$ prime to $`M`$.

**Theorem.** Suppose the prescribed entries $`B_{ij}`$ and $`C_{ij}`$ admit rational matrix completions of bounded rank. There exist rational units $`Y_i,Z_j`$ at $`M`$ of polynomial height, and a common unit $`h`$ modulo $`M`$, with

```math
Y_i\equiv y_i/h,\qquad Z_j\equiv z_j/h,\qquad
a_{ij}=Z_j/Y_i
```

on $`N^{2-o(1)}`$ of the original edges. A rational unit at $`M`$ is a reduced fraction with numerator and denominator both prime to $`M`$.

Both completions have a fixed rank bound independent of $`N`$. There is no height restriction on their missing entries. The fractions need not be reduced. The conclusion also holds if one can choose representatives satisfying these hypotheses after retaining any $`N^{2-o(1)}`$ edges.

This gives [modular lifting](../modular-lifts/descent.md#1-statement-and-strategy) at the quadratic threshold under the stated rank hypothesis. There is also a geometric criterion in [Projective completions](projective.md). It supplies a projective completion unconditionally, then proves the theorem if the associated line bundle on the product splits into two factors. This includes cases where either factor variety has trivial Albanese. A separate [curve theorem](curve.md) applies to ratios of rational functions on an arbitrary curve of bounded degree, and handles either label variety of dimension one. A bound on the rank of the projective completion alone is weaker than a rank bound on the given integral entries.

## 2. Dense restrictions and integral extension

Call a subfamily dense if it has $`N^{2-o(1)}`$ edges. Work by contradiction along a sequence on which the asserted conclusion fails by a fixed power, passing to subsequences freely. If the fractions factor as a rational product of a row term and a column term on a dense subfamily, the claim follows immediately. Indeed by power means, there are $`N^{4-o(1)}`$ rectangles with all four edges in that subfamily. Fix an edge $`i_0,j_0`$ of $`N^{2-o(1)}`$ such rectangles. On their opposing edges put

```math
Y_i=1/a_{ij_0},\qquad
Z_j=a_{i_0j}/a_{i_0j_0},\qquad h=z_{j_0}.
```

The claimed identities follow. Only the rectangle identities on these edges were needed. If $`M>N^5`$ the congruence already gives every rectangle identity, by bounding the two cleared products by $`N^{4+o(1)}`$. Thus suppose $`M\le N^5`$.

Choose the least sum of completion ranks possible along subsequences on dense restrictions of the two lists and edge set, and fix those ranks $`r,s`$. No further dense restriction can reduce either rank while preserving the other's upper bound. Prune to minimum degree $`N^{1-o(1)}`$ whenever necessary by successively deleting labels of current degree less than the original edge count divided by $`4N`$. Every set of $`N^{1-o(1)}`$ labels on one side then spans the full corresponding factor space of each completion. In particular failure to span for a uniformly chosen tuple of $`\max(r,s)`$ labels has probability bounded by a negative power of $`N`$, counting the uniform tuple on the pruned list. Indeed any proper subspace captures at most $`N^{1-\eta}`$ labels for some fixed $`\eta>0`$, by minimal ranks and the option to pass to subsequences.

We may assume both completions have polynomial height. Choose $`\max(r,s)`$ columns spanning for both factorizations and having $`N^{1-o(1)}`$ common rows in the edge set. This is possible by the preceding power saving and the power mean on degrees. Restrict to those common rows, preserving density by minimum degree. Choose $`r`$ and $`s`$ of the selected columns, respectively, as bases for the restricted matrices. These basis columns now have bounded integral entries. Solve separately for the coefficients of every other column using the given integral entries on its edges, by rational linear algebra from minors of bounded order. This preserves both rank bounds and all edges in the restriction, giving polynomial height.

Use representatives of $`y_i,z_j`$ between $`1`$ and $`M`$. Apply [integral extension](../cube-charts/extension.md#1-making-the-full-tensors-integral) to the two completions and

```math
(y_i B_{ij}-z_j C_{ij})/M.
```

These are three bounded-rank matrices with polynomial-height rational entries, integral on the edges with absolute values at most $`N^{1+o(1)}`$. That result applies to matrices by adjoining a dummy third mode of $`N`$ identical copies. After restriction preserving density and multiplication of all three matrices by one positive integer $`d=N^{o(1)}`$, we therefore have

```math
|B_{ij}|,\ |C_{ij}|\le N^{1+o(1)},\qquad
y_i B_{ij}\equiv z_j C_{ij}\pmod M \tag{1}
```

everywhere, with $`B,C`$ integral. From now on the letters $`B,C`$ denote these matrices. Discard any isolated rows and columns. Thus both factors at each surviving label are nonzero.

## 3. Choosing the two samples

Take a limiting exponent $`M=N^{\mu+o(1)}`$ with $`\mu\ge2+\xi`$. Factor the completed matrices over the rationals with their full ranks as

```math
B_{ij}=U_i^\top V_j,\qquad C_{ij}=P_i^\top Q_j.
```

The vectors have polynomial height by solving by minors of fixed order. Work along a nonprincipal ultrafilter with the field $`E`$ of polynomial-height rational elements, as in [the sample criterion](descent.md#1-a-sample-criterion). The row and column direction pairs are

```math
([U_i],[P_i]),\qquad ([V_j],[Q_j]).
```

A list over $`E`$ here includes all points obtained by choosing a label at each index. Among restrictions retaining a dense family of original edges, minimize the sum of the dimensions of the Zariski closures of these two lists over $`E`$.

By [the geometric restriction argument](../cube-charts/pair.md#1-choosing-the-geometric-setting) the closures can be taken geometrically integral. In detail, choose a dense component on each side. Minimality forces its full dimension to survive, and the dense rational points on an irreducible variety in characteristic zero imply geometric integrality. After pruning again, each restriction of either side to $`N^{1-o(1)}`$ labels has the same closure by minimum degree and minimality. For every fixed degree all polynomial evaluation ranks on the direction pairs therefore persist on such restrictions. Indeed failing rank would give a new equation with polynomial-height coefficients by fixed-order minors. This argument also shows the ranks persist on the finite systems along the ultrafilter, by choosing a failing restriction and witnesses wherever possible.

For fixed $`D`$ and $`0\le d\le D`$, take the functions on the rows given by products of degree-$`d`$ monomials in $`U_i`$ and degree-$`(D-d)`$ monomials in $`P_i`$. Keep a basis of the evaluation functions in each such block. Use the analogous column blocks with degree $`d`$ in $`Q_j`$ and $`D-d`$ in $`V_j`$. Apply [the sampling proposition](sample.md#1-statement) separately on each side to these systems for all fixed $`D`$, using the diagonal choice. Thus for two units $`t_1,t_2`$ we obtain samples with markers

```math
a_i\equiv t_1 y_i,\qquad b_j\equiv t_2 z_j\pmod M
```

of exponent $`\mu-1`$, divisible by primes greater than $`N`$ distinct within each list.

The marked points $`[a_i U_i:P_i]`$ and $`[V_j:b_j Q_j]`$ are dense in the varieties swept out by letting the marker vary freely on the respective direction varieties. Indeed degree-$`D`$ equations on the latter varieties are exactly the separate identities in the blocks, by comparing powers of the marker. The full span in the sampling proposition excludes any further equations on the samples. In particular both unmarked direction lists are still dense in the original closures, by the same block ranks. All four blocks span their full linear spaces by the original rank minimality.

By (1), with $`u`$ representing $`t_1/t_2`$ modulo $`M`$, we have

```math
a_i B_{ij}\equiv u b_j C_{ij}\pmod M
```

on the whole product of the samples. The [sample criterion](descent.md) now proves the rectangle identities on the original direction varieties. Thus they hold on the dense family of retained edges along the ultrafilter. A violating rectangle at each bad index would give four points violating the polynomial identity. Section 2 completes the proof.

## 4. Finite checks

The scripts are supplementary checks. The proofs above do not depend on a finite search.

* [Marker sampling](check_sample.py) tests the three lattice counts and finds six independent marked monomials with distinct designated primes modulo several integers.
* [Pairing descent](check_descent.py) constructs congruent pairings of various ranks, checks the determinant identities with basis changes, and tests the two-by-two contractions and their mixed coefficients.
* [Curve checks](check_curve.py) tests shortest vectors for composite and prime moduli and verifies the rank and local divisibility of determinants on a rational curve, including paired divisors with double roots.

From this directory run the following with Python 3.10 or later.

```sh
for f in check_*.py; do
    echo "$f"
    python3 -IB "$f"
done
```
