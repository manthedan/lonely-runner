# Three successive prime moduli

[Main results and proof index](README.md)

Work with the notation of the [weighted proof](main.md). Use [the determinant thresholds](determinant.md#3-the-exponents-for-six-seven-and-eight-rows) $`\rho_6,\rho_7,\rho_8`$ and write

```math
\beta_*=\frac{11+\rho_6+\rho_7}{6}=\frac{11366405}{4097082}.
```

Suppose $`\mu>\beta_*`$. We have $`\mu>\rho_8\alpha`$, so the determinant already gives an equation for eight rows without any extra modulus.

## 1. Choice of exponents

Choose a small fixed $`\zeta>0`$ and put

```math
u_1=(\rho_7\alpha-\mu)_++\zeta,\qquad
u_2=(\rho_6\alpha-\mu)_++2\zeta,\qquad
U=L+3\zeta,\qquad
S=6u_1+5(u_2-u_1)+4(U-u_2)=4U+u_1+u_2.
```

Then $`0<u_1<u_2<U`$. Indeed $`\mu+L=1+2\alpha>\rho_6\alpha`$. We choose $`\zeta`$ so small that

```math
8t+S<1,\qquad U<1/4. \tag{1}
```

For the first inequality, at zero $`\zeta`$ the left side is at most

```math
4(3-\mu)+(\rho_6-\mu)_++(\rho_7-\mu)_+.
```

This is strictly decreasing in $`\mu`$ and equals one at $`\beta_*<\rho_7`$. For the second inequality use $`L\le3-\mu<1/4`$.

Take distinct primes $`\ell_1,\ell_2,\ell_3`$ of exponents $`u_1,u_2-u_1,U-u_2`$ respectively. The [main argument](main.md#2-rectangles-of-triples) chooses the primes from ranges containing a growing number of primes. For any required exponent $`v>0`$, take $`r=\lfloor N^v\rfloor`$ and the range $`[r/(\log r)^2,2r]`$. Indeed $`\binom{2r}{r}\ge 4^r/(2r+1)`$ and the power of each prime in it is at most $`2r`$, since each prime power gives at most one in the factorial valuation difference. Thus there are $`\gg r/\log r`$ primes up to $`2r`$, more than enough after discarding primes below the range. Put $`Q=\ell_1\ell_2\ell_3`$.

## 2. A bound on the number of projective classes

Fix $`x,G,y_1,\ldots,y_7`$ and consider all their common columns with the required units, whether or not the eighth row is present. Record the projective classes of the seven slopes modulo the three successive primes, normalizing by the first slope.

* At $`\ell_1`$ there are at most $`\ell_1^6`$ classes.
* Within any first class the determinant on seven rows gains the factor $`\ell_1^w`$ by the [determinant lemma](determinant.md). Since $`\mu+u_1>\rho_7\alpha`$, choose a sufficiently large fixed even $`D`$ to obtain a nonzero homogeneous equation on this class. Taking it primitive and reducing modulo $`\ell_2`$ gives a nonzero equation after normalization. Indeed, distinct monomials of equal total degree remain distinct on setting the first variable to one. Thus there are $`O(\ell_2^5)`$ second classes by the same monomial count as below, with just one equation on six variables.
* Within any class for the first two primes, each choice of six rows has the corresponding determinant gain $`(\ell_1\ell_2)^w`$ by the two coprime divisibilities. As $`\mu+u_2>\rho_6\alpha`$, we have a bounded degree homogeneous equation for each such choice. In particular every five of the six normalized variables satisfy a nonzero polynomial equation modulo $`\ell_3`$, using the first row to normalize and taking a primitive equation before reduction.

For the last item, the number of third classes is $`O(\ell_3^4)`$. To see this directly, fix a monomial order and a constant degree bound $`B`$ for all the equations. Every monomial involving at least five variables to powers at least $`B`$ is divisible by the leading monomial of an equation on those five variables. Reduce such monomials by the equations, and use also $`x_i^{\ell_3}-x_i`$ for each variable. The reductions decrease the monomial order and preserve values on the class set. The remaining monomials have powers below $`\ell_3`$ and at most four powers at least $`B`$, so there are $`O_B(\ell_3^4)`$ of them. Their evaluations span all functions on the class set since polynomial functions on the finite grid include each point indicator. This proves the count.

Thus there are at most $`N^{S+o(1)}`$ base classes in total for a given choice of seven rows.
