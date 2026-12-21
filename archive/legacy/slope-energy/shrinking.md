# Shrinking the coefficients by projection modulo primes

[Main results and proof index](README.md)

We finish [Theorem 1](README.md#1-the-prescribed-coefficient-theorem) using [the planar cells](cells.md). At this point we have $`N^{2-h+o(1)}`$ cells. Each holds $`N^{h+o(1)}`$ distinct labels from a single common scaling of one endpoint list. They are integral linear images of their corresponding points inside the cell. The linear form can vary by cell.

## 1. Lines modulo a prime

Fix $`0<\eta<h`$, put $`P=N^{h-\eta}`$, and take all primes $`p\in[P,2P]`$. There are $`N^{h-\eta+o(1)}`$ by the prime number theorem. For every such prime, the point of every label reduces to a nonzero vector modulo $`p`$ since its content is subpower.

In each cell divide its points into the $`p+1`$ directions of the projective line over $`\mathbb F_p`$. Every class has at most $`N^{\eta+o(1)}`$ points. Indeed the inverse image of the corresponding linear subspace is a lattice of index $`p`$. Use [the lattice bound in §2](cells.md#2-one-endpoint-with-small-coordinate-gcd) in the parallelogram, or the subpower bound on a line if all its points are collinear with zero.

For any cell with $`m`$ points, the number of ordered triples in common classes at one prime is at least

```math
m^3/(p+1)^2
```

by convexity, initially permitting repetitions. Thus over all cells and primes we obtain at least $`N^{2+h+\eta-o(1)}`$ tuples consisting of a cell, prime and ordered triple. The number in which a given pair of points has determinant zero is at most

```math
N^{2-h+o(1)} N^{h-\eta+o(1)} N^{h+o(1)} N^{o(1)}
N^{\eta+o(1)}=N^{2+h+o(1)}.
```

Here we counted the first point, the points on its line, and the choices of third point in the modular class. Discard such tuples at all three pairs.

## 2. Counting distinct triples

We now require the **first** pair to pass [the tests in the change of anchor](cells.md#3-changing-the-anchor). A fixed bad pair in one cell with nonzero determinant can appear at only $`O_{h,\eta}(1)`$ of the primes, since those primes divide that determinant of magnitude at most $`N^{h+o(1)}`$. It costs at most $`N^{\eta+o(1)}`$ tuples by the class size bound. Consequently all bad pairs cost a vanishing fraction by the diagonal choice there. In detail the subpower losses in the class size estimate come only from cell area and content. Those in the lower bound of §1 come from the number and sizes of the cells and the count of primes. Include a factor $`(\log N)^2`$ among the fixed losses in the diagonal choice to allow the prime count as well.

There are still at least $`N^{2+h+\eta-o(1)}`$ tuples. Their first two labels leave at most $`N^{h+o(1)}`$ possible anchors, hence as many cells, since an anchor and first label fix the cell. Each permits only boundedly many primes by the same determinant test. Thus there are at least $`N^{2+\eta-o(1)}`$ distinct ordered triples of labels.

Write a retained triple as $`U_1,U_2,U_3`$ with points $`u_1,u_2,u_3`$. The three signed minors $`\det(u_2,u_3),\det(u_3,u_1),\det(u_1,u_2)`$ give a relation on the points and hence on their images. They are all nonzero, divisible by the prime and bounded in magnitude by $`N^{h+o(1)}`$. Division by $`p`$ gives a nonzero coefficient in each position of magnitude at most $`N^{\eta+o(1)}`$. The relation holds for the original speeds as all three labels use the same scaling.

## 3. Additive energy

Fix one such coefficient tuple $`a,b,c`$ occurring on at least $`N^{2-2\eta-o(1)}`$ triples of the original endpoint list $`V`$. This is possible by the $`N^{3\eta+o(1)}`$ bound on the choices. The number of solutions of

```math
a v_1+b v_2+c v_3=0
```

is at most $`\sqrt{N E(V)}`$. Indeed by Cauchy–Schwarz against the last label its square is at most $`N`$ times the count of coincidences of the first two terms. The latter count is at most $`E(V)`$ by Cauchy–Schwarz on the difference multiplicities of $`aV`$ and $`bV`$, whose squared norms both equal $`E(V)`$.

It follows that $`E(V)\ge N^{3-4\eta-o(1)}`$. Since $`\eta>0`$ can be arbitrarily small, this proves (2) on the chosen subsequence. The argument applies on a further subsequence of every subsequence, proving the asserted limit.

## 4. Why the anchor must participate

Fix $`\mu>2`$ and $`0<h<1`$. Put $`H=\lfloor N^h\rfloor`$ and $`K=\lfloor N/H\rfloor`$. Take $`N`$ distinct prime anchors $`x`$ between $`N^\mu`$ and $`2 N^\mu`$. For the common endpoint list choose $`K`$ distinct primes $`t`$ uniformly without replacement from

```math
N^{\mu-h}\le t\le 2 N^{\mu-h}
```

and use the $`K H`$ labels $`j t`$ for $`1\le j\le H`$. They are distinct since $`t>H`$ and have unique such presentations.

Use all records with $`G=1`$, $`y=j t`$, $`z=k t`$ at the same prime, where $`j,k\in[H/2,H]`$ are coprime. There are $`\gg H^2`$ ordered choices of $`j,k`$, for instance by subtracting the union bound for a common divisor $`d\ge2`$ using $`\sum_{d\ge2}d^{-2}<1`$. Consequently the count has exponent $`2+h`$. The choices $`B=k,C=j`$ satisfy (1) except that $`a=0`$, and both prescriptions hold.

To bound expected energy, index the sampled primes by their positions. In an additive quadruple group the terms by those indices, leaving a linear equation in the primes. If all net coefficients vanish, either the indices match in pairs with equal multipliers, or all four indices agree and the multipliers satisfy one additive equation. The cost is $`O(N^2+K H^3)`$. Otherwise condition on all but one prime with nonzero coefficient. The probability of its prescribed value is at most $`N^{-(\mu-h)+o(1)}`$ by the prime number theorem. Summing over quadruples gives

```math
\mathbb E E(V)\ll N^2+N^{1+2h}+N^{4-\mu+h+o(1)}.
```

All three exponents are less than three. Some choice therefore has the required fixed power saving.
