# Two fourth moments for the character sums

[Theorems](README.md) · [Intermediate speeds](intermediate.md) · [Inverse matrix bound](high.md#1-inverse-matrix-bound)

## 1. Small coefficients and small conductors

We prove [(20)](intermediate.md#4-the-fixed-list-of-middle-indices) with

```math
\kappa=10^{-5},\qquad \beta=3\kappa.
```

Recall that $`N^{1/50}\le J\le N^{.97}`$, that $`Q'=q/(cQ_0)=N^{1+o(1)}`$, and that $`a=-\ell B`$ is fixed with $`|a|\le JN^{o(1)}`$ and $`\gcd(a,Q')=1`$. In each of $`X=v_x/d`$ and $`Z=v_z/d`$ the index ranges over at most $`L=N^{1+o(1)}`$ consecutive integers before the sublist and residue restrictions. The slope $`g`$ and divisor $`d`$ are both coprime to $`Q'`$. Hence residue multiplicity is at most $`1+L/Q'=N^{o(1)}`$. Orthogonality gives at each $`q`$

```math
\sum_{\chi\bmod Q'} (|U_{q,\chi}|^2+|V_{q,\chi}|^2)
  \le N^{2+o(1)}. \tag{21}
```

Thus terms with $`\max_I |S_\chi(I)|\le JN^{-\kappa}`$ contribute at most the right side of (20), since $`\varphi(Q')\ge Q'/\tau(Q')=N^{1-o(1)}`$. Call the remaining characters large at $`q`$.

Write $`\chi_0`$ for the primitive character inducing $`\chi`$, of conductor $`D\mid Q'`$. This includes $`D=1`$ for the principal character with $`\chi_0`$ identically one. To remove the unit conditions at primes of $`Q'`$ outside $`D`$, use Möbius inversion on $`h_1\mid j`$ and $`h_2\mid j+a`$, with $`h_1,h_2`$ squarefree products of such primes. They must be coprime since $`a`$ is a unit. There are $`N^{o(1)}`$ choices. With the residue modulo $`Q_0`$ this gives progressions $`j\equiv r\bmod m`$, $`m=Q_0 h_1 h_2`$ coprime to $`D`$. Thus (19) is a signed sum of terms

```math
\sum_{\substack{j\in I\\j\equiv r\bmod m}} F(j)
  -\frac{|I|}{mD}\sum_{j\bmod D}F(j),\qquad
F(j)=\chi_0(j+a)\overline{\chi_0(j)}. \tag{22}
```

Indeed every $`j\bmod D`$ has $`Q'/(D h_1 h_2)`$ lifts in the complete sum with the two divisibilities.

Each term is $`O(1+|I|/m)`$. For $`D>1`$, the complete untwisted sum is $`\mu(D)`$, the Möbius function. To see this, change variables $`\nu=1+a/j`$ as in (18). In the sum of $`\chi_0(\nu)`$ over units, impose $`(\nu-1,D)=1`$ by inclusion-exclusion. For every proper divisor $`d'`$ of $`D`$ the sum over units $`\nu\equiv1\bmod d'`$ vanishes by primitivity. Indeed the reduction on units is surjective and the character is nontrivial on its kernel.

For every integer $`k`$,

```math
\left|\sum_{j\bmod D}F(j)\mathrm e_D(kj)\right|
  \le 2^{1/4}D^{3/4}\tau(D)^{1/2}\gcd(k,D)^{1/4}. \tag{23}
```

In the variables $`\nu`$ this sum is the eigenvalue at the vector $`\chi_0(u)`$ of the restriction to unit rows and columns of the matrix

```math
1_{\{(v-u,D)=1\}}\mathrm e_D(ka u\overline{v-u}).
```

Indeed take $`v=u\nu`$ in each row. Apply (11) using $`(a,D)=1`$.

Complete the progression in (22) by finite additive Fourier expansion modulo $`D`$, in the index $`i`$ with $`j=r+mi`$. Its complete coefficients are the twists in (23) at frequencies $`k\bar m`$ up to phases. The zero frequency cancels the subtracted term to within one by rounding. For the rest use the geometric sum bound $`O(D/|k|)`$ at signed frequencies $`0<|k|\le D/2`$ and

```math
\sum_{1\le k\le D/2}\frac{\gcd(k,D)^{1/4}}{k}
  \ll \tau(D)\log(2D),
```

by summing over common divisors. Thus (22) is $`O(1+D^{3/4}N^{o(1)})`$, also true at $`D=1`$ by rounding.

It follows that every large character has $`D>J^{6/5}`$, since otherwise $`D^{3/4}\le J^{9/10}`$. Terms with $`m>N^\beta`$ cannot account for largeness by the trivial bound. On the rest the complete mean in (22) is negligible by the untwisted identity. Consequently some $`m\le N^\beta`$ and residue $`r`$ give

```math
\max_I\left|\sum_{\substack{j\in I\\j\equiv r\bmod m}}F(j)\right|
  \ge J N^{-\kappa-o(1)}. \tag{24}
```

## 2. Counting large characters

Use dyadic intervals $`D_0\le D<2D_0`$ meeting $`D>J^{6/5}`$. For fixed $`m,r`$ the sum over these $`D`$ and their eligible primitive characters of the fourth powers on the left of (24) is at most

```math
N^{o(1)}D_0(D_0J^2+J^4). \tag{25}
```

To prove it first use a fixed interval. Exclude $`j=0,-a`$ throughout, since $`D>1`$. Enlarge to all characters for each modulus. By orthogonality we count congruences between products of two fractions

```math
b(j)=(j+a)/j
```

on each side, requiring the numerators and denominators to be units. Each contributes at most $`2D_0`$. Products unequal as rationals can agree modulo at most $`N^{o(1)}`$ moduli, by the divisor bound on the nonzero integer obtained by clearing denominators. This gives the $`J^4`$ term in (25).

For exact equalities the number of quadruples is at most $`J^2 N^{o(1)}`$. In fact for a fixed product $`b\ne0,1`$ from the allowed range the pairs satisfy

```math
((b-1)j_1-a)((b-1)j_2-a)=a^2 b.
```

After clearing the denominator of $`b`$ in each factor the right side is a nonzero integer of polynomial size. Each factor determines its index, so the divisor bound gives $`N^{o(1)}`$ pairs. For $`b=1`$ the pairs lie on $`j_1+j_2=-a`$ and there are at most $`JN^{o(1)}`$ of them, sufficient after squaring. Exact equalities cost at most $`2D_0`$ moduli each. This proves the claimed count.

To include the maximum, embed the interval of allowed indices in one of dyadic length $`JN^{o(1)}`$. Every tested interval is a union of $`O(\log N)`$ dyadic blocks from this decomposition. Bound the fourth power by $`O(\log^3 N)`$ times the sum of the fourth powers over all blocks. At each level the disjoint blocks count no more quadruples than the original full range. This proves (25).

There are $`O(N^{2\beta})`$ progressions to try in (24), and each primitive character of conductor $`D`$ induces at most one character per eligible $`Q'`$ divisible by $`D`$. Thus it appears for at most $`N^{1+o(1)}/D_0`$ choices of $`q`$. Dividing (25) by the fourth power in (24), the total number of large pairs $`(q,\chi)`$ in this dyadic range is at most

```math
N^{1+4\kappa+2\beta+o(1)}(D_0/J^2+1). \tag{26}
```

## 3. A fourth moment on the fixed list

We claim

```math
\sum_{q,\chi:\ D_0\le D<2D_0}|V_{q,\chi}|^4
  \le N^{5+o(1)}J/D_0. \tag{27}
```

The sum here can include small characters. Since $`d`$ is a unit,

```math
\chi(Z)=\overline{\chi_0(d)}\,\chi_0(v_z)
1_{\{(v_z,Q')=1\}}.
```

Expand the indicator by Möbius inversion over $`h\mid Q'`$ with $`h\mid v_z`$. Hölder costs at most $`\tau(Q')^3`$ in fourth powers. It suffices to sum the fourth powers for the fixed lists

```math
\sum_{z:\ h\mid v_z} b_z\overline{\chi_0(v_z)}
```

over $`h`$ and all primitive characters in the range with $`(D,g)=1`$, and multiply by $`N^{1+o(1)}/D_0`$ for the possible lifts to $`q`$.

For fixed $`h`$ let $`n_h`$ count the labels in this support, so $`\sum_h n_h^2\le N^{2+o(1)}`$ by the divisor bound. Square the sum and group by

```math
v_z v_{z'}=A^2+g n.
```

The integers $`n`$ lie in an interval of length at most $`2ML+1\le N^{2+o(1)}J`$, since $`v_z`$ varies over an interval of length $`gL`$ inside $`[1,M]`$. Each product occurs at most $`N^{o(1)}`$ times by the divisor bound, as $`M\le N^{1.97}`$. The resulting coefficients $`c_n`$ thus satisfy

```math
\sum_n|c_n|^2\le N^{o(1)}n_h^2.
```

Their squared sum after testing against $`\overline{\chi_0(A^2+gn)}`$ is the fourth power we need.

For clarity the required large sieve inequality for these coefficients is

```math
\sum_{\substack{D_0\le D<2D_0\\(D,g)=1}}\ \sum_{\chi_0\bmod D}^{\mathrm{prim}}
  \left|\sum_n c_n\overline{\chi_0(A^2+g n)}\right|^2
  \ll \big(2ML+1+D_0^2\log(2D_0)\big)\sum_n|c_n|^2. \tag{28}
```

For a primitive character its Gauss transform $`\sum_{u\bmod D}\chi_0(u)\mathrm e_D(u v)`$ equals $`\overline{\chi_0(v)}`$ times its value at one. For nonunit $`v`$ the vanishing follows by multiplying $`u`$ by a unit congruent to one modulo $`D/(v,D)`$ on which the character is nontrivial. The value at one has modulus $`\sqrt D`$ by additive Parseval. Use this transform, enlarge the sum to all characters after transformation, and apply character orthogonality. At modulus $`D`$ this bounds the sum by

```math
\frac{\varphi(D)}{D}\sum_{u\bmod D}^{*}
  \left|\sum_n c_n\mathrm e_D(ug n)\right|^2.
```

The constant phase disappears and multiplication by $`g`$ permutes the units. The frequencies from all moduli are distinct reduced fractions spaced at least $`1/(4D_0^2)`$ apart on the circle. On an interval of consecutive $`n`$ of length at most $`2ML+1`$ the Gram matrix of their exponentials has absolute row sums $`O(2ML+1+D_0^2\log(2D_0))`$. Indeed each off-diagonal entry costs $`O(1/\|\alpha-\alpha'\|)`$ by the geometric sum. This row bound implies (28) by Cauchy–Schwarz or duality. Since $`D_0\le N^{1+o(1)}`$, summing (28) over $`h`$ and including the lifting factor proves (27).

## 4. Conclusion

By (26), (27) and Cauchy–Schwarz, the sum of $`|V_{q,\chi}|^2`$ over the large characters of this conductor range is at most

```math
N^{3+5\kappa+o(1)}(1/J+J/D_0)^{1/2}.
```

The sum of $`|U_{q,\chi}|^2`$ is at most $`N^{3+o(1)}`$ by (21). In (20) bound $`|S_\chi(I)|\le JN^{o(1)}`$ trivially and use Cauchy–Schwarz again. Since $`D_0>J^{6/5}/2`$, this gives a total large-character contribution at most

```math
N^{2+5\kappa/2+o(1)} J^{1-1/20}
  \le N^{2-\kappa+o(1)} J,
```

including the logarithmic number of conductor ranges. This proves (20), hence (5) by [the reduction](intermediate.md#4-the-fixed-list-of-middle-indices) and [the high range](high.md#3-summing-the-phases).
