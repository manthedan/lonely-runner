# Pollard's inequality with one universal sampling set

**AI-assisted preprint for independent review, 17 December 2026.** Suppose one summand in a cyclic group gives a full-spark submatrix of the Fourier matrix. Then the ordinary sharp interval bound holds for every cap on the number of representations, with the other summand arbitrary. At prime-power order it suffices that the first set be as evenly distributed as possible modulo each divisor. This includes sets of digits for prime-power bases, and gives a sharp bound for modular carries with any number of summands in odd prime-power bases.

The proof counts pairs on a grid by the rank of multiplication by a homogeneous polynomial. Full Fourier minors control every degree separately. We give the argument over the complex numbers.

## 1. Results

Let $`G=\mathbb Z/n`$ with $`n\ge2`$ and $`\zeta`$ a primitive complex $`n`$th root. A set $`A\subseteq G`$ of size $`a`$ is a **universal sampling set** if for every set $`J`$ of $`a`$ frequencies

```math
\det(\zeta^{ij})_{i\in A,\ j\in J}\ne0.
```

Intervals have this property by Vandermonde. It is preserved by complements, negation and translation. For complements, use the complementary minor identity for the inverse Fourier matrix, which is a scalar times the conjugate transpose.

**Theorem 1.** Let $`A`$ be universal and $`B\subseteq G`$ arbitrary, $`b=|B|`$. Put $`r(z)=\#\{(u,v)\in A\times B:u+v=z\}`$. For every integer $`0\le t\le\min(a,b)`$,

```math
\sum_{z\in G}\min(t,r(z))\ge t\min(n,a+b-t). \tag{1}
```

Equality is attained by two intervals. More generally, if $`I_a,I_b`$ are intervals of these sizes, the vector $`1_A*1_B`$ is majorized by $`1_{I_a}*1_{I_b}`$. This means that for every $`k`$ from zero to $`n`$, the sum of its largest $`k`$ entries is at most the corresponding interval sum, with equality at $`n`$. Convolutions use counting measure.

**Theorem 2.** For any number of sets $`A_1,\ldots,A_l\subseteq G`$, assume all but at most one are universal. The vector of representation counts $`1_{A_1}*\cdots*1_{A_l}`$ is majorized by the corresponding vector for intervals. Hence the sum of the counts truncated at any common level is minimized by intervals.

