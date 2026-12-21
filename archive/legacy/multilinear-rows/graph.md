# Preparing the incidence graph

[The theorem](README.md) · [Choosing rows](rows.md) · [Divisibility](forms.md)

Assume saturation of [the bound](README.md#1-result) in exponent. Use

```math
M=P^J,\qquad C=P^\kappa,\qquad D=P^{J-\tau},\qquad
B=P^{\tau+\kappa},\qquad DB=MC.
```

Write $`L`$ for a member of the family and call it a row. We can discard incidences, but the bound on intersections in (1) will always apply to the **full** sets in the original box.

## 1. Degrees and spans

Every label $`y\in Y`$ defines a clique, consisting of all rows containing it. With $`d_y`$ its size, we have

```math
\sum_y d_y\gtrsim MB,\qquad
\sum_y d_y(d_y-1)\lesssim M^2 C,\qquad
|Y|\lesssim MB/D.
```

Since $`D`$ grows by a power, incident cliques with $`d_y\asymp_*D`$ suffice. Indeed discarding those with $`d_y<D/H`$ costs $`\lesssim MB/H`$ incidences and those with $`d_y>HD`$ cost $`\lesssim M^2 C/(HD)=MB/H`$. Choose $`H=P^{o(1)}`$ large enough to absorb the uniform losses. In the remaining graph each row has degree $`\lesssim MC/D=B`$ by counting the other rows in its cliques. Thus $`\gtrsim M`$ rows have degree $`\gtrsim B`$.

On a subsequence choose the **smallest** $`h`$ allowing $`\gtrsim M`$ rows each with $`\gtrsim B`$ incident labels lying in an $`h`$-dimensional real linear subspace $`W_L`$ that may depend on the row. We have $`1\le h\le d`$ since all labels are nonzero. Passing to these rows, keep just these incidences. After discarding some further rows, for some fixed $`\delta>0`$,

```math
\#\{y\text{ retained at }L:y\in H_L\}
  \le B P^{-\delta}
  \quad\text{for every proper subspace }H_L\subset W_L. \tag{3}
```


Indeed for sufficiently small fixed $`\delta>0`$ the number of rows failing (3) is at most $`M P^{-\delta}`$. Otherwise taking $`\delta`$ decreasing to zero along a further subsequence would contradict minimality.

## 2. Scales before choosing the rows

Map $`K`$ by an invertible linear map to $`[-1,1]^d`$. Each retained space $`W=W_L`$ is spanned by labels. Write

```math
\Lambda_W=\Lambda\cap W,\qquad L_W=L\cap W.
```

These are lattices of rank $`h`$ in $`W`$, and $`[\Lambda_W:L_W]`$ is either $`1`$ or $`p_L`$. Use Euclidean volumes inside $`W`$. In each lattice choose shortest independent vectors successively, always taking a shortest vector outside the real span of the previous ones. For any one lattice their lengths $`l_1\le\cdots\le l_h`$ satisfy

```math
l_1\cdots l_h\asymp_h\det(\text{lattice}).
```

Here the constants depend only on $`h`$. For example in orthonormal axes adapted to the successive spans rescale axis $`i`$ by $`1/l_i`$. A vector with last nonzero coordinate $`j`$ originally had length at least $`l_j`$, so now has length at least one. Disjoint balls give the lower bound for the new determinant. The chosen independent vectors give the upper bound of one.

In both lattices all $`l_i\le\sqrt d`$. The smaller lattice in the sense of inclusion, $`L_W`$, already has $`h`$ independent vectors in the cube. Also $`\det\Lambda_W\gtrsim P^{-2+\epsilon}`$. Indeed in the ambient trace use combinations of the chosen vectors with integer coefficients bounded in absolute value by $`1/(h l_i)`$ in coordinate $`i`$. These give at least a constant times $`\prod_i l_i^{-1}`$ distinct points in the cube. Use (1).


Make common the index type, one or prime, and dyadic ranges for the $`h`$ lengths in $`L_W`$ on $`\gtrsim M`$ rows. This costs at most logarithmic powers by the determinant bounds. Pass to a subsequence on which

```math
l_j(L_W)^{-1}\asymp_* P^{\sigma_j}
  \qquad (1\le j\le h)
```

with fixed $`\sigma_j\ge0`$. In the prime case

```math
\sum_j\sigma_j\le1-\epsilon. \tag{4}
```

If this inequality is impossible only the index-one case can remain.

Prune the bipartite graph of the chosen rows and labels by deleting vertices of degree less than $`B/H'`$ on the row side or $`D/H'`$ on the label side. With $`H'=P^{o(1)}`$ sufficiently large these deletions cost less than half the incidences, since the two sides have sizes $`\lesssim M`$ and $`\lesssim MB/D`$. We have reached the following situation.

* There are $`\asymp_*M`$ rows, each with $`\asymp_* B`$ labels satisfying (3).
* Each remaining label occurs in $`\asymp_*D`$ rows.
* Each two distinct rows share $`\lesssim C`$ labels.

When choosing common neighbors we always use this pruned graph. In particular, a column will itself be a row with a space of dimension $`h`$.
