# A nontrivial scalar character in the row test

[Results](README.md) · [Consequences](relations.md)

## 1. The exchange to use

Work on the independence event of [Theorem 2](README.md#3-joint-absolute-continuity), which is preserved by (2) since $`F_z`$ is a rational vector space and the module scales exactly. All branch comparisons on $`\nu`$ hold after this restriction and the addition of the transported random data.

Use [the selected-row estimate](../phase-rows/exchange.md#1-the-estimate-to-prove), with the following extension of the tests. In addition to the data and row, allow a variable $`y\in S^k`$, requiring the function $`f(z,v,y)\in[0,1]`$ to be jointly continuous in $`v,y`$ at fixed data and use only finitely many fixed places of $`v`$ besides the real place. Require the same invariance for all $`v,y`$, leaving $`y`$ unchanged. These tests include the earlier generators and continuous functions on $`S^k`$. They are closed under continuous combinations with range in $`[0,1]`$. They are also measurable for the asserted product field by taking a countable dense set of $`y`$ values and using continuity.

Fix $`R,B\ge1`$ and select any nonzero integral row $`w(z)`$ of length at most $`B`$ on part of $`|s|\le R`$. Use $`\lambda_\Psi`$ for the measure of this selection with its scalar observations.
It suffices to prove, for each $`\epsilon>0`$ and one constant for all these tests,

```math
\int f\,d\lambda_\Psi
  \le\epsilon+C_{\epsilon,B,R}
\int_{\{|s|\le2R,\ |v_\infty|\le3B\}} f\,d(\mathsf V\otimes m_{S^k}).
\tag{5}
```

Indeed approximate event indicators and exhaust the selections as in the cited argument.

Take the [same exchange and cuts](../phase-rows/exchange.md#2-exchange) with total loss below $`\epsilon`$, using $`|s|\le 2R`$ at source and $`|s'|\le R`$ at target. Recall the independent uniform integer $`h\in[H/2,H]`$ and the endpoints

```math
Y=\exp(e^{m}),\qquad T=\exp(e^h),
  \qquad m=m(H)\to\infty,\quad m=o(H).
```

We can take $`m`$ arbitrarily slowly. On retained sources we can require that $`d`$ in (2) is the product of **all** agreements $`p\mid a`$ in $`(Y,T]`$. Indeed the eligible agreements include all regular ones there by [the arrays](../phase-sequences/profiles.md#2-which-primes-can-be-moved), and every sufficiently large agreement is regular by [the lattice theorem](../phase-fibers/README.md#2-lattices-of-agreements). These additional losses tend to zero. Use the source lattice

```math
\mathcal M=d\Gamma(X_d)\subseteq\Gamma(X),\qquad
D=\operatorname{covol}(\mathcal M),\qquad
\lambda_1(\mathcal M)\ge T^{a_0} \tag{6}
```

where $`X_d=D_{1/d}(X-j_d)`$ and $`a_0>0`$ is fixed.
By (2) of that lattice theorem and [the local description (9)](../phase-fibers/local.md#2-a-compact-module), at almost every fixed source for all sufficiently large $`H`$ the local closure of $`\mathcal M`$ is $`M_p(z)`$ at every $`p\mid d`$, and $`K_\ell(X)`$ elsewhere.

At fixed source and endpoint, a retained branch gives the row

```math
v=(q/d)w(z')\in\mathcal M^*,\qquad |v|\le2B,
```

and the target scalar observations equal $`v\Psi=(v\Psi_i)_i`$ exactly. Discard sources whose exceptional list for the test meets primes above $`Y`$, at vanishing cost. The target test becomes $`f(z,[v],v\Psi)`$.

Recall [the multiplicity bound](../phase-rows/exchange.md#3-multiplicity-and-volume). There are a list $`\mathcal P\subset(Y,T]`$ of primes, surjections $`\pi_p:\mathcal M^*\to\mathbb F_p`$ for $`p\in\mathcal P`$, and $`0<\kappa<a_0/20`$. Put

```math
Z=\prod_{p\in\mathcal P}(1+1/p),\qquad
\mathcal N=\{n\le T^\kappa:n\mid\prod_{p\in\mathcal P}p\}.
```

After the cuts the branch mass at each row is bounded by

```math
\frac{C}{DZ}\sum_{n\in\mathcal N}
1_{\{\pi_p(v)=0\ (p\mid n)\}}, \tag{7}
```

by expanding the subproduct count. Constants are independent of $`f`$.

## 2. Excluding low denominators

The dual of $`S^k`$ consists of $`t\in\mathbb Q^k`$. Its character at $`v\Psi`$ is the standard scalar character at $`v\Theta`$ for

```math
\Theta=\sum_i t_i\Psi_i.
```

Use the convention that the scalar character on a representative with integral finite coordinates is $`e(x_\infty)=\exp(2\pi i x_\infty)`$.

Take $`t\ne0`$, so $`\Theta\notin F_z`$. Take measurable representatives $`(x_\infty,x_f)`$ of $`\Theta`$ with $`x_f`$ in the product of the local closures of $`\Gamma(X)`$. By the Chinese remainder theorem there exists $`c_d\in\Gamma(X)`$ with

```math
x_f+c_d\in\widehat{\mathcal M},
```

the product of the local closures of $`\mathcal M`$. Indeed reduction from $`\Gamma(X)`$ to the finite quotient by $`\mathcal M`$ gives all the local classes. Thus for $`v\in\mathcal M^*`$ the character is $`e(v(x_\infty+c_d))`$.

We may choose $`m(H)`$ so slowly that for almost every datum, all $`t\ne0`$, all fixed positive integers $`n_0`$ and all fixed $`A\ge1`$, eventually on every retained source array

```math
\operatorname{dist}\left(x_\infty+c_d,
  n_0^{-1}\mathcal M\right)>A. \tag{8}
```

Use the source Euclidean norm throughout.

Indeed for any fixed $`c\in U`$ we have

```math
x_p+c\notin M_p(z)
  \quad\text{at infinitely many agreements }p, \tag{9}
```

where $`x_p`$ is the component of $`x_f`$. At all large nonagreements membership holds by integrality and the local description. Finitely many failures could be cleared by an integer, giving $`\Theta\in F_z`$. By (9) we can require one such failure in $`(Y,\exp(e^{H/2})]`$ eventually for each $`t,c`$, simultaneously almost everywhere. To spell out the choice, use a countable enumeration in measurable rational bases. At $`m=j_0`$ fixed, choose $`H_{j_0}\ge j_0^2`$ strictly increasing so that failure to find the required prime for any of the first $`j_0`$ choices at $`H_{j_0}`$ costs at most $`2^{-j_0}`$ on the doubled window. Use $`m=j_0`$ until the next cutoff and apply Borel–Cantelli.

If (8) fails there is a $`b_0\in n_0^{-1}\mathcal M`$ with $`|x_\infty+c_d-b_0|\le A`$. Then $`c=c_d-b_0`$ belongs to a fixed finite subset of $`n_0^{-1}\Gamma(X)`$ at this datum. At all $`p\mid d`$ we have $`x_p+c\in M_p(z)`$ for sufficiently large $`H`$ since $`p\nmid n_0`$. This contradicts the choice above and proves (8).

## 3. The shifted Poisson sum

At a fixed datum as in §2 take any smooth compactly supported function $`g`$ of the real row. Impose any union of residue classes at fixed low modulus $`n_0`$ in $`\Gamma^*(X)`$, understood on $`\mathcal M^*`$ through the identical local lattices at the primes dividing $`n_0`$. Use $`\sum_v^{(n)}`$ for the sum over $`v\in\mathcal M^*`$ satisfying these low tests and $`\pi_p(v)=0`$ for $`p\mid n`$.

For fixed $`t\ne0`$, uniformly over the retained arrays, we claim

```math
\frac1{DZ}\sum_{n\in\mathcal N}
  \left|\sum_v^{(n)} g(v)e(v(x_\infty+c_d))\right|=o(1). \tag{10}
```

The row restrictions comprise a fraction at most $`1/n`$ of the classes modulo $`nn_0\mathcal M^*`$, by surjectivity and the Chinese remainder theorem. Poisson summation on each class and summation of absolute values over the classes give

```math
\left|\sum_v^{(n)} g(v)e(v(x_\infty+c_d))\right|
  \le \frac Dn\sum_{b_0\in (nn_0)^{-1}\mathcal M}
|\widehat g(b_0-x_\infty-c_d)|.
```

The lattice in the sum has minimum spacing at least $`T^{a_0-\kappa}/n_0`$ by (6). Thus the portion farther than $`A`$ from the shift is uniformly small as $`A\to\infty`$ by rapid decay and packing, using spacing at least one.
Its normalized contribution is small as well since $`\sum_{n\in\mathcal N}1/n\le Z`$.

For fixed $`A`$ and large $`H`$ there is at most one $`b_0`$ within distance $`A`$, **common to all moduli for which any such point occurs**. Indeed two distinct points for $`n,n'`$ differ by a nonzero element of $`(nn'n_0)^{-1}\mathcal M`$, of length at least $`T^{a_0-2\kappa}/n_0`$. By (8) the least positive integer $`m_*`$ with $`m_*n_0 b_0\in\mathcal M`$ exceeds one. It divides every contributing $`n`$. Thus some fixed prime $`p>Y`$ divides them all and

```math
\sum_{n\in\mathcal N:\ p\mid n}1/n
  \le Z/(p+1).
```

This proves (10), by taking $`H\to\infty`$ first.

## 4. Finishing the estimate

At the fixed source, approximate the test of §1 on the compact product of the real row ball of radius $`3B`$, the local integral row lattices used by the test and $`S^k`$. Use smooth real functions, functions constant on residue classes at a fixed modulus and trigonometric polynomials, with the approximating test a finite sum of products of these. By uniform approximation, addition of a small constant and multiplication by a smooth nonnegative real cutoff equal to one through $`2B`$ and supported inside $`3B`$, obtain a nonnegative majorant on the smaller ball. Its integral for row volume and scalar Haar is at most the integral of $`f`$ on the larger ball plus an arbitrarily small error.

Apply (7) to this majorant and extend the row sums before expanding it, which uses its nonnegativity. Nontrivial scalar characters contribute $`o(1)`$ after normalization by (10). For the constant character use the [unshifted lattice count](../phase-rows/exchange.md#3-multiplicity-and-volume). Explicitly each smooth test contributes $`D/n`$ times its real integral times its low residue fraction, up to $`o(D/n)`$ uniformly by (6) and Poisson summation. Summing first over the finite expansion gives the integral of the majorant for this term, with nonnegative value. Now use $`\sum_{n\in\mathcal N}1/n\le Z`$.

It follows by removing the approximation that the upper limit of the expected retained target test at this source is at most $`C`$ times the desired row and scalar integral. This includes the average over $`h`$ by uniformity. Before the multiplicity bound the retained expectation is bounded by one. Therefore reverse Fatou and the exchange identity, adding back the discarded mass, give (5). This proves (4).

For an arbitrary measurable choice of nonzero rational row, partition according to a positive integer multiplier making the row integral. For each multiplier the preceding result applies to the integral row and division by that multiplier preserves Haar probability of $`S^k`$. This gives the last assertion of Theorem 2.
