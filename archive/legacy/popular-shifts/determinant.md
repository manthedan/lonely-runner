# A determinant for one shift or a short progression

[Main results and proof index](README.md)

A shift in this argument is a difference $`v b-y a`$. Its fixed large divisor $`X`$ may be smaller than the products $`v b`$ and $`y a`$ by a power. We use the divisibility by each row label and by a large power of the column label. A space of homogeneous forms with prescribed vanishing order supplies the column factor. We give a single proof for the fixed shift and progression cases.

## 1. The two cases

All exponents are to base $`N\to\infty`$, with subpower errors uniform on each family. Take two sets of positive integers $`y,v`$, of cardinality at most $`N^{1+o(1)}`$ each, with uniform sizes $`N^{\beta+o(1)}`$ on both sides. Suppose the fixed positive integer $`X=X(N)`$ has exponent $`x>\beta`$ and

```math
(y,X),(v,X)=N^{o(1)}.
```

Fix real exponents $`k,\ell,\beta`$ in either of the following ranges.

| Case | Conditions |
|---|---|
| Fixed | $`.948\le k\le1,\quad \ell=0,\quad 1.650+2(1-k)\le\beta\le1.754`$ |
| Progression | $`1/2<k\le1,\quad\ell=1-k,\quad 1.650\le\beta\le1.754`$ |

**Theorem.** There cannot be $`N^{1+k+\ell-o(1)}`$ distinct pairs $`(y,v)`$ supporting

```math
Xz+y a=v b,\qquad 0<|a|,|b|\le N^{k+o(1)},
  \qquad 0<|z|\le N^{\ell+o(1)}. \tag{1}
```

In the fixed case the theorem includes a single nonzero shift $`X`$ by taking $`z=1`$. For that specialization one can equivalently count solutions. Indeed $`(y,v)`$ divides $`X`$, so it is subpower and $`k<\beta`$ gives uniqueness at each pair.

We first identify the modular record that leads to a contradiction. Then we prove the determinant inequality used to construct the record. The [local equation argument](support.md) and [recovery and count](records.md) complete the proof, with the numerical thresholds given [separately](numbers.md).

Assume there are that many pairs and choose one witness per pair. At fixed $`v,b,z`$ there are only subpower possibilities for $`y,a`$ by factoring the nonzero product $`v b-Xz`$. The symmetric statement holds at fixed $`y,a,z`$. We may therefore retain the exponent of the count and assume

```math
\begin{gathered}
|a|,|b|=N^{k+o(1)},\qquad |z|=N^{\ell+o(1)},\\
(ab,X),(ab,z),(a,b)=N^{o(1)}.
\end{gathered} \tag{2}
```

Small coordinates cost a power for each fixed exponent loss, and the gcd bounds follow by listing divisors of $`X`$ and nonzero $`z`$, since $`(a,b)\mid Xz`$. Use cutoffs tending to zero sufficiently slowly. In particular

```math
(a,v),(z,v),(y,v)=N^{o(1)},\qquad
x\le\gamma:=\beta+k-\ell.
```

For the first bound use $`(a,v)\mid Xz`$. For the second discard large values of $`(z,v)`$ directly by counting $`v,b,z`$ and listing divisors of $`v`$ in the $`z`$ range. This costs a power for each fixed positive gcd exponent. Then $`(y,v)\mid Xz`$ gives the third bound.

## 2. What the record must do

Put $`d=k+\ell`$. Consider a retained set of $`D_0`$ entries on $`A`$ columns $`v`$ with a modulus $`P`$ of exponent $`p`$, on which

```math
D_0\ge N^{1+\eta},\qquad D_0\ge A N^{d-o(1)},\qquad
a/z\equiv f(y)\pmod P \tag{3}
```

for some fixed $`\eta>0`$. Here $`X,v,a,b,z`$ are units modulo $`P`$. We claim this is impossible if

```math
p>1+k-\ell-\beta. \tag{4}
```

