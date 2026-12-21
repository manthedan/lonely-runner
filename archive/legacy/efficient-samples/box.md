# Fixed coefficient bounds with small product

[Main results and proof index](README.md)

For a nonempty list $`S`$ of $`m`$ positive integers let $`M=\max S/\gcd S`$. Use $`\mathcal B_n(S)`$ for the set of signed sums of at most $`n`$ terms with repetitions.

**Lemma.** Let $`A,C\ge1`$ be fixed and let $`N\to\infty`$. Suppose $`M\le N^A`$ and $`m=o(\sqrt{\log N})`$. There are positive integer bounds $`H_s`$, one for each entry of $`S`$, such that

```math
\begin{aligned}
  \mathcal B_{\lfloor CN\rfloor}(S)
  &\subseteq\left\{\sum_{s\in S}a_s s:
    a_s\in\mathbb Z,\ |a_s|\le H_s\right\},\\
  \sum_{s\in S} H_s &\ll_{A,C} N,\qquad
    \prod_{s\in S}(2H_s+1)\le NM\exp(O_C(m^2)).
\end{aligned} \tag{1}
```

In fact the last bound holds with $`|\mathcal B_N(S)|`$ in place of $`NM`$. Both products count the coefficient vectors, permitting repeated representations. All constants are uniform once $`N`$ is sufficiently large under the hypotheses.

## 1. A box of representatives

Let $`\Gamma\subseteq\mathbb Z^k`$ be a lattice of full rank and index $`D`$, with $`k`$ independent vectors of sup norm at most $`L`$ for an integer $`L\ge1`$. We construct positive integers $`K_i`$, $`1\le i\le k`$, such that

```math
\Gamma+\prod_i[-K_i,K_i]=\mathbb R^k,\qquad
\sum K_i\le k+2^k L,\qquad
\prod_i(2K_i+1)\le 3^k 2^{k(k+1)/2} D. \tag{2}
```

In particular every integer point has an integer representative in this box modulo $`\Gamma`$. The case $`k=0`$ uses the empty product.

Start with $`\Gamma_0=\Gamma`$. At step $`r=1,\ldots,k`$, take a shortest nonzero vector $`u_r`$ in $`\Gamma_{r-1}`$ in sup norm, of length $`\lambda_r`$. Choose a coordinate $`j_r`$ where this length is attained, and orient $`u_r`$ to have that coordinate positive. Project along $`u_r`$ by

```math
(P_r y)_i=y_i-(u_r)_i\, y_{j_r}/\lambda_r
  \quad(i\ne j_r).
```

Set $`\Gamma_r=P_r\Gamma_{r-1}`$ in the coordinates still left. This is a lattice of full rank. Indeed $`u_r`$ is primitive and extends to a lattice basis, so projecting the other basis vectors gives a basis of $`\Gamma_r`$. Expanding the determinant after clearing the pivot row gives

```math
\det\Gamma_{r-1}=\lambda_r\det\Gamma_r,\qquad
\prod_r\lambda_r=D.
```

Here determinants are positive covolumes and the last lattice in dimension zero has determinant one.

Each projection has sup operator norm at most two. Projecting the original spanning vectors thus gives $`\lambda_r\le 2^{r-1}L`$. Also $`\lambda_1\ge1`$ and $`\lambda_{r+1}\ge\lambda_r/2`$. For the latter lift a shortest projected vector and subtract an integer multiple of $`u_r`$ to leave coordinate $`j_r`$ of size at most $`\lambda_r/2`$. The lifted vector is nonzero, of norm at most $`\lambda_{r+1}+\lambda_r/2`$.

To reduce any $`y\in\mathbb R^k`$, work back from dimension zero. At step $`r`$ lift the lattice correction already chosen for $`P_r y`$ and adjust its lift by an integral multiple of $`u_r`$ to leave coordinate $`j_r`$ of size at most $`\lambda_r/2`$. Each coordinate previously reduced in the projected space increases in absolute value by at most $`\lambda_r/2`$ under this lift. Thus the final coordinate $`j_r`$ has size at most $`\tfrac12\sum_{i\le r}\lambda_i`$. Take

```math
K_{j_r}=\left\lceil \tfrac12\sum_{i\le r}\lambda_i
\right\rceil.
```

Using the upper bound on $`\lambda_i`$ gives $`\sum K_i\le k+2^kL`$. Since $`\lambda_i\le2^{r-i}\lambda_r`$ for $`i\le r`$ and $`\lambda_r\ge2^{1-r}`$, we have $`K_{j_r}\le2^r\lambda_r`$. This proves (2).

## 2. Free coordinates and an index bound

Divide the speeds by their gcd and write them as a row $`s`$ of maximum $`M`$. Take

```math
L=\lfloor N/64^m\rfloor=N^{1-o(1)},\qquad
\Lambda=\{x\in\mathbb Z^m:sx=0\}.
```

