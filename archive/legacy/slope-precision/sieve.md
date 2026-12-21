# A weighted determinant of growing degree

[Main results and proof index](README.md)

## 1. Either a height bound or one common integer

Put

```math
L=\log N,\qquad J=\sqrt{L\log L}.
```

Fix a positive integer $`d`$ and a constant $`B>0`$. Take integral rows $`j_i`$ of length $`d`$ with every square minor of their matrix $`O(N)`$. Repetitions are allowed. Give the rows nonnegative weights summing to one. Attach integers

```math
1\le c_i\le T,\qquad 1\le |A_i|\le P,\qquad
1\le |U_i|\le Q.
```

Assume the total weight at any one integer $`c`$ is at most $`L^B/T`$, with

```math
L^C\le T,\qquad T,P,Q\le N^{O(1)}
```

for a sufficiently large $`C=C(B,d)`$. Suppose there are integers $`W>0,y`$ of polynomial size with $`(W,y)=1`$, and a fixed rational linear function $`f`$ on the rows, such that

```math
c_i U_i f(j_i)\in\mathbb Z,\qquad
y A_i+c_i U_i f(j_i)\equiv0\pmod W. \tag{1}
```

**Lemma.** One of the following holds.

* $`\log W\le \log N+\log P+2d\log Q+O_{B,d}(J)`$.
* There is a nonzero integer $`D`$ of absolute value at most $`\exp(L^3)`$ such that

```math
c_i\mid D A_i \tag{2}
```

on rows of total weight at least $`1/L`$.

All constants in the polynomial size hypotheses are fixed. They may affect when the estimate begins to hold. No height estimate on $`f`$ is needed.

This is a version of [the one-coordinate determinant](../slope-sieve/sieve.md) with degree tending to infinity. Two changes matter. We select a subspace by its weight per dimension, and sum over all rows at the same index in the large sieve.

## 2. Selecting rows by density

Use

```math
K=\left\lceil\sqrt{L/\log L}\right\rceil,\qquad n=d(K+1)+K.
```

Replace row $`i`$ by the row of $`n`$ integers with blocks

```math
c_i^k U_i j_i\quad (0\le k\le K),\qquad
c_i^k A_i\quad (0\le k<K). \tag{3}
```

All rows are nonzero. Among positive-weight subfamilies maximize total weight divided by real rank, breaking ties by taking smallest rank. The selected family has weight at least $`1/n`$ and rank $`m\le n`$. After normalizing its weights $`\omega_i`$ to sum to one, any proper subspace of dimension $`a>0`$ in the row span has weight strictly below $`a/m`$.

In coordinates on this span let $`v_i`$ denote the rows as column vectors. There is a real map $`R`$ of determinant one such that the vectors $`u_i=R v_i/|R v_i|`$ satisfy

```math
\sum_i\omega_i u_i u_i^\top=I_m/m. \tag{4}
```

We justify existence, since the ranks are growing. For each fixed instance, a minimizing sequence for $`\sum_i\omega_i\log |R v_i|`$ cannot have unbounded norm. Otherwise take a subsequence on which its ordered right singular frames converge. Write the singular values as $`\sigma_1\ge\cdots\ge\sigma_m`$. For each $`i`$, let $`a_i`$ be its first nonzero coordinate in the limiting frame. Then $`|R v_i|\gg_N\sigma_{a_i}`$, where constants here can depend arbitrarily on this instance. The sum to minimize is bounded below, up to such an additive constant, by

```math
\sum_{k<m}\left(\sum_{a_i\le k}\omega_i-\frac{k}{m}\right)
\log(\sigma_k/\sigma_{k+1}).
```

Indeed $`\prod_k\sigma_k=1`$. Each parenthesis is strictly positive by the subspace property. Along a subsequence the displayed sum therefore tends to infinity, a contradiction. Compactness now gives a minimum. Differentiating there by left multiplication by $`\exp(tH)`$ for symmetric traceless $`H`$ gives (4).

## 3. Polynomial kernel and minors

Work on the selected rows. Allow rational polynomial columns with degrees at most $`K`$ in the first $`d`$ places and $`K-1`$ in the last. The kernel consists of those $`F`$ such that

```math
(U_i j_i,A_i)\,F(c_i)=0
```