The trivial modulus is allowed. In particular this proves the progression case already for $`k<.825`$ by taking all retained pairs and $`P=1`$. The same applies whenever $`\beta>2k`$ in that case.

Indeed (3) prescribes $`a/(v b)`$ at each row since this fraction is $`(a/z)/(X+y a/z)`$. Two entries in one row with data $`v,a,b,z`$ and $`v',a',b',z'`$ satisfy

```math
v'a b'-v a'b=X(a z'-a'z)\equiv0\pmod P.
```

The pairs with zero on the left cost $`D_0 N^{o(1)}`$ in total. Given one entry, $`a'/z'`$ is fixed, hence $`a',z'`$ have subpower choices by (2). Factor $`v'b'`$ for each choice.

Fix the two columns and consider the remaining pairs. Write $`(U,V)=(a b',a'b)`$ as an ordered pair and sort by the dyadic gcd size $`N^{\theta+o(1)}`$. The ratios $`U/V`$ lie within $`N^{x-\gamma+o(1)}`$ of $`v/v'`$. Two distinct ratios are separated by at least $`N^{x+p-4k+2\theta-o(1)}`$. Indeed $`v'U-vV`$ is divisible by $`XP`$, the gcd removed from $`U,V`$ has only subpower gcd with $`XP`$, and so does $`v'`$. Take the cross determinant after gcd removal.

At one ratio there are at most $`N^{\min(\theta,2\ell)+o(1)}`$ choices of row. For the first bound choose the gcd and factor the products. Then $`y`$ is determined modulo $`X/(a,X)`$, which has exponent $`x>\beta`$. For the second write

```math
a=r a_0,\quad a'=r a'_0,\quad b=s b_0,\quad b'=s b'_0,
  \qquad r=(a,a'),\quad s=(b,b').
```

The gcd of $`a_0 b'_0`$ and $`a'_0 b_0`$ is subpower by (2). Their ratio determines these four signed factors up to subpower choices. Choose $`z,z'`$ in at most $`N^{2\ell+o(1)}`$ ways. Then $`s`$ divides $`X(a_0z'-a'_0 z)`$, and $`r`$ divides $`v s b_0-Xz`$, both nonzero. This proves the bound.

Consequently the exponent of the nonzero pairs at fixed columns is at most

```math
\max(2\ell,4k-\gamma-p)<2d-1,
```

by $`k>1/2`$ and (4). Summing over column pairs and adding the zero pairs contradicts the Cauchy lower bound $`D_0^2 N^{-1-o(1)}`$ over all rows, as claimed.

## 3. A space with prescribed vanishing order

It remains to produce the record. Henceforth $`k\ge.825`$ and $`\beta\le 2k`$. At one column take $`j`$ ordinary rows $`y_i`$, with $`5\le j\le8`$, and their slopes $`a_i/z_i`$. The scalar entry is the known integer $`X`$. The list data consist of the labels $`y_i`$, the earlier modulus $`P`$ and the residues $`a_i/z_i`$ there, together with the fixed graph data. We start with $`P=1`$ and use only entries where $`X,v,y_i,a_i,b_i,z_i`$ are units at the earlier modulus.

We use homogeneous polynomials of degree $`M`$ in $`u_0,\ldots,u_j`$. Let $`\mathbf D=(E,D,\ldots,D)`$ be the coordinate degree caps, and $`n_q(\mathbf D)`$ the number of exponent vectors under the caps of total degree $`q`$. Write $`n_q=n_q(\mathbf D)`$ and $`L=\sum_i D_i`$. Take the subspace $`\mathcal V`$ of these degree-$`M`$ forms over the rationals that vanish to order at least $`h`$ at

```math
(1,-1,\ldots,-1),
  \qquad 0<h\le M,\quad M+h-1<L.
```

The dimensions and coordinate filtration sums are