Let $`U`$ be the real span of the vectors in $`\Lambda`$ of sup norm at most $`L`$, and put $`k=\dim U`$, $`d=m-k\ge1`$. Choose a quotient map $`\pi:\mathbb R^m\to\mathbb R^d`$ with kernel $`U`$. Among the standard basis vectors take $`d`$ whose images have largest absolute determinant. Denote their indices by $`J`$ and the complementary indices by $`I`$. By the determinant formula, in coordinates relative to this basis of images,

```math
\pi x=x_J+A_0 x_I,\qquad |(A_0)_{ji}|\le1.
```

The $`(L+1)^d`$ coefficient vectors supported on $`J`$ with entries $`0,\ldots,L`$ have distinct sums. Otherwise a nonzero difference belongs to $`\Lambda`$ and hence to $`U`$, contradicting independence. Since these sums are in $`[0,dLM]`$, it follows that $`d\le A+1+o(1)`$ from the hypotheses.

Let $`\Gamma`$ be the projection onto the coordinates $`I`$ of $`\Lambda\cap U`$. It is a full rank sublattice of $`\mathbb Z^k`$ with $`k`$ independent vectors of sup norm at most $`L`$. Indeed every $`y\in\Gamma`$ has a unique lift in $`\Lambda\cap U`$, with coordinates $`(-A_0 y,y)`$ in the order $`J,I`$. Apply (2) to this lattice of index $`D`$.

Choose a representative in the box of (2) for each of the $`D`$ cosets. Partition each integer coordinate interval there into intervals of at most $`L+1`$ integers. Since each $`K_i\le1+2^kL`$, there are at most $`\exp(O(k^2))`$ smaller boxes in total. In one such box lie at least $`D\exp(-O(k^2))`$ chosen representatives. Adjoin to each representative all $`(L+1)^d`$ choices on $`J`$ used above. These coefficient vectors have distinct sums. An equality would give a difference in $`\Lambda`$ of sup norm at most $`L`$, hence in $`U`$. Its $`I`$ coordinates would then lie in $`\Gamma`$, forcing the same coset representative. The $`J`$ coordinates must therefore agree as well. Subtract the coordinatewise minima of this smaller box. All resulting coefficients lie between zero and $`L`$ and their sum is at most $`mL\le N`$. Consequently

```math
D(L+1)^d\le \exp(O(k^2))|\mathcal B_N(S)|. \tag{3}
```

## 3. The new coefficient bounds

Take an integer vector $`x`$ with $`\sum_i|x_i|\le CN`$. Add a vector $`y\in\Gamma`$ to $`x_I`$ to bring these coordinates into the box of (2). Add its unique lift to the full $`x`$ to preserve the represented sum. The new coefficients on $`J`$ have size at most

```math
\|x_J\|_\infty+\|y\|_1
  \le \|x_J\|_\infty+\|x_I\|_1+\sum_{i\in I}K_i
  \le (C+1)N
```

for all large $`N`$, since $`k+2^kL\le N`$. Take $`H_s=K_i`$ on $`I`$ and $`H_s=\lceil(C+1)N\rceil`$ on $`J`$. Their sum is $`O_{A,C}(N)`$, and (2) and (3) give

```math
\prod_s(2H_s+1)
  \le |\mathcal B_N(S)|\exp(O(k^2))
  \left(\frac{(2C+5)N}{L+1}\right)^d
  \le |\mathcal B_N(S)|\exp(O_C(m^2)).
```

Since $`|\mathcal B_N(S)|\le 2NM+1`$ this proves (1). Restore the common factor at the end.

## 4. Almost covers

Apply the lemma to each sample in the [improved common sample theorem](../order-filter/README.md#1-results). The [initial sampling proof](../common-sample/applications.md#1-initial-sample) places every sample inside a sublist whose normalized maximum is polynomially bounded, since every label is a multiple of $`q`$ and at most $`DB`$ in that notation. These bounds hold uniformly at each deletion. Each sample has $`m=O((\log\log N)^2)`$ speeds and represents every signed sum of at most $`N`$ terms from the common target set by at most $`CN`$ signed terms from the sample. Using the lemma changes neither the samples nor the targets. Their new coefficient bounds have linear sum and

```math
\prod_{s\in S}(2H_s+1)
  \le N\,\frac{\max S}{\gcd S}
\exp(O((\log\log N)^4)).
```

Translating by $`\sum H_s s`$ gives simultaneous nonnegative representations with caps $`2H_s`$. The bound $`O(\sum_{v\in V}v)`$ on the translation persists by the same size estimate on the sample speeds as in the original proof. In particular if $`\max S/\gcd S\le N^A`$, then for any fixed $`\theta>0`$ the number of speeds with cap at least $`N^\theta`$ is at most $`(A+1+o(1))/\theta`$. This exceptional set is uniform over every represented sum.
