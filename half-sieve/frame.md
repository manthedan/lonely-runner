# Coordinates at a random time

[Main results and proof index](README.md)

## 1. A Farey interval and its two lifts

Use [the original windows](README.md#1-lists-and-theorems). Write $`2t=s+\kappa`$ with $`s`$ uniform on $`[0,1)`$ and $`\kappa`$ an independent uniform bit. Set $`Q=\lfloor N\sqrt D\rfloor`$. Put $`s`$ between the consecutive reduced fractions

```math
a_1/d_1<s<a_2/d_2
```

of the Farey sequence of order $`Q`$, ignoring endpoints. Here $`d_1 a_2-d_2 a_1=1`$, and the denominator pairs run once through

```math
1\le d_i\le Q,\qquad d_1+d_2>Q,\qquad \gcd(d_1,d_2)=1.
```

For completeness, inserting the mediant between neighbors with determinant one preserves that determinant. Every fraction in between has vector a positive integer combination of the neighbors by unimodularity, so the first possible insertion has denominator the sum and is exactly the mediant. This proves the determinant assertion by induction from order one. Conversely each indicated pair gives a unique such determinant-one pair of fractions in $`[0,1]`$ by solving the integer equation, with no intervening fraction of order $`Q`$ by the same argument.

The denominator pair has probability $`1/(d_1d_2)`$ and, conditional on it, $`u=(s-a_1/d_1)d_1d_2`$ is uniform on $`[0,1]`$. Use coordinates $`h=(h_1,h_2)\in\mathbb Z^2`$ for every pair in (1) by

```math
v=d_1h_1+d_2h_2,\qquad n=(a_1+\kappa d_1)h_1+(a_2+\kappa d_2)h_2.
```

The integer matrix is unimodular. Conditional on $`d_1,d_2`$, the second row modulo two is uniform over the two rows completing the first to a matrix of determinant one, by the independent bit $`\kappa`$. The real coordinates in (1) are

```math
\left(\frac{d_1h_1+d_2h_2}{ND},\
  N\left(\frac{u h_1}{d_2}-\frac{(1-u)h_2}{d_1}\right)\right).
\tag{5}
```

This map of $`h`$ has determinant $`-1/D`$. Each nonzero $`h`$ will be written uniquely as $`k r`$ with $`k\ge1`$ and $`r`$ primitive, meaning its two entries are coprime. This specifies an oriented ray. Since $`v>0`$, each distinct real center corresponds to just one ray.

## 2. Cells for real and finite coordinates

Fix $`0<\eta<1/4`$ and $`K\ge1`$. Use a mesh $`1/T`$ on $`d_1/Q,d_2/Q,u`$ with $`T=\lceil(\log N)^2\rceil`$. Retain cells in the Farey triangle with both first coordinates at least $`\eta`$ throughout, cutting along the diagonal of boundary cells. Use half-open conventions for edges. The retained cells have total probability $`1-O(\eta)-o(1)`$. Indeed for $`d_1\le(\eta+1/T)Q`$ there are at most $`d_1`$ possible $`d_2`$, all at least $`(1-\eta-1/T)Q`$, and similarly after interchanging the two denominators.

In a retained cell fix one representative triple of real parameters in its closure. The matrix in (5), applied to $`h/\sqrt D`$ instead of $`h`$ with the compensating factor $`\sqrt D`$, and its inverse are bounded in terms of $`\eta`$. The matrix changes by $`O_\eta(1/T)`$ across a cell. Thus $`\|h\|\ll_\eta\sqrt D`$ for every candidate, and membership in each window can be bounded from above and below by tests on $`h`$ fixed throughout the cell. Use the representative map and expand or contract each window by a sup-norm margin $`C_\eta/T`$ with a sufficiently large constant. The changed sets are polygonal with bounded complexity and their areas differ from the original areas by $`O_\eta(1/T)`$. These tests sandwich every relevant indicator before applying the arithmetic restrictions, including numerator parity. Only $`k\le K`$ will be used until the last step.

Take the low primes and their modulus to be

```math
p\le P_0=\frac{\log D}{(\log\log D)^2},
  \qquad m=\prod_{p\le P_0}p=D^{o(1)}.
```

Here and below $`N`$ is sufficiently large. The bound on $`m`$ follows even by $`\log m\le P_0\log P_0`$. Also $`z>P_0`$ by the bound for $`D`$ in [the sieve](sieve.md#1-counting-with-local-restrictions). Set

```math
D_0=\prod_{p\le P_0}(1-b_p/p)^{-1},\qquad \alpha=D_0/D=o(1).
```

Indeed $`D_0`$ is at most a fixed power of $`\log P_0`$. In the retained cell condition also on $`d_1,d_2`$ modulo $`m`$ and the second row modulo two. This last bit choice costs no information on the denominators beyond these residues by §1. Thus all low tests are fixed on each candidate $`h`$. The denominator weight $`1/(d_1d_2)`$ changes by a relative $`O_\eta(1/T)`$ throughout the cell, so all nonnegative probability estimates from the [coprime sampling rule](sieve.md#1-counting-with-local-restrictions) hold with relative $`o(1)`$ error. The grid size in that rule is sufficient by the bound on $`D`$ there.

## 3. High prime restrictions on rays

For each primitive ray $`r`$ independently use the following comparison model. At each prime $`P_0<p\le z`$, independently sample a scalar $`U_{r,p}`$ with the law of one coordinate of a uniform nonzero pair modulo $`p`$. The mass at zero is $`1/(p+1)`$ and that at each nonzero scalar is $`p/(p^2-1)`$. Accept $`k r`$ at this prime if $`k U_{r,p}\notin B_p`$. Accept it in the model if this holds at every high prime. For $`1\le k\le K`$, its acceptance probability is $`(1+o(1))\alpha`$ since $`p>K`$ and the discrepancy in the local probability from $`1-b_p/p`$ is $`O_R(1/p^2)`$.

For any fixed number $`j`$ of distinct candidate rays, demand acceptance of a prescribed nonempty subset of the multipliers $`1\le k\le K`$ at each. The true conditional probability for the high restrictions on the corresponding labels equals

```math
(1+o(1))\times\text{the model probability}.
\tag{6}
```

The error is uniform for fixed $`j,K,\eta`$. In particular the difference is $`o(\alpha^j)`$.

To prove this use the coprime sieve on $`(d_1,d_2)`$. At $`p`$ exclude the scalar residues on $`d_1r_1+d_2r_2`$ forbidden for any of the indicated multipliers on that ray. There are at most $`KR`$ such residues per ray and each marginal law is as in the model. Two rays linearly independent modulo $`p`$ have simultaneous exclusion probability $`O_{K,R}(1/p^2)`$ by the uniform nonzero-pair law. Hence the single prime survival probability differs from the model's by $`O_{j,K,R}(1/p^2)`$ except at primes dividing a nonzero determinant of two of the rays, where the difference is $`O_{j,K,R}(1/p)`$. Opposite directions cannot both be candidates with positive horizontal coordinate at the representative, including the small margins for large $`N`$.

Every determinant in question has absolute value at most $`C_\eta D`$. Uniformly for $`0<|n|\le C_\eta D`$,

```math
\sum_{p>P_0,\ p\mid n}1/p=o(1).
```

Indeed the primes up to $`\log D`$ cost $`O((1+\log((\log D)/P_0))/\log P_0)=o(1)`$ by the dyadic prime bound, and those above cost $`O_\eta(1/\log\log D)`$ by the product bound. Thus the accumulated local error is relative $`o(1)`$, and [the sampling rule](sieve.md#1-counting-with-local-restrictions) proves (6).
