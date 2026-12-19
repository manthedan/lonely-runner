# A determinant with one dense coordinate

[Main results and proof index](README.md)

## 1. The congruence

Fix $`d\ge1`$, $`\alpha>0`$, $`\theta,\nu\ge0`$. Suppose there are $`N^{\alpha+o(1)}`$ distinct positive integers $`c\le N^{\alpha+o(1)}`$, with vectors $`x(c)\in\mathbb Z^d`$ and integers $`y(c)`$ satisfying

```math
\begin{gathered}
|y(c)|\le N^{\nu+o(1)},\qquad (c,y(c))\le N^{o(1)},\\
y(c)\equiv c L x(c)\pmod W,\qquad W=N^{\mu+o(1)},
\end{gathered} \tag{1}
```

where $`L`$ is an integral row, fixed throughout the list. Every square minor of the matrix of rows $`x(c)`$ has absolute value at most $`N^{\theta+o(1)}`$. The exponents are fixed as $`N`$ grows and all errors in them are uniform.

**Lemma.** We have $`\mu\le\theta+\nu`$.

Suppose otherwise. Fix an integer $`K\ge1`$ so large that

```math
K\mu>(K+1)\theta+K\nu.
```

Form the integral matrix whose row at $`c`$ consists of the blocks

```math
c^k x(c)\quad(0\le k\le K),\qquad
c^k y(c)\quad(0\le k<K). \tag{2}
```

The number $`n=d(K+1)+K`$ of columns is fixed. We may discard $`y(c)=0`$ since this forces $`c\le N^{o(1)}`$.

If a proper linear subspace of the real row span contains more than $`1/(2n)`$ of the rows, restrict to the rows it contains. Repeat until this is impossible. Each step drops the rank and the final set $`S`$ of indices still has $`|S|=N^{\alpha+o(1)}`$. Write $`m`$ for the final rank. All spaces and matrices below use this retained set.

## 2. Selecting columns in descending degree

Write $`V(c)=(x(c),y(c))`$. The rational kernel of (2) consists of polynomial columns $`F(T)`$ of length $`d+1`$ with degrees at most $`K`$ in the first $`d`$ entries and at most $`K-1`$ in the last, such that $`V(c)F(c)=0`$ throughout $`S`$. It has an integral basis over $`\mathbb Q`$ of height $`N^{O(1)}`$ by minors. Let $`d+1-r`$ be the dimension of its span over $`\mathbb Q(T)`$. Select this many basis elements independent over that field and a nonzero square minor $`D(T)`$ witnessing independence, taking $`D=1`$ if none are needed. All degrees are bounded in terms of $`n`$, and all coefficients are polynomially bounded. We have $`r\ge1`$, since otherwise $`V(c)=0`$ whenever $`D(c)\ne0`$.

Every kernel element whose first $`d`$ entries vanish at $`T=0`$ has last component vanishing there too. To see this, take an integral basis over $`\mathbb Q`$ of this subspace of the kernel, again of polynomial height by minors, including the extra linear constraints. For each such basis element,

```math
c\mid y(c)F_{d+1}(0)
```

for all $`c\in S`$. If the constant term were nonzero, $`c/(c,y(c))`$ would be a divisor of a fixed nonzero integer of polynomial size, allowing only $`N^{o(1)}`$ choices of $`c`$ by the divisor bound. This proves the assertion by linearity.

Select independent columns greedily in descending degree, considering the $`y`$ column first within each degree $`k<K`$. Every such $`y`$ column is selected. Otherwise divide the dependence on strictly higher columns by $`c^k`$ on each row. This gives a kernel element with constant vector $`(0,\ldots,0,1)`$, contradicting the preceding assertion. At each degree $`k<K`$ at least $`r`$ columns are selected. In fact the dependencies of the degree-$`k`$ columns modulo all higher columns give kernel elements on division by $`c^k`$. Independent dependencies yield independent constant coefficient vectors and hence polynomials independent over $`\mathbb Q(T)`$. Their number is at most $`d+1-r`$.

Write $`E`$ for the sum of the degrees selected and $`J=\sum_{i=0}^{m-1}\lfloor i/r\rfloor`$. Then

```math
E\le Km-rK(K+1)/2\le J. \tag{3}
```

The first bound counts the loss from degree $`K`$ on the first $`r`$ columns selected at each lower degree. For the second, $`m\ge rK`$ and the summands from $`i=rK`$ onwards are at least $`K`$.

Use any $`m`$ rows to form the determinant $`\Delta`$ of the selected columns. We have

```math
W^K\mid\Delta,\qquad
|\Delta|\le N^{(K+1)\theta+K\nu+\alpha E+o(1)}. \tag{4}
```

For divisibility replace each selected $`c^ky`$ by $`c^k(y-cLx)`$, working from low to high degree. The subtracted column lies in the rational span of the selected higher columns, all still unchanged. Thus the determinant is preserved exactly, and $`K`$ resulting integral columns are multiples of $`W`$. For the size estimate expand by groups of selected $`x`$ columns of each degree, with each $`y`$ column separate. Each group of $`x`$ columns uses one minor of the original $`x`$ matrix after extracting its powers of $`c`$.