```math
\begin{aligned}
  n=\dim\mathcal V&=n_M-n_{h-1},\\
  \omega_i:=\sum_{a\ge1}\dim\{F\in\mathcal V:u_i^a\mid F\}
  &=\sum_{a=1}^{\min(D_i,M-h)}
    \left(n_{M-a}(\mathbf D-a\mathbf e_i)
    -n_{h-1}(\mathbf D-a\mathbf e_i)\right).
\end{aligned} \tag{5}
```

Here and below $`\mathbf e_i`$ is a unit vector.

For a proof, the order $`q`$ evaluation matrix at any point with no zero coordinate reduces by diagonal scaling to the matrix with entries $`\prod_i\binom{e_i}{s_i}`$, where $`|e|=M`$, $`|s|=q`$. In this paragraph total degrees are denoted by vertical bars. Terms of orders below $`q`$ lie in the same span by homogeneity, or by raising one index at a time using $`|e|=M`$. The matrix has row rank $`n_q`$ when $`q\le M`$ and $`q+M\le L`$. Indeed up to nonzero row and column scalings its transpose is multiplication by $`(\sum u_i)^{M-q}`$ in the quotient by $`(u_i^{D_i+1})_i`$.

To verify injectivity directly let $`U`$ be multiplication by $`\sum u_i`$ in this quotient, and put

```math
V u^e=\sum_i e_i(D_i+1-e_i)u^{e-\mathbf e_i}
```

with zero terms omitted. These are adjoints for the orthogonal monomial basis of squared norms $`\prod_i e_i!D_i!/(D_i-e_i)!`$. On degree $`a`$ the commutator $`VU-UV`$ is multiplication by $`L-2a`$. For a vector $`f`$ of degree $`b`$ killed by $`V`$,

```math
VU^r f=r(L-2b-r+1)U^{r-1} f.
```

The degree-$`q`$ space is spanned by $`U^{q-b}f`$ with such $`f`$, $`0\le b\le q`$, by repeatedly splitting off the orthogonal complement of the range of $`U`$. Use orthogonal bases for those kernels. Their images $`U^{M-b}f`$ are orthogonal by adjointness and the formula, and nonzero for nonzero $`f`$ since $`M\le L-q`$. This proves the rank claim.

Take $`q=h-1`$. This gives $`n`$ by the order conditions. Factoring out $`u_i^a`$ preserves the required order at the specified point, so the same calculation with decreased cap and degree gives the formula for $`\omega_i`$. In particular $`\omega_i=\omega_1`$ for $`i>0`$.

## 4. Differential determinant