throughout. By minors it has a spanning family of integral coefficients of logarithmic height $`O(n K L)=O(L^2)`$. This follows from the entry bounds of (3), and applies also after imposing vanishing of the first $`d`$ constants. If in this latter subspace the last constant can be nonzero, one such integral column gives (2) at once with $`D`$ its last constant. We may therefore exclude that possibility.

Use the [descending-degree choice](../slope-sieve/sieve.md#2-selecting-columns-in-descending-degree) on (3), taking the $`A`$ column first within each degree. Let $`d+1-r`$ be the dimension of the span of the kernel over the rational function field, witnessed by a nonzero minor $`\mathcal D(T')`$ of that order on integral basis columns. Use $`\mathcal D=1`$ if the order is zero. Its degree is $`O_d(K)`$ and the logarithmic height of its coefficients is $`O(L^2)`$. We have $`r\ge1`$ since otherwise $`\mathcal D`$ vanishes at all selected indices, impossible since their number is at least $`T/(n L^B)`$.

All $`K`$ columns in $`A`$ are selected. Indeed a dependence on higher degrees divided by the corresponding power of $`c_i`$ would give the excluded kernel column. There are at least $`r`$ selected columns at each degree below $`K`$ since independent dependencies at a degree give kernel elements with independent constants after division. For the sum $`E`$ of the selected degrees, as in that calculation,

```math
E\le K m-rK(K+1)/2\le J_0:=\sum_{a=0}^{m-1}\lfloor a/r\rfloor.
```

For a determinant $`\Delta`$ of these $`m`$ columns on any $`m`$ rows one has

```math
W^K\mid\Delta,\qquad
|\Delta|\le m!\,(C_0 N)^{K+1} Q^{m-K} P^K T^E \tag{5}
```

for a fixed $`C_0\ge1`$. Indeed replace the $`k`$th column in $`A`$ by $`c_i^k(y A_i+c_i U_i f(j_i))`$, in increasing order of $`k`$. Each addition belongs to the rational span of unchanged higher columns. The new determinant equals $`y^K\Delta`$ and integrality in (1) gives the required divisibility. For the size estimate expand by the groups of digit columns of each degree and apply the minor bounds separately after factoring out the row multipliers.

If the $`m`$ indices coincide modulo a prime $`p`$ at a residue $`b`$ with $`p\nmid\mathcal D(b)`$, then $`p^{J_0}\mid\Delta`$. This is exactly [the polynomial expansion in the second divisor](../slope-sieve/sieve.md#3-a-second-divisor). After multiplying each row by $`\mathcal D(c_i)`$ it is an integral linear combination of $`r`$ fixed polynomial rows evaluated at $`c_i`$. Expand them in powers of $`c_i-b`$. Repeated coefficient vectors give zero, so at most $`r`$ vectors may occur at any one order.

## 4. A full-rank residue

Take $`P_0=T L^{-B-20}`$ and, for example, $`C=4B+100`$. We have $`P_0^2\ge T`$. All primes in $`[P_0,2P_0]`$ except $`O(L^2)`$ avoid $`W`$ and the content of $`\mathcal D`$. Each remaining prime has at most $`O_d(K)`$ excluded residues. Every index now has weight at most $`n L^B/T`$, so each residue has weight at most

```math
(1+T/P_0)n L^B/T.
```

Thus at least half the weight is at permitted residues.

Apply [the large sieve estimate (7)](../slope-sieve/sieve.md#4-retaining-the-rank-in-a-residue-class) to the entries of the matrices

```math
F_c=\sum_{i:c_i=c}\omega_i(u_i u_i^\top-I_m/m).
```

Their sum is zero by (4), and their squared Frobenius norms sum to at most $`nL^B/T`$ since each summand has norm at most $`\omega_i`$. Consequently the sum over the primes and residues of the squared Frobenius norms of the residue sums is $`O(P_0 n L^B/T)`$. If every permitted class has rank below $`m`$, each of its matrices has norm at least the class weight divided by $`m`$, by testing a missing direction. Cauchy and the prime count therefore give a lower bound $`\gg1/(m^2\log P_0)`$, impossible with these parameters.

Choose a permitted full-rank class and $`m`$ independent rows there. Then $`\Delta\ne0`$, so (5) and the second divisor give

```math
K\log W\le (K+1)\log N+(m-K)\log Q+K\log P
  +(B+20)n^2\log L+O(K+\log m!).
```

Dividing by $`K`$ proves the lemma.
