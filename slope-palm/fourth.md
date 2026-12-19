# A fourth moment for rational dilations

[Main results and proof index](README.md)

For $`h\ge1`$ let

```math
\mathcal Q_h=\{a/b:0<|a|,\ 1\le b,\ (a,b)=1,\ h\le\max(|a|,b)<2h\}.
```

We prove a counting lemma for dilating a box of integral frequencies by these ratios. Removing just one axis gives a power saving.

## 1. The estimate

Let $`d\ge2`$, $`L_1\ge\cdots\ge L_d\ge1`$ and $`V=\prod_j L_j\ge h`$. Let

```math
\mathcal X=\{x\in\mathbb Z^d: |x_j|\le L_j,\
(x_2,\ldots,x_d)\ne0\}.
```

Then for some $`\eta=\eta(d)>0`$ the number of tuples

```math
t_i\in\mathcal Q_h,\quad x_i\in\mathcal X\quad(1\le i\le4),
  \qquad \sum_{i=1}^4 t_i x_i=0 \tag{1}
```

is $`O_d(h^{4-\eta}V^3)`$. All signs are allowed on the numerators. The saving is uniform even when the shortest sides are bounded.

## 2. Relations between four fractions

For any fixed integral $`z=(z_1,\ldots,z_4)`$ with all entries nonzero and $`\max |z_i|\le C h^2`$, one has

```math
\#\{t\in\mathcal Q_h^4:\sum z_i t_i=0\}
  \le h^{4+o(1)} \tag{2}
```

uniformly at fixed $`C`$ as $`h\to\infty`$. Indeed split according to $`g_i=(z_i,b_i)`$, with $`h^{o(1)}`$ choices by the divisor bound. The reduced denominator of $`z_i a_i/b_i`$ is $`b_i'=b_i/g_i`$. For fixed $`J=\operatorname{lcm}_i b_i'`$ the $`b_i'`$ have $`h^{o(1)}`$ choices since $`J\le(2h)^4`$. Reducing the relation modulo one, the map on the product of the four residue groups of the numerators modulo $`b_i'`$ is onto the cyclic group of order $`J`$, since $`(z_i/g_i,b_i')=1`$. In intervals of lengths $`O(h)`$ each numerator residue occurs $`O(h/b_i')`$ times. This gives $`O(h^4/J)`$ tuples after the denominators are fixed. Sum $`1/J`$ up to $`(2h)^4`$ to obtain (2).

For fixed $`t`$ let $`\Gamma_t=\{z\in\mathbb Z^4:t\cdot z=0\}`$. Denote its successive minima in the maximum norm by $`\lambda_1\le\lambda_2\le\lambda_3`$. Each is $`O(h^2)`$ by using the three relations between the first coordinate and each of the others separately. Let $`l`$ be the minimum norm of a vector in $`\Gamma_t`$ with all four coordinates nonzero. Then $`l\ll\lambda_3`$. Indeed independent vectors realizing the minima jointly use every coordinate, and a linear combination with coefficients from $`0,\ldots,4`$ avoids all four coordinate hyperplanes by counting the grid.

The number of lattice vectors of norm at most $`C_0 l`$ with all four coordinates nonzero is at least a constant times

```math
\prod_{i=1}^3\max(1,l/\lambda_i).
```

To see this, start with a vector realizing $`l`$, and add independent vectors realizing those minima $`\lambda_i\le l`$ with integral coefficients from zero to $`\lceil 8l/\lambda_i\rceil`$. Each coordinate vanishes for a fraction at most $`1/9`$ of the choices, or never vanishes. This gives the assertion with an absolute $`C_0`$.

Group $`l,\lambda_1,\lambda_2,\lambda_3`$ into dyadic ranges, using the same letters for their lower endpoints in estimates up to constants. For each such group (2) and the preceding lower bound give

```math
\#\{t\}\ll h^{4+o(1)}
l\prod_{i=1}^3\min(l,\lambda_i). \tag{3}
```

Indeed there are $`O(l^4)`$ possible relation vectors under consideration.

## 3. The box count

For any solution of (1), its $`d`$ coordinate columns belong to $`\Gamma_t`$. Those from the second through the last jointly use every row by the axis deletion. As before a combination avoiding four hyperplanes shows that $`l\ll_d L_2`$. At fixed $`t`$ the number of choices for all the columns is at most

```math
O_d\left(\frac{V^3}{G}\right),\qquad
G=\prod_{j=1}^d\prod_{i=1}^3\min(L_j,\lambda_i).
```

Here the usual lattice count for a box of radius $`L_j`$ is $`O(\prod_i \max(1,L_j/\lambda_i))`$. For instance restrict to the subspace spanned by lattice vectors of norm at most $`L_j`$. Its lattice has covolume at least a constant times the product of the corresponding minima by Minkowski's second theorem. Its covering radius is $`O(L_j)`$ using independent vectors realizing these minima. Counting by a fundamental domain inside that radius proves the bound, including the trivial zero-dimensional case.

It remains to bound $`\sum_t 1/G`$ for the contributing tuples. Fix $`\delta=1/(256d)`$, so $`L_1\ge h^{1/d}`$. In (3) the three factors $`\min(l,\lambda_i)`$ can be charged to the $`L_2`$ factors of $`G`$ at bounded cost. Also $`l\ll_d\min(L_1,\lambda_3)`$. Hence if $`\lambda_2\ge h^\delta`$ the contribution to $`\sum_t 1/G`$ is $`O_d(h^{4-\delta+o(1)})`$ in that group.

Suppose $`\lambda_2<h^\delta`$. If $`\lambda_3<h^{10\delta}`$, the three independent relations have at most $`O(h^{120\delta})`$ possible triples. Each triple determines the four fractions up to a common scalar, so has $`O(h^2)`$ choices of $`t`$. Even ignoring $`G`$ this saves a power.

We are left with $`\lambda_2<h^\delta`$ and $`\lambda_3\ge h^{10\delta}`$. If the first two independent relations realizing the minima jointly use every coordinate then $`l\ll h^\delta`$. Now (3) after charging its three factors to $`L_2`$ saves at least $`h^{9\delta}`$ from the $`L_1`$ factors and $`l`$, up to constants. Otherwise the two relations are supported on a common set of three positions. They have $`O(h^{6\delta})`$ choices and determine those three fractions up to a common scalar. The other fraction is arbitrary, giving $`O(h^{4+6\delta})`$ choices in total. Since $`G\gg h^{10\delta}`$ this again saves a power.

Together these cases prove (1), for example with $`\eta=\delta/2`$, absorbing the logarithmically many groups and adjusting constants over bounded $`h`$.
