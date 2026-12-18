# Polynomial averages on strips

[Main results and proof index](README.md)

## 1. The comparison

Use $`G=\mathbb Z/P\mathbb Z`$ with $`N^A\le P\le2N^A`$ prime, $`D\ge1`$ and $`A>10D+10`$ fixed. Take a list of at most $`N`$ nonzero integral vectors $`w_v`$ with both coordinates at most $`N^D`$ in absolute value, each vector repeated at most $`N^{1-\kappa}`$ times for some fixed $`\kappa>0`$. For each $`v`$ let $`I_v`$ be a cyclic interval in $`G`$ of at least $`P/(2N^{2D})`$ elements. The directions need not be distinct. For every [periodic nilsequence](cubes.md#1-conventions) $`\Psi`$ on $`G^2`$ of fixed complexity,

```math
\frac1N\sum_v
  \left|\mathbb E_{x\in G^2\mid w_v x\in I_v}\Psi(x)
  -\mathbb E_{x\in G^2}\Psi(x)\right|\ll N^{-c}, \tag{5}
```

for some $`c>0`$ depending only on $`A,D,\kappa`$ and the complexity bounds. In this chapter $`w_v x`$ denotes the action of the row on a column. There are no other tests in (5).

We prove (5) by excluding a sequence on which the left side is at least $`N^{-o(1)}`$. In this exclusion allow rationality bounds and Lipschitz norms up to $`N^{o(1)}`$ while the dimensions and coordinate degrees stay bounded. Failure of every uniform power saving with fixed bounds would give such a sequence by taking a diagonal.

Write $`\Psi(n)=F(g(n)\Gamma)`$ with group $`H`$. We use [Green and Tao, Theorem 8.6 with the erratum, equal sides case](https://arxiv.org/pdf/1311.6170#page=3). At a tolerance $`\varepsilon=N^{-o(1)}<1/2`$, with the basis $`\varepsilon^{-1}`$-rational, failure of $`\varepsilon`$-equidistribution on $`[J]^2`$ gives a nonzero horizontal character $`\chi`$ of modulus $`N^{o(1)}`$. Each binomial coefficient of $`\chi\circ g`$ of total degree $`l>0`$ has distance at most $`N^{o(1)}J^{-l}`$ to an integer. A horizontal character is an additive homomorphism $`H\to\mathbb R/\mathbb Z`$ vanishing on $`\Gamma`$, with modulus the length of its integral coefficient vector. It lifts to a real homomorphism taking integer values on $`\Gamma`$.

Here we can use a repeated lower central filtration as in [the conventions](cubes.md#1-conventions), also after passing to a rational kernel below. The needed adapted basis and polynomial bounds follow from [GT Proposition A.10](https://arxiv.org/pdf/0709.3562#page=59). Indeed the successive lower central Lie algebras are spanned by brackets of basis elements of bounded length, with coefficient heights $`N^{o(1)}`$, and at a kernel one first takes a rational basis by bounded-dimensional linear algebra. Coordinate changes are polynomial of bounded degree by nilpotence. On passing to any such basis the Lipschitz norm remains $`N^{o(1)}`$, also after left translation by an element with bounded coordinates. In the right-invariant chain metric, a link of length $`\le1`$ maps to a difference conjugated by that element, a polynomial with zero constant term and coefficients of size $`N^{o(1)}`$, as in [the metric calculation](../nil/inputs.md#3-finite-covers-for-the-rational-factors).

## 2. Descent along a constant character

Argue by induction on the dimension of $`H`$, the zero-dimensional case being trivial. Suppose we have a sequence with discrepancy at least $`N^{-o(1)}`$. Choose the tolerance above sufficiently small that the rationality requirement holds and $`\varepsilon\|F\|_{\mathrm{Lip}}`$ is at most one tenth the discrepancy. There are only $`N^{o(1)}`$ possible obstructing characters under the resulting modulus bound.

For any horizontal character let $`u(n)`$ be the real lift evaluated on $`g(n)`$. The polynomial $`u`$ has bounded total degree and is periodic modulo one in both variables. Every nonconstant coefficient in its multivariate binomial expansion belongs to $`P^{-1}\mathbb Z`$. Indeed, for each coordinate $`i`$ the difference $`u(n+Pe_i)-u(n)`$ is integer valued, so all its binomial coefficients are integers by finite differences. For the coefficient of index $`\alpha`$ in $`u`$ with $`\alpha_i>0`$, use the coefficient of index $`\alpha-e_i`$ in this difference. It equals $`P`$ times the coefficient sought, plus a sum of higher coefficients times $`\binom Pj`$ with $`j\ge2`$. These multipliers are divisible by $`P`$ for $`P`$ larger than the fixed degree. Descending induction proves the assertion. In particular modulo one $`u`$ is a constant plus an ordinary polynomial with coefficients $`\alpha/P`$ for integers $`\alpha`$, by inverting the bounded factorials modulo $`P`$.

Suppose some potential obstructing character has constant value on the original orbit, along a subsequence. Dividing its real lift by the positive generator of its image on $`\Gamma`$ gives a primitive lift $`\lambda`$ with $`\lambda(\Gamma)=\mathbb Z`$. This generator is at most $`N^{o(1)}`$ by the coordinate generators of $`\Gamma`$ and the modulus bound. The primitive character is also constant on the orbit modulo one, by the preceding denominator statement and coprimality with $`P`$.

Choose a representative $`a`$ of $`g(0)\Gamma`$ in a fixed compact coordinate range and $`\gamma\in\Gamma`$ with $`\lambda(\gamma)=1`$. Write

```math
u_0(n)=\lambda(a^{-1}g(n)),\qquad
g_0(n)=a^{-1}g(n)\gamma^{-u_0(n)}.
```

Then $`u_0`$ is integer valued, $`g_0`$ lies in the connected rational subgroup $`H_0=\ker\lambda`$, and

```math
F(g(n)\Gamma)=F(a g_0(n)\Gamma).
```

The new orbit is periodic modulo $`\Gamma_0=H_0\cap\Gamma`$ by cancellation of $`a`$ and intersection with $`H_0`$. Its coordinate degrees are bounded by the polynomial group operations and the polynomial expression for powers in exponential coordinates. The preceding basis and metric discussion applies to the rational kernel, since the defining character has modulus $`N^{o(1)}`$. Thus the induction hypothesis for $`H_0/\Gamma_0`$ contradicts the assumed discrepancy.

## 3. The nonconstant characters

We may now assume all the possible obstructing characters are nonconstant on the original orbit. The full mean differs from the Haar integral by at most the chosen tolerance times the test norm. To see this, one can repeat the full orbit on $`[mP]^2`$ for arbitrarily large integers $`m`$. Any obstruction there would, for large enough $`m`$, have all nonconstant coefficients zero modulo one by the $`P^{-1}\mathbb Z`$ property.

For a strip, write $`w_v=(a,b)`$ with $`a\ne0`$, interchanging the two axes if necessary. Use the variables $`t=w_v x`$, $`z=x_2`$. Partition $`I_v`$ into consecutive blocks of length

```math
J=\lfloor P/N^{2D+1}\rfloor,
```

leaving a fraction $`O(1/N)`$ of its elements unused. For any $`\lambda\in G^\times`$ the mean over a full block and all $`z`$ is the average over $`z_0\in G`$ of equal-sided sums, parameterized by

```math
t=t_0+n_1,\qquad z=z_0+\lambda n_2,\qquad
x=\big((t-bz)/a,z\big)^T,\qquad n_1,n_2\in[J].
```

Use integer representatives for these affine substitutions, which preserve coset periodicity and the coordinate degree bounds.

Each possible obstructing horizontal polynomial, modulo one, is a constant plus $`P^{-1}`$ times a nonconstant polynomial over $`G`$. The affine substitution preserves its degree since it is invertible. In degree $`l\ge2`$, a top coefficient is nonzero also in the binomial expansion modulo one because the relevant factorials are invertible modulo $`P`$. Thus its distance to an integer is at least $`1/P`$, whereas $`N^{o(1)}J^{-l}=o(1/P)`$. This rules out such an obstruction.

For a linear polynomial write the original nonzero frequency as $`(m_1,m_2)`$ in $`G^2`$. An obstruction requires

```math
|m_1/a|_P,\quad |\lambda(m_2-bm_1/a)|_P
  \le N^{2D+1+o(1)}.
```

Choose $`\lambda`$ for this $`v`$ to violate the second bound for all nonzero second slopes simultaneously. This is possible because each slope forbids at most $`N^{2D+1+o(1)}`$ values and there are only $`N^{o(1)}`$ candidates. All remaining obstructions require

```math
(m_1,m_2)=k(a,b)\pmod P,\qquad 0<|k|\le N^{2D+1+o(1)}.
```

With the least absolute representatives these are exact equalities by the size bounds. Any nonzero coordinate therefore permits only $`N^{o(1)}`$ values of $`k`$ by the divisor bound, each giving a single vector and at most $`N^{1-\kappa}`$ indices.

The exceptional indices over both axis choices and all candidate characters number at most $`N^{1-\kappa+o(1)}`$. Elsewhere the conditional mean differs from Haar by at most $`\varepsilon\|F\|_{\mathrm{Lip}}`$ plus $`N^{-1+o(1)}`$ from the unused elements. This contradicts the discrepancy, completing the induction and proving (5).
