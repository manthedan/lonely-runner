# The relation-column tail at arbitrarily slow scale separation

[Main results and proof index](README.md)

Consider the [balanced presentation](README.md#1-two-tables-of-index-colors) with $`D=d+1`$, $`d\ge2`$, $`L=N^{1/d}`$ and a primitive prescribed column $`z`$. Write $`M=|Bz|\to\infty`$ and assume $`M=o(N)`$. At level $`m`$ use the auxiliary and independent phase laws for

```math
\begin{pmatrix}
B&0&0\\ N\theta&N&N\phi\\0&0&I_r
\end{pmatrix}.
```

The independent law gives all entries of $`\theta,\phi`$ independent uniform values modulo $`m`$. The auxiliary law is Haar probability on the subtorus $`\theta z=0\bmod m`$ with the offset phases still independent uniform. In a fixed compact frame chart write $`T=(J,H)`$ for the original horizontal index matrix of the representative, where $`J`$ has size $`d`$ by $`D`$ and $`H`$ has size $`d`$ by $`r`$.

The [ordinary Haar limits and the exact unfolding](../single-kernel/frames.md#1-uncolored-limit-and-comparison-law) apply here. Those two steps only need primitivity and $`M\to\infty`$ in the single-column case. For a continuous compact chart weight $`f`$ times a bounded multiplier $`b_N(T)`$, the auxiliary integral is

```math
\frac{m^{1-d-r}N^{1-D-r}}M
\sum_{W,T} b_N(T)\Psi_f(BJ,BH,W/M).
```

Here $`W\in\mathbb Z^D`$, $`JW=z`$, $`T\equiv(I_d,0,0)\bmod m`$, $`W\equiv (z,0)^T\bmod m`$ and $`J`$ has coprime maximal minors. The function $`\Psi_f(X,X',\Omega)`$ integrates the weight in the vertical coordinates subject to $`\det[X;y]=1`$ and $`y\Omega=0`$, where $`y`$ is the linear part of the vertical row. We use the normalization by singular values in [the unfolding](../single-kernel/frames.md#2-the-unfolding) for all affine delta integrals below.

We give two ingredients. First the columns $`W`$ with very long orthogonal basis vectors have negligible mass even with the number of admissible rows as weight. Second we use equality of unweighted Haar limits to pass to fixed prime cutoffs. In particular no polynomial lower bound on $`L/M^{1/d}`$ is required for the sieve.

## 1. Weighted lattice tails

Work on the fixed compact range of [the frame formula](../single-kernel/frames.md#2-the-unfolding), so $`|W|\asymp M`$ and every row $`j`$ of $`J`$ has size $`O(L)`$. We require $`W`$ primitive and $`JW=z`$. Its perpendicular lattice

```math
\mathcal L=\mathbb Z^D\cap W^\perp
```

has covolume $`|W|`$. Write $`a_1\le\cdots\le a_d`$ for its successive minima. We recall the elementary lattice estimates we use in fixed dimension. By Minkowski's second theorem the product of the minima is comparable to the covolume. There is a basis with $`i`$-th length $`O_d(a_i)`$, for instance by taking a shortest vector, projecting perpendicular to it, applying induction and lifting with components in the shortest direction at most half its length. The $`i`$-th projected minimum is at most $`a_{i+1}`$ since $`i+1`$ independent vectors project to rank at least $`i`$. The dual basis has $`i`$-th length $`O_d(1/a_i)`$ by the cofactor formula. It follows that each lattice translate has at most $`O_d(\prod_i(1+C L/a_i))`$ points in a ball of radius $`C L`$, by taking differences from one point in the ball and bounding their basis coefficients.

Fix a dyadic pattern in which $`k\ge1`$ minima exceed $`L`$, with these minima in $`[LR_i,2LR_i]`$ for powers of two $`R_i\ge1`$, indexed here by $`1\le i\le k`$. Each prescribed row equation has at most

```math
O\left(\frac N M\prod_i R_i\right)
```

solutions. Thus relative to the usual scale $`(N/M)^d`$ the count of $`J`$ may cost $`O(\prod_i R_i^d)`$. We show that among the full $`O(M^D)`$ box of $`W`$, the proportion with this pattern **and admitting the prescribed rows** is at most

```math
O\left((M/N)^k\prod_i R_i^{-d-1}\right). \tag{1}
```

Indeed the $`k`$ corresponding dual basis vectors are projections of integral vectors $`b_i\in\mathbb Z^D`$. This follows from saturation of $`\mathcal L`$, since an integral functional on it extends to the whole integer lattice. Hence for suitable real $`t_i`$ we have

```math
|b_i-t_i W|\ll 1/(LR_i),\qquad
\operatorname{rank}(W,b_1,\ldots,b_k)=k+1.
```

Fix any nonzero entry $`z_j`$ of $`z`$. Taking inner products with the $`j`$th row of $`J`$ gives

```math
\|t_i z_j\|\ll 1/R_i. \tag{2}
```

Since $`|z_j|\ll ML`$, both bounds persist with enlarged constants when each $`t_i`$ varies by at most $`c/(MLR_i)`$ for a fixed small $`c>0`$. Work modulo one in each $`t_i`$, changing $`b_i`$ by integral multiples of $`W`$ as necessary.

At fixed parameters $`t_i`$, each coordinate position of $`(W,b_1,\ldots,b_k)`$ is an integral point of the same symmetric parallelepiped

```math
|w|\le C M,\qquad |b_i-t_i w|\le C/(LR_i)\quad(1\le i\le k).
```

If any matrix contributes, this body contains $`k+1`$ linearly independent such points by the rank condition. Its number of integer points is therefore $`O(M/\prod_i(LR_i))`$. To see the volume bound directly, scale the body linearly to a unit box. The image lattice then has last minimum bounded, so the basis estimate above bounds the count by a constant times its reciprocal covolume. Thus the number of possible matrices for these parameters is at most

```math
O\left((M/\prod_i(LR_i))^D\right).
```

The parameter region in (2) has measure $`O(\prod_i R_i^{-1})`$ because $`z_j`$ is a nonzero integer. Divide the integrated count by the parameter box volume $`\gg\prod_i(MLR_i)^{-1}`$ supplied by each admissible $`W`$, and by $`M^D`$. This yields (1).

After charging the row weights, each pattern costs $`O((M/N)^k\prod_i R_i^{-1})`$ in the normalized frame integral. Indeed the offsets contribute $`O(N^r)`$ and the other factors cancel by the exact prefactor above. The geometric series over the dyadic choices converges. Thus the total mass with any $`a_i>L`$ is $`O(M/N)=o(1)`$. When all $`a_i\le L`$ the row bound is already $`O(N/M)`$, so the [ordinary transverse estimate](../single-kernel/geometry.md#1-a-typical-transverse-lattice) permits restriction to regular $`W`$ with basis lengths comparable to $`M^{1/d}`$, at total cost $`O_f(\eta)`$ for any fixed exceptional proportion $`\eta`$.

## 2. Fixed prime cutoffs

Fix the exceptional proportion $`\eta`$ and keep regular primitive $`W`$ from §1. Impose the full row rank test on $`J`$ only at primes through $`P`$ away from the principal level. This enlarged nonnegative mass is an upper bound for the original mass on these $`W`$. Its Riemann calculation for any fixed nonnegative compact frame weight is exactly the one in [the unweighted comparison](../single-kernel/frames.md#4-the-mass-of-the-exceptional-matrices), with the finite rank cutoff. Indeed the affine-row mesh is $`O(M^{1/d}/L)=o(1)`$ at each fixed residue. The sieve for $`W`$ itself in its full box concerns only a single column of length $`O(M)`$ with $`D`$ coordinates. Its large-prime tail is still negligible by the ordinary primitive-vector bound. In particular on passing to the continuous integral for these regular $`W`$, the error from reinstating all primitive $`W`$ in that integral is $`O_f(\eta)`$, using the uniform $`O_f(M^{-D})`$ bound on each continuous summand.

The combined residue factors and continuous integral agree with the independent-law limit up to $`O_f(\eta)+o_{P\to\infty}(1)`$ after the upper limit in $`N`$. The fixed prime factors through $`P`$ are exactly those of the independent frame law, and the omitted factors differ from one by $`O_d(\sum_{p>P}p^{-2})`$. The exact unmarked auxiliary mass has that same independent limit. Its mass on omitted $`W`$ is $`O_f(\eta)`$ by §1. Subtraction therefore shows that **the excess from imposing only the fixed prime tests on regular $`W`$** is $`O_f(\eta)+o_{P\to\infty}(1)`$ in upper limit. This suffices for arbitrary bounded masks by domination with a nonnegative compact weight. We take $`N\to\infty`$ before $`P\to\infty`$ and then $`\eta\to0`$.
