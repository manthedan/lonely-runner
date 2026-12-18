# Extending integral tensors and sampling rows

[Main results and proof index](README.md)

This chapter provides two auxiliary results used in [the sample argument](sample.md). A family of triples has full exponent if it has $`N^{3-o(1)}`$ elements, with at most $`N`$ labels in each mode. The labels in the sampling result are distinct polynomially bounded positive integers in each mode. A tensor has bounded multilinear rank if, in each mode, the vector space spanned by its slices in that mode has bounded dimension. A slice here is a function of one label obtained by fixing the other two.

## 1. Making the full tensors integral

Let a fixed collection of rational tensors of bounded multilinear rank and polynomial height take integral values at most $`N^{\beta+o(1)}`$ in absolute value on a full-exponent family of edges, with $`\beta\ge0`$ fixed. After restrictions of the three lists retaining the full edge exponent, a common positive integer multiplier $`N^{o(1)}`$ makes all the tensors integral and bounded by $`N^{\beta+o(1)}`$ on the whole product.

Work along a nonprincipal ultrafilter. For each mode use the rational evaluation rows given by a basis of the joint slice space. The tensors are trilinear forms on these rows. Minimize the sum of the three joint dimensions among all restrictions retaining a full-exponent family. Prune the lists down to minimum degree $`N^{2-o(1)}`$ by successively deleting any label with fewer than the initial edge count divided by $`6N`$ incident edges. This keeps at least half the edges. Any $`N^{1-o(1)}`$ labels in one mode now span its full row space, since otherwise restricting to them reduces the dimension sum without losing the exponent. Thus on the other two modes any bilinear expression vanishing on $`N^{2-o(1)}`$ pairs vanishes identically, by taking $`N^{1-o(1)}`$ fibers with $`N^{1-o(1)}`$ labels each and spanning twice.

In mode $`x`$ pick boundedly many pairs of labels $`(y,z)`$ whose $`x`$ slices collectively span the joint space and have $`N^{1-o(1)}`$ common neighbors. Indeed draw independent uniform pairs. For every fixed number $`k`$ of draws the expected common neighborhood is $`N^{1-o(1)}`$ by Jensen's inequality. Failure to span after $`k`$ equal to the joint dimension costs a power saving in probability, since at each step the pairs not increasing a proper current span are negligible by the preceding bilinear observation. Use all slices from each chosen pair. On the common neighbors the chosen basis values are integral and bounded by $`N^{\beta+o(1)}`$. Restrict to these labels, preserving a full exponent by the minimum degree. Repeat on the remaining modes, pruning when necessary. All earlier integral row functions stay valid. This gives integral row vectors of polynomial size in each mode.

For a set of integral vectors spanning dimension $`d`$, define $`\Delta`$ as the maximal absolute $`d`$-row determinant in a basis of the lattice they generate. Thus $`1\le\Delta\le N^{O(1)}`$. Under restriction to a subset of the same dimension, the maximum determinant in the old coordinates can only decrease, and conversion to a new lattice basis further divides by the index. Among further restrictions retaining a full exponent minimize the sum of the three limiting $`\log_N\Delta`$. This minimum is attained by a diagonal choice with errors tending to zero in the exponents. Prune degrees as above. In each mode every subset of size $`N^{1-o(1)}`$ now has full span, lattice index $`N^{o(1)}`$, and maximum determinant within a factor $`N^{o(1)}`$ of the original maximum. Otherwise restricting to that subset improves the selection by the minimum degree.

There are $`N^{2-o(1)}`$ pairs $`y,z`$ with $`N^{1-o(1)}`$ neighbors, using a uniform lower bound. For each such pair a factor $`N^{o(1)}`$ clears denominators of all slices for **all** $`x`$, by the lattice index. The absolute values on the full list are at most $`N^{\beta+o(1)}`$ by the determinant comparison and Cramer's rule. These bounds are uniform, since otherwise we could select violating subsets along the ultrafilter. Make the multiplier common by pigeonholing. Repeat for the retained full-exponent set of pairs, extending first across $`y`$ on $`N^{1-o(1)}`$ values of $`z`$, then across $`z`$. This proves the assertion.

The determinant selection also works for any fixed-dimensional list of other integral row features of polynomial size. Include minimizing their total span dimension before minimizing the logarithmic determinants. In a basis of maximal determinant rows, all coordinates have magnitude at most one, and the uniform uncentered second moment has smallest eigenvalue at least $`N^{-o(1)}`$. Otherwise all but a power-saving fraction of rows would have inner product at most a negative power of $`N`$ with a certain unit vector, forcing their maximal determinant to drop by a power.