For $`n=p^\beta`$ a power of a prime, universality is equivalent to the following condition. For every divisor $`d\mid n`$, the sizes of the intersections with residue classes modulo $`d`$ differ by at most one. This is [Osgood, Siripuram and Wu, Theorem 4](https://arxiv.org/pdf/1204.0992#page=7). We recall the sufficient direction below.

**Corollary 3.** For $`1\le\alpha<\beta`$, put $`m=p^\alpha`$, $`n=p^\beta`$. A set of $`m`$ digits in $`G`$ is a complete set of representatives modulo $`m`$. Theorem 1 holds for any such $`A`$ and any $`B`$. Theorem 2 applies to any list of digit sets, even for different $`\alpha`$ at the same $`n`$.

If $`p`$ is odd, let $`I=[-(m-1)/2,(m-1)/2]`$. For $`l`$ independent uniform choices in digit sets of size $`m`$, the probability that their sum modulo $`n`$ lies outside a prescribed set of $`m`$ outputs is at least

```math
1-\frac{1}{m^l}\sum_{z\in I}1_I^{*l}(z). \tag{2}
```

This is sharp, even if one uses the same digit set for every input and the output. Take them all equal to $`I`$. At $`l=2`$ the sharp lower bound is $`\lfloor m^2/4\rfloor/m^2`$ for every prime, including two. The sums in (2) are modular, so for many inputs their wraparound is included.

### Background

The usual [Pollard inequalities, as stated by Alon](https://arxiv.org/pdf/1209.1131#page=3), allow one arbitrary set and impose coprimality of every nonzero difference with the modulus on the other sets. At prime-power order such a set is universal, and universality also allows many larger sets. The multiple-summand application with one repeated digit set modulo $`p^2`$ for odd prime $`p`$ is [Alon's Corollary 4.2](https://arxiv.org/pdf/1209.1131#page=4).

For two digit sets at prime-power order, [Monopoli, Theorems 2.2 and 2.7](https://arxiv.org/pdf/1511.02404#page=3), proves the sharp inequalities at the middle levels, including inverse results. Here we obtain all levels with one arbitrary summand. We give no inverse classification for (1). The [minimum without a distribution hypothesis](../pollard/) can be smaller. For example two copies of the subgroup of order three in $`\mathbb Z/9`$ give three at cap one, whereas intervals give five.

## 2. A pair count

Suppose $`A`$ is universal and $`B,C`$ are any two sets with sizes $`b,c`$. Define

```math
E(A;B,C)=\#\{(x,y)\in B\times C:y-x\in A\}.
```

We show that this is at least the minimum for intervals of the same three sizes. Empty sets are immediate. Put $`D=n-a`$.

### Multiplication on the grid

Assume first that $`b+c\le n`$. On the grid of points $`(\zeta^x,\zeta^y)`$ for $`x\in B,y\in C`$, take

```math
P(X,Y)=\prod_{u\notin A}(Y-\zeta^u X).
```

Multiplication by $`P`$ on the space of complex functions on this grid has rank exactly $`E(A;B,C)`$. This rank is at least the rank of multiplication by $`P`$ on

```math
R=\mathbb C[X,Y]/(X^b,Y^c).
```

Indeed the monomials $`X^iY^j`$ with $`0\le i<b,0\le j<c`$ form a basis on the grid by interpolation. Reducing by the two monic polynomials for the two coordinate sets replaces a power $`X^b`$ or $`Y^c`$ by lower-degree terms. Thus on homogeneous inputs of degree $`s`$, the terms of output degree $`s+D`$ are exactly the outputs in $`R`$. Choosing independent outputs at every degree in $`R`$ gives independent outputs on the grid by taking highest degrees.

### The degree calculation

For $`e=s+D\le b+c-2`$ write $`d_e=\dim R_e`$. We claim the rank into this component is

```math
\min(s+1,d_e). \tag{3}
```

We can start with all homogeneous inputs of degree $`s`$, before taking the quotient, since multiples of $`X^b`$ or $`Y^c`$ contribute zero. The ordinary products have dimension $`s+1`$. Setting $`X=1`$ identifies them with polynomials of degree at most $`e`$ vanishing at the $`D`$ roots $`\zeta^u`$ for $`u\notin A`$. The products lost in the quotient are precisely those supported on the $`e+1-d_e`$ exponents $`j`$ for which $`X^{e-j}Y^j`$ is killed.

These exponents are distinct modulo $`n`$ since $`e\le b+c-2<n`$. On any $`m`$ of them the evaluation matrix at those $`D`$ roots has rank $`\min(m,D)`$, by universality of $`A^c`$. Thus the lost dimension is

```math
(e+1-d_e-D)_+=(s+1-d_e)_+.
```

Subtracting proves (3). In particular it suffices to know maximal rank on the two end intervals of exponents actually killed at each degree.

Put $`H=b+c-D`$. We have $`d_e=\min(e+1,b,c,b+c-1-e)`$. Summing (3) gives

```math
\begin{aligned}
  E(A;B,C)
  &\ge \sum_{s=0}^{H-2}\min(s+1,b,c,H-1-s)\\
  &=\sum_{j=1}^{\min(b,c)}(b+c-2j+1-D)_+.
\end{aligned} \tag{4}
```

The empty sum is zero. The second equality counts the terms at each positive level $`j`$.

### Attainment and complements

For intervals $`B,C`$ with $`b+c\le n`$, exactly $`b+c-2j+1`$ differences have multiplicity at least $`j`$ for $`1\le j\le\min(b,c)`$. Those superlevel sets are nested intervals with a common center, possibly a half-integer. Taking $`A^c`$ to be the $`D`$ most popular differences, resolving ties at either endpoint, gives an interval and realizes (4).

For $`b+c>n`$ use

```math
E(A;B,C)=a(b+c-n)+E(A;B^c,C^c).
```

This identity follows by expanding the two complements. Complements of intervals are intervals, so the minimum is attained by intervals again.

Now the least sum of $`c`$ entries of $`1_A*1_B`$ is the minimum of $`E(A;B,C)`$ over $`C`$ of size $`c`$. For intervals $`A,B`$ this least sum is independent of their starts. Thus the pair count proves the majorization in Theorem 1, by taking complements of the selected entries.

## 3. Caps and repeated addition

If a nonnegative vector $`f`$ is majorized by $`F`$, then

```math
\sum_z(f(z)-t)_+=\max_k\left(\sum_{i=1}^k f_i^\downarrow-kt\right)
  \le\sum_z(F(z)-t)_+
```

for every $`t`$, with the arrow indicating decreasing rearrangement. Subtract from the common total. For the intervals of sizes $`a,b`$, at each level $`1\le j\le\min(a,b)`$ the number of outputs with at least $`j`$ representations is

```math
\begin{cases}
  n & j\le a+b-n,\\
  a+b-2j+1 & j>a+b-n.
\end{cases}
```

For $`a+b>n`$ this follows by complementing both intervals and adding the constant $`a+b-n`$. Summing through level $`t`$ gives exactly the right side of (1), including at the crossing since $`\sum_{j=1}^{a+b-n}(a+b-2j+1)=n(a+b-n)`$. This finishes Theorem 1.

### Interval convolutions

Call a function on $`G`$ symmetric decreasing about $`u\in\frac12\mathbb Z/n\mathbb Z`$ if it depends only on circular distance to $`u`$ and decreases weakly with this distance. A nonempty interval indicator of length $`a`$ beginning at $`v`$ has center $`v+(a-1)/2`$. The convolution of two interval indicators is symmetric decreasing about the sum of their centers by the level-set calculation, also for total length above $`n`$ since complementing both shifts each center by $`n/2`$. By expansion into nested interval indicators this holds for arbitrary nonnegative symmetric decreasing functions on this circle. A full interval contributes a constant and its center can be ignored.

### Induction

Suppose $`f\prec F`$ and $`g\prec G'`$ denote two majorizations. Then

```math
\sum_x f(x)g(x)\le \sum_i f_i^\downarrow g_i^\downarrow
  \le \sum_i F_i^\downarrow (G')_i^\downarrow.
```

The first step follows by sorting the two lists in the same order. For the second, apply partial summation against a decreasing vector twice.

Start the convolution with the possibly nonuniversal set. Let $`f`$ be the representation vector so far and $`F`$ the comparison for intervals. Add a universal set $`A`$ and test any $`k`$ outputs $`C`$. We have

```math
\sum_{z\in C}(f*1_A)(z)=\sum_x f(x)(1_C*1_{-A})(x).
```

By Theorem 1 the second factor on the right is majorized by the convolution of intervals of lengths $`k,a`$. The resulting bound by sorted lists is attained for intervals. Indeed translate the output interval of size $`k`$ so the center of this second convolution coincides with that of $`F`$ or differs by $`1/2`$. The two distance rankings then admit a common order. Any strict distance gap at one center is at least one, so moving the center by at most half a unit cannot reverse it. Resolve ties by the second distance. Thus the sum of the largest $`k`$ outputs is bounded by its interval counterpart for every $`k`$. The totals agree. This proves Theorem 2.

## 4. Prime powers and carries

For clarity we recall the Fourier minor argument for $`n=p^\beta`$. Let $`A=\{u_1<\cdots<u_a\}`$ with representatives in $`[0,n-1]`$. Divide the alternant $`\det(X_j^{u_i})`$ by $`\prod_{i<j}(X_j-X_i)`$. This gives a polynomial with integer coefficients. Its value at all ones is

```math
\det\left(\binom{u_i}{j-1}\right)_{i,j=1}^a
  =\prod_{i<j}\frac{u_j-u_i}{j-i}.
```

The first identity follows by expanding at $`X_j=1`$ and taking the least possible total degree of an alternating polynomial, the second by the leading coefficients of the binomial polynomials.

The valuation at $`p`$ of the numerator product counts, summed over $`p^r`$ with $`r\ge1`$, pairs of elements coinciding modulo $`p^r`$. At each $`r`$ this count is minimized by the residue counts differing by at most one. When $`A`$ has this property, all the counts agree with those of an interval. Thus the displayed integer is prime to $`p`$. The map $`\mathbb Z[\zeta]\to\mathbf F_p`$ sending $`\zeta`$ to $`1`$ exists since $`\Phi_{p^\beta}(1)=p`$. Substitution of any $`a`$ distinct powers of $`\zeta`$ for the $`X_j`$ therefore leaves the quotient nonzero. The Vandermonde is nonzero as well.

A complete set of representatives modulo $`p^\alpha`$ is uniform at every coarser modulus and injective at every finer one. This proves the first assertion of Corollary 3. For odd $`p`$, the convolution of $`l`$ copies of $`1_I`$ is symmetric decreasing about zero, so the central $`m`$ entries indeed realize its largest possible sum on $`m`$ outputs. Apply Theorem 2 to get (2).

For two inputs and any prime, the interval convolution has superlevel sizes $`2m-2j+1`$ for $`1\le j\le m`$. The mass outside its $`m`$ largest entries is

```math
\sum_{j=1}^m (m-2j+1)_+=\lfloor m^2/4\rfloor.
```

For even $`m`$ the interval $`[-m/2+1,m/2]`$ has center $`1/2`$ and its twofold convolution has center one. Thus using the same interval for the output attains this bound as well.

## 5. Scope

The distribution condition matters. Merely meeting every class at some coarse modulus does not imply (1). For example, in $`\mathbb Z/125`$, let $`A`$ consist of the full class zero modulo five and one point in each other class. For $`B`$ the class zero, the counts are $`25`$ on that class and one elsewhere. At cap eight the sum is $`300`$, below the interval value $`368`$.

Run `python3 -IB check.py` in this directory for [independent finite checks](check.py). The script compares all sorted partial sums in 341,435 two-set and 33,090 three-set examples. For pairs it uses orders 2 through 12 and 16, reducing by translations and common unit dilations. At prime powers it tests the residue criterion. At the other orders it uses only sets certified by Fourier minors in a finite field of characteristic one modulo the order. A nonzero determinant after this reduction certifies the complex determinant, since the chosen root has exact order and is the image of a complex primitive root under cyclotomic reduction. For triples it uses orders 4, 5, 7, 8 and 9.

OpenAI Codex and collaborating AI agents developed this proof under human direction. It grew out of bounds for weighted sums in the [Lonely Runner problem](../bounded-height/). The proof has no formal verification.
