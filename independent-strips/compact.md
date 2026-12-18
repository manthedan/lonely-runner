# Countably many strips on compact connected groups

[Main results and proof index](README.md)

This proves the countable extension of [Theorem 1](README.md#1-the-strip-estimate). Use integral linear forms $`A_i`$ on $`m\ge d`$ variables, every at most $`d`$ of them independent over $`\mathbb Q`$. Take measurable $`f_i:G\to[0,1]`$ of means $`w_i`$ on a compact connected abelian group. We prove

```math
\sum_{i\ge1}w_i<d,\quad w_i<1\ \text{for all }i
  \quad\Longrightarrow\quad
\int_{G^m}\prod_{i\ge1}(1-f_i(A_i x))\,dx>0. \tag{1}
```

## 1. A margin for all small subset sums

Since $`w_i\to0`$, their values together with zero form a countable compact set. Sums of at most $`d-1`$ elements of this set, even with repetitions, form another countable compact set. Choose $`t>1`$ close enough to one that

```math
\sup_i t w_i<1,\qquad \sum_i t w_i<d
```

and such that scaling the latter compact set of sums by $`t`$ avoids all positive integers. There are only countably many forbidden $`t`$, and the resulting separation from positive integers is uniform by compactness. Thus for some $`\delta>0`$, the weights $`y_i=t w_i`$ satisfy [the three margins](flats.md#2-a-positive-fraction-independent-of-the-power) on every finite prefix.

Put $`\epsilon=\delta/2^{d+3}`$ and choose a fixed $`K\ge d`$ with $`\sum_{i>K}w_i<\epsilon/100`$. Choose an integer $`m`$ by $`d`$ matrix $`B`$ so that the first $`K`$ rows $`A_i B`$ retain $`d`$-wise independence. This avoids finitely many proper algebraic conditions. We require no independence property of the subsequent rows after this change.

## 2. Sampling through a fixed torus

For each $`n\ge K`$ choose a finite torus quotient $`T_n`$ of $`G`$ on which there are $`[0,1]`$-valued approximations $`f_{i,n}`$ to the first $`n`$ functions with

```math
\sum_{i\le n}\|f_{i,n}-f_i\|_1\le 1/n.
```

Use finite character images as in [the finite proof](limits.md#2-compact-connected-abelian-groups), retaining all earlier characters so that the quotients project onto one another. Fix $`n_0\ge K`$ with $`1/n_0<\epsilon/100`$ and denote $`T_{n_0}`$ by $`T_0`$, and $`f_{i,n_0}`$ by $`f_{i,0}`$.

In integral coordinates on the tori, the homomorphism $`T_n\to T_0`$ for $`n>n_0`$ is given by a full-row-rank integer matrix $`P_n`$. Choose an integer matrix $`J_n`$ and a positive integer $`M`$ depending on $`n`$ such that

```math
P_n J_n=M I.
```

This is possible by clearing denominators in a rational right inverse, also allowing trivial tori. We use one large prime $`p`$ chosen independently of $`n`$, and set

```math
q=p^{1+\nu_p(M)},\qquad M'=M/p^{\nu_p(M)}.
```

Take $`x`$ Haar on $`T_n^m`$, and $`W`$ independently uniform among the vectors with entries $`0,\ldots,p-1`$ in the coordinates for $`T_0`$. Put $`v=J_n W/q`$ in $`T_n`$. Its projection is $`M'W/p`$ in $`T_0`$, a uniform $`p`$-torsion point there.

Use the $`n`$ forms $`L_i=A_i B`$ modulo $`q`$. For each row form a random set of residues by including $`r`$ with probability

```math
Y_{i,r}=f_{i,n}(A_i x+r v)
```

independently given $`x,W`$. Let $`b_i'`$ be the fraction of the image of $`L_i`$ included, with the image a singleton if $`L_i`$ vanishes modulo $`q`$. Let $`\Gamma_n`$ be the fraction of $`z\in(\mathbb Z/q)^d`$ avoiding all the rows. By Haar translation via $`x\mapsto x+(Bz)v`$,

```math
\mathbb E\Gamma_n=\int_{T_n^m}\prod_{i\le n}(1-f_{i,n}(A_i x))\,dx,
  \qquad \mathbb E b_i'=\int_{T_n} f_{i,n}. \tag{2}
```

The means on the right of the first identity tend to the integral in (1), by the approximation errors, surjectivity of each $`A_i`$ and bounded convergence.

## 3. A uniform missed fraction

For all sufficiently large $`p`$ the first $`K`$ forms remain $`d`$-wise independent modulo $`p`$, hence are individually onto modulo $`q`$. Write $`x_0`$ for the projection of $`x`$ to $`T_0^m`$. For each $`i\le K`$, the following bounds hold uniformly over $`n>n_0`$.

* The expected absolute difference between $`b_i'`$ and $`q^{-1}\sum_r Y_{i,r}`$ is at most $`1/\sqrt q`$ by the conditional variance.
* Replacing $`Y_{i,r}`$ by $`f_{i,0}(A_i x_0+r M' W/p)`$ costs at most $`\|f_{i,n}-f_{i,0}\|_1`$ in the expected absolute difference of the averages, by the single Haar marginal at each $`r`$.
* The new average, depending on $`r`$ only modulo $`p`$, converges in $`L^1`$ to the mean of $`f_{i,0}`$ as $`p\to\infty`$. This is exactly the [prime-torsion variance calculation](limits.md#2-compact-connected-abelian-groups) on the fixed torus, independent of $`n`$ since $`p\nmid M'`$.

Choose $`p`$ sufficiently large, with $`K/p\le\epsilon`$, so that the first and third errors together sum over $`i\le K`$ to less than $`\epsilon/100`$. Fix this prime. By (2) and the approximation errors, for all $`n>n_0`$ we have

```math
\mathbb E\left[\sum_{i\le K}|b_i'-w_i|
  +\sum_{K<i\le n} b_i'\right]
  <\epsilon/2.
```

With probability at least $`1/2`$ the expression in brackets is at most $`\epsilon`$. On this event every constant row is inactive, and [the combined degree](powers.md#1-effective-degrees) divided by $`q`$ at each projective direction is exactly the sum of the $`b_i'`$ assigned to it, after dividing out the common $`p`$-parts of the forms. The first $`K`$ directions are distinct and their reference loads $`b_{\lambda_i}/q=\lceil p y_i\rceil/p`$ are at least $`w_i`$. Thus (4) of [the subspace estimate](flats.md#2-a-positive-fraction-independent-of-the-power) holds. With $`D=(p^d-1)/(p-1)`$, we have proved

```math
\mathbb E\Gamma_n\ge \frac{(\epsilon/D)^d}{2d!}
```

uniformly in $`n`$. This proves (1).
