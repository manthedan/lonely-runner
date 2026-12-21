# Extracting almost constant joint characters

[Input](grids.md) · [Linearity](linear.md)

Use the law $`\rho`$ for fixed data in [the preceding chapter](grids.md) with properties (2)–(4). We integrate characters with the positive sign as there. Our first goal is to take a positive restriction so that, on the restriction, the support of the Fourier coefficients is the graph of a function.

## 1. A single frequency on each class

For a class $`C`$ write $`Y_C`$ for the observation of all characters on $`Y`$ with rows in $`B_C`$. Conditioning functions of $`Y`$ on $`Y_C`$ simply projects their Fourier expansion on these rows, since $`Y`$ has Haar law. By (2), $`f_t(Y)`$ depends only on $`Y_C`$ for $`t\in C`$.

Choose $`t_n\in D`$ along the boxes of Lemma 1, eventually avoiding every fixed proper affine rational subspace of $`A`$. Indeed in the coordinates $`J`$ such a subspace contains at most $`(2L+1)^{r-1}`$ points of the integer box, by projecting off a coordinate with nonzero coefficient in an equation. Enumerate the countable family and use (3). Pass to a subsequence on which the classes $`C_n`$ of $`t_n`$ are distinct. Write $`Y_n=Y_{C_n}`$.

For any $`h=(w,v)`$ with $`w\ne0`$, the conditional expectation

```math
H_n=\mathbb E[e_h\mid Y_n]
```

converges in essential supremum to $`c(h)`$. Indeed a coefficient of $`H_n`$ tests $`c(w,v+y)`$ with $`y\in B_{C_n}`$. If the class of $`w`$ is $`C`$, then for all large $`n`$ there is at most one possible $`y`$ by $`B_C\cap B_{C_n}=\{0\}`$. If $`c(h)\ne0`$ it is zero. Otherwise any nonzero coefficients must tend to zero, since no nonzero $`y`$ can recur at different $`n`$ and $`\sum_b|c(w,b)|^2\le1`$ by Bessel.

The same reasoning about Fourier support shows that

```math
H'_n=\mathbb E[e_h\chi_{t_n}(X)\mid Y_n]
```

is zero or a scalar times a single character for all large $`n`$. Indeed $`w+t_n`$ cannot be zero or belong to $`C_n`$. Moreover

```math
|H'_n-H_n f_{t_n}|\le\sqrt{1-|f_{t_n}|^2}
```

by conditional Cauchy, using the conditional mean $`f_{t_n}`$ of $`\chi_{t_n}(X)`$ given $`Y_n`$. The left conditional coefficient $`H'_n`$ has constant modulus. Applying this comparison on the positive probability set in (4) gives

```math
|H'_n|\longrightarrow |c(h)|. \tag{6}
```

In particular, for **any** choice $`b_n\in B_{C_n}`$,

```math
\operatorname{dist}(|c(h+(t_n,b_n))|,\{0,|c(h)|\})\to0. \tag{7}
```

The same holds for subtraction by conjugation and (7) at $`-h`$.

## 2. A weak limit

Since $`\rho`$ is singular there is a nonzero $`h_0`$ with $`c(h_0)\ne0`$, necessarily of nonzero first coordinate. For this one $`h_0`$ choose $`b_n`$ so the modulus in (7) equals $`|H'_n|`$ for all large $`n`$, by the single character property. Multiply $`e_{t_n,b_n}`$ by a unit scalar so its integral against $`e_{h_0}`$ is nonnegative. Write $`U_n`$ for the resulting function and take a subsequence converging weakly in $`L^2(\rho)`$ to $`U`$. Then $`|U|\le1`$ and (6) gives $`U\ne0`$ in this space.

For every $`h=(w,v)`$ with $`w\ne0`$ and nonnegative integers $`j,k`$,

```math
\left|\int e_h U^j\overline U^{\,k}\,d\rho\right|
\in\{0,|c(h)|\}. \tag{8}
```

Indeed use induction on $`j+k`$, starting with the definition of $`c`$. Replace one factor $`U`$ or $`\overline U`$ by $`U_n`$ or $`\overline U_n`$ and take the limit by weak convergence. The remaining test then has the shifted row of (7), whose first coordinate is nonzero for all large $`n`$. The induction hypothesis and (7) give (8).