Substitute $`u_0=R_0`$, $`u_i=y_i R_i`$ in $`\mathcal V`$, obtaining a homogeneous space in $`R`$. At each relevant column $`v`$ put $`R_0=X`$, $`R_i=a_i/z_i`$. Apply the [normal-space procedure](../branches/normals.md#2-good-columns-and-short-vectors) to this space. Explicitly, on the collection of columns with the given residues, take spaces $`V_r`$ of its forms vanishing to order at least $`r`$ on all those points, for $`1\le r\le M`$. Use bases of polynomial height with distinct leading exponents as in that procedure. For the transformed gradient space use gradients of the indicated basis partials of order below $`r`$, transformed as follows. Write $`g_i=(a_i,z_i)`$, and for a gradient $`G`$ put

```math
H_i=\frac{g_i}{z_i^2}G_i\ (i>0),\qquad
H_0=\frac1v\sum_{i=1}^j\frac{a_i b_i}{z_i^2}G_i.
```

The scalar entry has a special role. By Euler's identity and (1), the same entry is

```math
H_0=\frac1{v^2}\left(-X^2 G_0+
  \sum_{i=1}^j y_i\frac{a_i^2}{z_i^2}G_i\right).
```

This last formula defines a nonsingular triangular transform, the same on all subtuples upon extending gradients by zero. It preserves every ordinary support. Its output annihilates the product labels

```math
h_0=-v,\qquad h_i=a_i b_i/g_i.
```

Put $`\sigma=2k-\beta\ge0`$. Use a cutoff $`N^\delta`$ on ordinary entries and $`N^{\delta+\sigma}`$ on the scalar entry. Remove all columns whose transformed span contains a nonzero integral vector within these bounds. Recompute on the remaining collection, stopping after no removals. Keep all equations used, including those on the final good collection. The number of rounds is bounded by monotonicity of the space dimensions. All equations come from the stated list data, using Gaussian elimination in bounded dimensions on data of polynomial height.

Suppose the good collection is nonempty. Define

```math
J=\sum_{r=1}^M\dim V_r,\qquad
W=\sum_{q=0}^{M-1}(n-n_q)_+.
```

The determinant inequality for $`p=[P]`$ is

```math
p W\ \le\
\big(\gamma M+jD\ell-\beta h\big)n
  -\gamma\omega_0-j\beta\omega_1
  +(\beta+p-d-\delta)J. \tag{6}
```

To prove it, take an integral basis of $`\mathcal V`$ of bounded coefficients adapted to the $`u_0`$ filtration, so that the least $`u_0`$ exponents in these basis polynomials sum to $`\omega_0`$. All dimensions and caps are fixed, independently of $`N`$. The columns have entries

```math
v^{-h}\left(\prod_i z_i^D\right)
F(X,y_1a_1/z_1,\ldots,y_ja_j/z_j).
```

These are integral. Expand $`F`$ as a homogeneous polynomial in $`u_0,u_1+u_0,\ldots,u_j+u_0`$. Every term has total exponent at least $`h`$ among the last $`j`$ factors, since $`F`$ vanishes to order $`h`$ at the specified point. Each exponent there is at most $`D`$. Now $`X+y_i a_i/z_i=v b_i/z_i`$, which clears the division by $`v^h`$.

For integral perturbations take $`B=P\prod_i(v,z_i)`$ and solve

```math
a_i' z_i-a_i z_i'=Bv g_i,\qquad |z_i'|\le |z_i|N^{o(1)}.
```

Choose solutions with $`b_i'=(X z_i'+y_i a_i')/v`$ integral. Indeed first solve with $`P`$ instead of $`B`$ by Bézout. Multiplication by $`z_i`$ makes the numerator of $`b_i'`$ divisible by $`v`$, so scaling the solution by $`\prod_i(v,z_i)`$ ensures the divisibility. The initial solution may have $`|z_i'|\le|z_i|`$ before scaling, which gives the displayed bound. By (2),

```math
|a_i'|,|b_i'|\le N^{p+\beta-\ell+o(1)}.
```

Perturb formally with independent parameters $`\tau_i`$ by

```math
\begin{aligned}
  \widetilde v&=v-BX\tau_0,\\
  \widetilde a_i&=a_i+\tau_i a_i',\qquad
    \widetilde b_i=b_i+\tau_i b_i',\\
  \widetilde z_i&=z_i+\tau_i z_i'-B\tau_0\widetilde b_i.
\end{aligned}
```

This preserves (1) as a polynomial identity, keeping $`X`$ unchanged. Hence the perturbed column is an integral polynomial after the indicated division by $`\widetilde v^h`$. The slope differential paired with $`G`$ gives precisely $`Bv`$ times $`H`$. In particular the scalar parameter enters through the ordinary denominators.

Use the greedy differential columns of the normal-space procedure. These give a nonsingular determinant of $`n`$ integral columns of total order $`J`$. For the lower bound use the actual integral directions. For the upper bound use projected directions with entries $`O(N^{-\delta})`$ on the ordinary slots and $`O(N^{-\delta-\sigma})`$ at zero. This follows exactly by the [projection lemma](../nine-rows/tangent.md#2-a-lattice-observation) with the stated cutoffs. Write $`A`$ for the diagonal of cutoffs, and $`L_*`$ for the transformed gradient space at one point. In the scaled coordinates orthogonally project $`A\mathbb Z^{j+1}`$ to $`A^{-1}L_*`$. Its dual there is $`A^{-1}(L_*\cap\mathbb Z^{j+1})`$, whose shortest nonzero length exceeds one by the removal test. Thus the projected lattice has linearly independent directions spanning the space, with bounded lengths. Their lifts are integral in the original coordinates. The projected directions after undoing the scaling satisfy the required entry bounds, and their differences from the lifts belong to $`L_*^\perp`$.

Indeed in pairing with $`V_r`$, all lower order terms drop out in order $`r`$ and each direction enters through the stated slope differential applied to gradients of order-$`(r-1)`$ partials. Thus projection changes order-$`r`$ columns only by the span of lower orders. The annihilator of orders below $`r`$ is $`V_r`$. The ordinary directions already differentiate all ordinary slots, and vanishing in this chart gives vanishing in homogeneous coordinates since $`X\ne0`$. This gives the sum $`J`$ and shows the argument works in the prescribed space.

The absolute determinant is bounded below by

```math
N^{pW+x\omega_0+j\beta\omega_1-o(1)}. \tag{7}
```

There are two sources of divisibility.

* For the modulus $`P`$, perturbations preserve the residues formally since $`z_i`$ are units. Expand the evaluation vector around any fixed simultaneous lift of the prescribed residues of the $`R_i`$, including $`R_0=X`$. One may use a lift with all coordinates nonzero. A term of total order $`q`$ in the differences is divisible by $`P^q`$, with denominators invertible at $`P`$, also after extracting the perturbation coefficients. The vectors up through order $`q<M`$ lie in a space of dimension at most $`n_q`$ by homogeneity and the evaluation matrix in §3. This bound holds in the prescribed subspace by restriction. Every nonzero term of the expanded determinant therefore uses total order at least $`W`$.

* Expand by Cauchy–Binet using the coefficient matrix of the chosen basis on the degree-$`M`$ monomials. For any nonzero maximal minor of this matrix the selected exponents in coordinate $`i`$ have sum at least $`\omega_i`$. Indeed for each $`a`$ at least as many selected monomials must have exponent at least $`a`$ as the dimension of the subspace of forms divisible by $`u_i^a`$, since restriction to the selected monomials is injective. Thus the evaluation factors include $`X^{\omega_0}\prod_i y_i^{\omega_i}`$ also after differentiation. The separate monomial evaluations may have denominators, but only powers of $`v`$ of bounded degree from expanding $`\widetilde v^{-h}`$. The powers of $`\widetilde z_i`$ clear in each monomial. Over the boundedly many columns in the determinant those denominators have subpower gcd with $`X\prod_i y_i`$ by §1, since every column is adjacent to all the given rows.

Choose the primes of $`P`$ to avoid also the ordinary labels $`y_i`$, so the divisibilities combine as asserted.

For the real bound use the basis adapted to $`u_0`$. At zero derivative order, in a row of least $`u_0`$ exponent $`a`$ the upper exponent is

```math
\gamma M+jD\ell-\beta h-(\gamma-x)a.
```

This follows from $`x\le\gamma`$, $`|y_i a_i|=N^{\beta+k+o(1)}`$ and $`|z_i|=N^{\ell+o(1)}`$. For each ordinary derivative add at most $`p+\beta-d`$ and for each scalar derivative add at most $`p+k-\ell`$, before projection. These bounds follow factor by factor from the perturbations. In $`\widetilde z_i`$ the mixed coefficient $`B b_i'`$ costs at most $`2p+\beta-2\ell`$ over $`\ell`$, exactly the sum of the two bounds. In $`\widetilde v^{-h}`$ use $`x-\beta\le k-\ell`$. Since the scalar cutoff includes the additional $`\sigma=(k-\ell)-(\beta-d)`$, each projected derivative adds at most $`p+\beta-d-\delta`$. Consequently the upper exponent is

```math
(\gamma M+jD\ell-\beta h)n-(\gamma-x)\omega_0
  +(p+\beta-d-\delta)J.
```

Comparing with (7) gives (6).
