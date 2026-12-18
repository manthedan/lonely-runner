# Arbitrary dependencies and the rank condition

[Main results and proof index](README.md)

## 1. Result

Let $`G`$ be a compact connected abelian group. Use finitely or countably many independent Haar variables $`x_j`$ in $`G`$. For finitely or countably many indices $`i`$ let $`A_i`$ be nonzero integral rows of finite support and let $`f_i:G\to[0,1]`$ be measurable, of means $`w_i`$. Assume

```math
\sum_i w_i<\infty.
```

If

```math
\sum_{i\in J} w_i
  <\dim_{\mathbb Q}\operatorname{span}\{A_i:i\in J\} \tag{1}
```

for every nonempty subset $`J`$ of the rows, including infinite subsets of finite rank, then

```math
\mathbb E\prod_i(1-f_i(A_i x))>0. \tag{2}
```

In particular a covering by countably many strips of finite total density requires a subfamily carrying at least its rank in density. With finitely many variables, infinite total density already gives this obstruction. The condition that the total be finite matters if the variables are countably infinite. For instance, on the circle use the coordinate forms and one semicircle on each. These strips cover up to a null set.

The proof uses an external result about one **fixed finite** hyperplane arrangement. The elementary [countable argument for independent directions](compact.md) does not require that input.

## 2. One finite product

Let $`L_i`$, $`1\le i\le K`$, be nonzero integral linear forms in $`d`$ variables. Suppose $`y_i>0`$ satisfy (1) for these forms. We will use

```math
\prod_{i=1}^K L_i^{\lceil p y_i\rceil}
\notin (X_1^p,\ldots,X_d^p)
  \quad\text{over }\mathbb F_p
  \quad\text{for all sufficiently large primes }p.
\tag{3}
```

Choose rational $`b_i/m>y_i`$ still satisfying (1), with $`b_i,m`$ positive integers. Set $`f=\prod L_i^{b_i}`$. Its log canonical threshold at the origin satisfies

```math
\operatorname{lct}_0(f)=
  \min_W\frac{\operatorname{codim} W}
{\sum_{i:W\subseteq\ker L_i} b_i}
  >\frac1m,
```