## 2. A common residue sample

Choose a fixed $`0<\epsilon<1/2`$, put $`R=\lfloor N^\epsilon\rfloor`$, $`Q=N^{1-\epsilon}`$, and sample a uniform prime $`q\in[Q,2Q]`$ and a uniform $`t\in\mathbb F_q^\times`$. We use the prime number theorem for the supply of primes. In each mode, with $`|X|=N^{1-o(1)}`$, select the pairs

```math
x\in X,\quad 1\le a\le R,\quad x\equiv at\bmod q.
```

Let $`w_x`$ be fixed-dimensional real row vectors with entries bounded by one, whose uniform uncentered second moment has smallest eigenvalue at least $`N^{-o(1)}`$ in the given coordinates. For any fixed $`D`$ the sample has size $`(1+o(1))|X| R/(q-1)`$ and the sampled vectors

```math
(1,a/R,\ldots,(a/R)^D)\otimes w_x \tag{1}
```

have uncentered second moment with smallest eigenvalue at least $`N^{-o(1)}`$, with probability tending to one simultaneously for all three modes.

Here are details. For every fixed weight $`f(x)`$ bounded by one on a mode, define

```math
P(b)=\frac1{|X|}\sum_{x\equiv b\bmod q} f(x)
  \qquad(b\ne0).
```

For all but a vanishing fraction of candidate primes it satisfies

```math
(q-1)\sum_{b\ne0}|P(b)|^2\le N^{o(1)}
```

and only a power-saving fraction of labels are zero modulo $`q`$. The first bound follows by the second moment over primes, bounding identical-label terms by $`O(Q/|X|)`$ and using the divisor bound on each nonzero difference. The second follows similarly on each label. We can impose these estimates simultaneously for boundedly many weights, and for all three modes.

For $`0\le j\le 2D`$, all but a vanishing fraction of the primes satisfy

```math
\max_{\chi\ne1}
  \left|\frac1R\sum_{a\le R}(a/R)^j\chi(a)\right|\le N^{-\delta}
```

for some $`\delta=\delta(\epsilon)>0`$, with characters modulo $`q`$. To see this take an integer $`k`$ with $`R^k\ge Q^2`$ for large $`N`$ and write the $`k`$th power of the unnormalized sum as $`\sum_{n\le R^k} b_n\chi(n)`$. Then $`\sum |b_n|^2\le R^k N^{o(1)}`$ by the fixed-fold divisor bound. For a nonprincipal character modulo the prime $`q`$, the Gauss sum expansion and orthogonality over characters give

```math
\sum_{\chi\ne1}\left|\sum b_n\chi(n)\right|^2
  \le \sum_{b=1}^{q-1}\left|\sum b_n e^{2\pi i bn/q}\right|^2.
```

Indeed the Gauss sum of each such character has squared magnitude $`q`$, as follows by writing one nonzero residue as the other times a unit and summing the additive character. Over all these primes the fractions $`b/q`$ are separated on the circle by at least $`1/(4Q^2)`$. For a trigonometric polynomial $`G`$ of degree at most $`R^k`$ the sum of its squared values there is at most

```math
4Q^2\int |G|^2+2\int |G G'|\ll (Q^2+R^k)\int |G|^2
```

by disjoint intervals, integration of the derivative and Parseval. Hence the sum of the $`2k`$th powers of the normalized character sums over all nonprincipal characters and primes is $`N^{o(1)}`$. Choose $`2k\delta<1-\epsilon`$.

For an allowed prime, apply finite group Fourier expansion on $`\mathbb F_q^\times`$. As a function of uniform $`t`$,

```math
\frac{q-1}{R}\sum_{a\le R}(a/R)^j P(at)
```

has variance at most $`N^{-2\delta+o(1)}`$ by these two estimates. Its mean equals the independent average of $`f(x)(a/R)^j`$ up to a power-saving error. Thus with probability tending to one, all these estimates approximate the independent averages to a power saving for boundedly many weights. Use the constant weight one and the products of row coordinates. This gives the sample size and an entrywise power-saving approximation of the normalized sample moment of (1) by the independent moment. The latter has smallest eigenvalue at least $`N^{-o(1)}`$ by the hypothesis on $`w_x`$ and positive definiteness of the limiting moment matrix of $`1,s,\ldots,s^D`$ on $`[0,1]`$.