## 3. A second divisor

Fix any prime $`p\nmid W`$ and a residue $`b`$ with $`D(b)\not\equiv0\bmod p`$. We claim that

```math
p^J\mid\Delta \tag{5}
```

when all chosen rows have $`c\equiv b\bmod p`$.

Indeed $`V(c)`$ annihilates the selected polynomial columns of §2. Solve for the coordinates in the minor $`D`$ using the other $`r`$ coordinates. After multiplying by $`D(c)`$ the row $`V(c)`$ is therefore a linear combination with integral coefficients of $`r`$ fixed polynomial rows evaluated at $`c`$. This holds also after making the rows in (2) and restricting to the selected columns. Expand these $`r`$ polynomial rows in powers of $`T-b`$, with integral vector coefficients. In the determinant multiplied by the units $`D(c)`$, each term uses $`m`$ of these coefficient vectors. Repetition gives zero, so a nonzero term has at most $`r`$ vectors at each order and carries at least $`J`$ powers of $`p`$. This proves (5).

## 4. Retaining the rank in a residue class

Choose $`0<\epsilon<\alpha/2`$, sufficiently small that

```math
K\mu>(K+1)\theta+K\nu+\epsilon n^2.
```

Put $`P=N^{\alpha-\epsilon}`$. We show that one prime $`p\in[P,2P]`$ and residue $`b`$ satisfying §3 retain rank $`m`$ among the rows with indices in that residue.

First identify the row span with $`\mathbb R^m`$, writing $`v_c`$ for the rows. There is an invertible real map $`A`$ such that the unit vectors $`u_c=A v_c/\|A v_c\|`$ satisfy

```math
\sum_{c\in S}u_cu_c^\top=|S| I_m/m. \tag{6}
```

For completeness minimize $`\sum_{c\in S}\log\|A v_c\|`$ over maps with determinant one. For every unit direction all but at most $`|S|/(2n)`$ vectors have absolute projection bounded below by some $`a_N>0`$ uniform over directions. This follows from the subspace condition in §1 and compactness of the sphere, with $`N`$ fixed. For the top right singular direction, these vectors have images of norm at least $`a_N\|A\|`$. All the others have images of norm at least $`\|A\|^{1-m}\min_c\|v_c\|`$. Thus the sum tends to infinity if $`\|A\|`$ does, and a minimum exists. Differentiation along $`\exp(tH)A`$ for every symmetric traceless $`H`$ gives (6).

We include the large sieve estimate used here. Let $`f_c`$ be bounded scalars supported on $`S\subset[1,U]`$ with sum zero, where $`U=N^{\alpha+o(1)}`$. For $`F(t)=\sum_c f_c\exp(2\pi i ct)`$, orthogonality gives

```math
\sum_{P\le p\le2P}\sum_{b\bmod p}
  \left|\sum_{c\equiv b\bmod p} f_c\right|^2
  =\sum_{P\le p\le2P}\frac1p\sum_{a=1}^{p-1}|F(a/p)|^2
  \ll \frac{P^2+U}{P}\sum_c|f_c|^2, \tag{7}
```

where $`p`$ runs over primes. Indeed the sample points are separated on the circle by at least $`1/(4P^2)`$. On disjoint intervals of this length around them bound $`|F|^2`$ at the sample by its interval mean plus the integral of $`2|FF'|`$. Sum and apply Cauchy and Parseval.

Apply (7) entrywise to $`u_cu_c^\top-I_m/m`$, using (6). The sum of squared Frobenius norms of these class sums is $`O_n(P|S|)`$ since $`P^2\ge U`$. If a class of size $`s`$ has deficient rank, its sum has quadratic form $`-s/m`$ on some unit vector, and hence squared norm at least $`s^2/m^2`$.

There are $`\gg P/\log P`$ primes in the interval by the prime number theorem. At most $`O(1)`$ of them divide $`W`$ or every coefficient of $`D`$, by polynomial height. For each remaining prime only $`O_n(1)`$ classes are excluded by $`D(b)=0\bmod p`$. Each contains at most $`1+U/P=o(|S|)`$ indices by distinctness. The sum of $`s^2`$ over the permitted classes and primes is therefore $`\gg |S|^2/\log P`$ by Cauchy. This exceeds any fixed multiple of $`P|S|`$ for large $`N`$. Some permitted class has full rank, as claimed.

## 5. Comparison

For this class take $`m`$ independent rows, so that $`\Delta\ne0`$ since the chosen columns span the full column space. By (3)–(5),

```math
K\mu+(\alpha-\epsilon)J
  \le (K+1)\theta+K\nu+\alpha E+o(1).
```

This contradicts $`E\le J\le n^2`$ and the choice of $`\epsilon`$. The lemma follows.