where $`W`$ ranges over proper intersections of the hyperplanes, including individual hyperplanes. Here the codimension equals the rank of the indicated forms, unchanged by extension of scalars to $`\mathbb C`$. The formula follows directly from [Teitler, Theorem 1.4, p. 3](https://arxiv.org/pdf/math/0610303#page=3), taking the full intersection lattice except the ambient space. Indeed the exponent at $`W`$ in the multiplier ideal first becomes positive when the parameter times the indicated sum reaches the codimension. Every such $`W`$ contains the origin. We use this theorem for multiplicities, avoiding the reciprocal misprint in the later Remark 3.2.

By [Mustaţă, Takagi and Watanabe, Theorem 3.4, p. 13](https://arxiv.org/pdf/math/0411170#page=13), the $`F`$-pure threshold at the origin of $`f`$ reduced modulo $`p`$ converges to $`\operatorname{lct}_0(f)`$. Apply their result to the fixed principal ideal $`(f)`$ and the maximal ideal of the origin. For all sufficiently large $`p`$ the threshold exceeds $`\lceil p/m\rceil/p`$. If $`f^{\lceil p/m\rceil}\in (X_1^p,\ldots,X_d^p)`$, raising to powers $`p^{a-1}`$ would give

```math
f^{p^{a-1}\lceil p/m\rceil}\in (X_1^{p^a},\ldots,X_d^{p^a})
```

for every $`a\ge1`$. By the [definition in their §1](https://arxiv.org/pdf/math/0411170#page=3), taking the limit of the maximal surviving exponent divided by $`p^a`$ would bound the threshold by $`\lceil p/m\rceil/p`$. Hence this power survives. Divisibility proves (3).

## 3. Uniform margins on subspaces

Drop zero-mean rows. This does not change the integral, since each nonzero row has Haar marginal. Combine proportional rows by using one primitive integral row $`A`$ per rational direction. Its old rows were $`c_i A`$ for nonzero integers $`c_i`$. Use the single function

```math
1-\prod_i(1-f_i(c_i\,\cdot))
```

over these indices. Its mean is at most their total by the union bound and surjectivity of nonzero integer multiplication. Thus (1) persists by applying it to unions of the old classes. In what follows use $`A_i,f_i,w_i`$ for this new list, now with distinct directions. We may suppose there is at least one row.

Fix an integer $`d\ge2`$ larger than $`\sum_i w_i`$. In the space of finitely supported rational rows, for each rational subspace $`W`$ of dimension at most $`d`$ put

```math
s(W)=\sum_{i:A_i\in W} w_i.
```

For each $`r\le d`$ the set of these values with $`\dim W\le r`$ is countable and compact. Indeed the rational row space is countable, so it has countably many finite-dimensional subspaces. In any sequence of subspaces of dimension at most $`r`$ pass to a subsequence along which membership of each rational row stabilizes. The set of eventually present rows is a subspace of dimension at most $`r`$ by testing finite linear relations and independence. The sums converge to its sum by summability.

For $`1\le r\le d`$ each of the resulting compact sets lies strictly below $`r`$ by (1). Hence one can choose $`t>1`$ near one such that $`t\sum_i w_i<d`$, all the scaled sets remain strictly below their respective positive ranks, and every $`t s(W)`$ avoids the positive integers. The last restriction excludes only countably many scalars. Thus we can take some $`\delta>0`$ so that

```math
\begin{aligned}
  &t\sum_i w_i\le d-20\delta,\qquad
    t s(W)\le r-20\delta\quad(1\le r\le d,\ \dim W\le r),\\
  &|t s(W)-n|\ge20\delta\qquad
    (\dim W\le d,\ n\in\mathbb Z_{\ge1}).
\end{aligned} \tag{4}
```

For $`\epsilon=\delta/2^{d+3}`$ choose a finite prefix of $`K`$ rows with subsequent total less than both $`\epsilon/100`$ and $`\delta/t`$. Set $`y_i=t w_i`$ on the prefix.

## 4. Passing to the tables

Take an integral matrix $`B`$ with $`d`$ columns whose rows are indexed by the variables and such that projection $`A_i\mapsto A_i B`$ preserves independence of every independent subset of size at most $`d`$ among the first $`K`$ rows. Only finitely many variables enter this condition. Choose the entries there avoiding finitely many proper algebraic conditions, and put the other rows of $`B`$ equal to zero. Thus the projected rank of any subset of the prefix equals its original rank truncated at $`d`$. This still holds modulo every sufficiently large prime $`p`$.

Use $`L_i=A_i B`$. These first $`K`$ forms with weights $`y_i`$ satisfy (1) by (4), including for subsets of projected rank $`d`$ by the total. Thus (3) holds for these fixed forms. Also the first $`K`$ directions $`\lambda_i`$ remain distinct modulo $`p`$ as $`d\ge2`$.

We check the argument of [the subspace estimate](flats.md#2-a-positive-fraction-independent-of-the-power). Choose $`p`$ large enough also for $`\max(K,d)/p\le\epsilon`$. The initial product with exponents $`(q/p)\lceil p y_i\rceil`$ survives by (3) and Frobenius, for every power $`q`$ of this prime. For a space $`W'`$ of rank less than $`d`$ over $`\mathbb F_p`$, let $`W`$ be the rational span of the original rows among the prefix whose projected reductions lie in $`W'`$. Its rank equals that of the selected projections. Moreover a prefix row is in $`W`$ exactly when its projection belongs to $`W'`$. This follows by preservation of truncated rank applied also after adjoining the row. Thus

```math
0\le t s(W)-\sum_{i:\lambda_i\in W'} y_i<\delta,
```

where the sum is over the prefix. In particular every such sum is at distance at least $`19\delta`$ from the positive integers. This gives exactly the separation used in the dilation argument, now allowing more than $`d-1`$ distinguished directions in $`W'`$. At rank $`d`$ use (4) for the total. These are all uses of independence in that estimate, so its positive lower bound still holds whenever

```math
\frac1q\sum_\lambda (h_\lambda-b_\lambda)_+\le\epsilon
```

for the same reference powers $`b_\lambda`$.

Apply [the fixed-torus sampling](compact.md#2-sampling-through-a-fixed-torus), with this matrix $`B`$ and the first $`K`$ rows. For a finite list one may append zero functions at arbitrary nonzero rows after this prefix. At every finite stage only finitely many variables occur, and translations by $`(Bz)v`$ preserve the joint Haar law. The prefix argument uses only surjectivity of the projected rows modulo $`q`$. Hence [the same error bounds](compact.md#3-a-uniform-missed-fraction) give the required inequality on combined degrees with probability at least $`1/2`$, with no active constant row there. The same uniform positive missed fraction proves (2).