If $`w=0`$ and $`v\ne0`$, the integral in (8) is zero. For $`j+k=0`$ use Haar on $`Y`$. Otherwise replace one factor by the corresponding sequence again. By (8) at the shifted row the modulus is at most

```math
|c(\pm t_n,v\pm b_n)|.
```

This vanishes eventually by (2), since $`b_n\in B_{C_n}`$ and $`v\ne0`$ can be in at most one of the distinct spaces indexed in this way.

Let $`g=|U|^2`$. Then

```math
E=\{g=1\}
```

has positive probability. Suppose instead $`g<1`$ almost surely. For every $`h\ne0`$ we would have $`\int e_h g^k\,d\rho\to0`$, so this integral would vanish for all sufficiently large $`k`$ by (8) and the observation for $`w=0`$. Consequently it vanishes even at $`k=1`$. Indeed if the vanishing starts at $`k_0\ge1`$, the pushforward of $`e_h g^{k_0}\,d\rho`$ under $`g`$ annihilates every polynomial. It is zero by density on the unit interval. Integrate $`t^{1-k_0}`$ on $`t\ge\epsilon`$ against it and let $`\epsilon`$ decrease to zero. This proves the claim. Hence $`g\,d\rho`$ is a multiple of Haar by uniqueness, impossible since it is nonzero and singular.

Set $`Q=1_E\rho/\rho(E)`$. Taking $`j=k\to\infty`$ in (8) shows that the Fourier support of $`Q`$ is contained in that of $`\rho`$. In particular (2) holds for $`Q`$ and every proper projection is product Haar.

## 3. Uniqueness and rational multiples

On $`E`$ the convergence $`U_n\to U`$ is strong in $`L^2`$, by equality of the norms there. Consequently there are joint rows $`(s_n,d_n)`$ with

```math
|\widehat Q(s_n,d_n)|\to1,\qquad
s_n\text{ eventually outside any fixed proper subspace of }A. \tag{9}
```

Indeed take differences $`(t_{i_n},b_{i_n})-(t_n,b_n)`$ with $`i_n>n`$ so large that $`t_{i_n}`$ avoids translates by $`t_n`$ of the first $`n`$ proper rational subspaces in an enumeration. This is possible by our affine avoidance in §1. Use $`U_{i_n}\overline U_n\to1`$ in $`L^2(Q)`$.

Suppose $`\widehat Q(w,v)\ne0`$ and $`\widehat Q(a w,v')\ne0`$, with $`w\ne0`$ and nonzero $`a\in\mathbb Q`$. Choose a positive integer $`b`$ with $`a b\in\mathbb Z`$. By (9) for all large $`n`$,

```math
\widehat Q(w+b s_n,v+b d_n)\ne0,\qquad
\widehat Q(a w+a b s_n,v'+a b d_n)\ne0.
```

Indeed up to scalar phases each added character converges to one in $`L^2(Q)`$. These two first coordinates are nonzero and in the same class, different from that of $`w`$. Hence $`v'-a v`$ lies in both corresponding spaces from (2). It must be zero.

We have proved that the Fourier support of $`Q`$ is contained in a graph

```math
v=\phi(w).
```

Define $`\phi(0)=0`$. We extend $`\phi`$ by rational homogeneity to all the rational lines touched by the support, using the preceding result. No additivity has been assumed.

## 4. Many rows on the restriction

For each $`t\in D`$ in Lemma 1 the function

```math
f^Q_t(Y)=\mathbb E_Q[\chi_t(X)\mid Y]
```

has constant modulus since it has at most one nonzero Fourier coefficient and $`Y`$ is Haar. The conditional measure of $`X`$ given $`Y`$ under $`Q`$ is dominated by that under $`\rho`$ times $`1/\rho(E)`$, since both have the same $`Y`$ marginal. On the positive probability event of (4), $`\chi_t(X)`$ is within conditional squared distance $`2\delta`$ of a unit constant depending on $`Y`$ under $`\rho`$. This bound divided by $`\rho(E)`$ therefore holds there under $`Q`$. We obtain for all sufficiently large boxes

```math
|\widehat Q(t,\phi(t))|\ge1-\delta/\rho(E)
  \qquad(t\in D). \tag{10}
```

In particular $`\phi`$ is defined at every such row.
