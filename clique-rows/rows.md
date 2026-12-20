# Nested partitions of shared neighbors

[Main results and proof index](README.md)

[Statements](README.md#1-incidences) · [The polynomial obstruction](jets.md)

Take $`P\to\infty`$ and use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform factors $`P^{o(1)}`$. We give a real-variable lemma with no lattice hypothesis.

## 1. Rows and columns

Fix $`J>\tau>0`$. A set $`\mathcal L`$ of $`\asymp_*P^J`$ vertices carries a family of cliques indexed by $`y`$. A pair of distinct vertices belongs together to at most one clique. Assume

* each clique has $`\asymp_*D`$ vertices, with $`D=P^{J-\tau}`$,
* each vertex belongs to $`\asymp_*P^\tau`$ cliques.

Distinct vertices $`L,T`$ belonging to a common clique are called neighbors. For each $`L`$, assign distinct real numbers to its incident cliques, with arbitrary choices in different rows. Write $`c(L,T)`$ for the number in row $`L`$ assigned to the clique of $`L,T`$.

**Lemma 1.** For any fixed positive integer $`r`$ one can select distinct rows $`L_1,\dots,L_r`$ with $`\asymp_*P^J`$ common neighbors $`T`$ for which the points

```math
Z_T=(c(L_1,T),\dots,c(L_r,T))\in\mathbb R^r
```

are not contained in the zero set of any nonzero real polynomial of degree at most $`r`$.

In fact at each stage $`1\le j\le r`$ we select $`j`$ rows and a set $`\mathcal T`$ of $`\asymp_*P^J`$ common neighbors, the columns. For some fixed positive $`\delta_j,\epsilon_j`$, any nonzero polynomial of degree at most $`P^{\delta_j}`$ vanishes at the resulting $`j`$-tuples $`Z_T`$ for at most $`P^{J-\epsilon_j}`$ columns. For $`j=1`$ any row works, since the number per value is $`\lesssim D`$. Take $`\delta_1=\epsilon_1=\tau/4`$.

## 2. The polynomial partition

Suppose this has been achieved with $`j<r`$. Fix

```math
0<\rho<\min\{\delta_j,(J-\tau)/(2j)\},\qquad
0<\delta_{j+1}<\min\{\tau/2,\rho/2\},\qquad
R=\lfloor P^\rho\rfloor,\quad E=\lfloor P^{\delta_{j+1}}\rfloor.
```

By [polynomial partitioning, stated as Theorem 0.1 by Guth](https://arxiv.org/pdf/1410.8871#page=1), there is a nonzero polynomial $`f`$ of degree at most $`R`$ such that every component of $`\mathbb R^j\setminus Z(f)`$ includes $`Z_T`$ for at most

```math
O_j(|\mathcal T|/R^j)
```

columns. Here $`Z(f)`$ denotes the zero set. Repetitions are allowed. To see this from the finite-set statement, perturb the points to be distinct and take a subsequential limit of the partitioning polynomials with coefficient vectors of norm one, at fixed $`P`$. For any finite list of original points in one open component of the limiting complement, join them by compact paths there and include small closed balls around them. On this connected compact set the limiting polynomial stays away from zero. All the corresponding perturbed points are thus in one component at sufficiently late stages.

The boundary $`Z(f)`$ contains the tuples of at most $`P^{J-\epsilon_j}`$ columns by induction. Remove them. Each zero set of a nonzero polynomial of degree $`\le E`$ meets at most

```math
O_j(E R^{j-1}) \tag{1}
```

open components. Indeed apply [Barone and Basu, Theorem 1.1](https://arxiv.org/pdf/1104.0636#page=3) with this zero set of real dimension $`k'\le j-1`$, one sign test $`f`$, and $`2E\le R`$. Each open component met contains at least one connected component of a strict sign condition on that zero set. The bound $`O_j(E^{j-k'}R^{k'})`$ suffices. Empty zero sets cost nothing.

## 3. Appending a row

There are $`\gtrsim P^{2J}`$ ordered incidences $`(L,T)`$ with $`T`$ a remaining column and $`L`$ a neighbor other than the previously selected rows. This follows by summing the degrees of $`T`$ and excluding at most $`j`$ choices of $`L`$ per column. In particular $`\gtrsim P^J`$ rows each have $`\gtrsim P^J`$ incidences, by taking the cutoff one half of the average.

In every such row choose a nonzero polynomial $`F_L(Z,t)`$ in $`j+1`$ variables of degree at most $`E`$ that vanishes at the largest possible number of these extended tuples $`(Z_T,c(L,T))`$. Call these incidences selected. We show that the total number of selected incidences saves a fixed power compared to $`P^{2J}`$. At most $`E`$ cliques per row give an identically vanishing polynomial in $`Z`$ upon substituting their value of $`t`$, by considering one nonzero coefficient in the expansion in $`Z`$. These cliques cost at most

```math
\lesssim P^J E D
```

incidences, a power saving.

For each remaining row and incident clique, separate its selected columns by the open component containing $`Z_T`$. By (1) there are in all at most

```math
\lesssim P^{J+\tau} E R^{j-1}
```

groups, with rows and cliques distinguished. Denote the total number of selected incidences in these groups by $`M`$. For the sizes $`m`$ of the groups, ordered pairs of different columns in one group satisfy

```math
\sum m(m-1)\lesssim D\,P^{2J}/R^j.
```

Indeed every first column allows $`O_j(|\mathcal T|/R^j)`$ second columns in its open component. The two columns determine their common clique, if any, allowing $`\lesssim D`$ choices of row.

Cauchy–Schwarz gives

```math
M^2\lesssim P^{J+\tau} E R^{j-1} (M+D P^{2J}/R^j).
```

Consequently

```math
M\lesssim P^{J+\tau} E R^{j-1}
  + P^{2J}\sqrt{E/R}.
```

Both terms save fixed powers since $`E R^{j-1}\le R^j<D^{1/2}`$ and $`E\le R^{1/2}`$ for large $`P`$. Thus among the $`\gtrsim P^J`$ rows of large degree one has at most $`P^{J-\epsilon_{j+1}}`$ selected incidences, for some fixed $`\epsilon_{j+1}>0`$. Append this row and keep all of its neighboring columns among those remaining, including any selected ones. The maximizing choice of the polynomial gives the required bound for every polynomial in the new ambient space. This proves the induction and Lemma 1.
