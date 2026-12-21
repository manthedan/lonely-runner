# Recentring and projecting the sparse counts

[Overview](README.md) · [The spectral calculation](filter.md)

## 1. Hilbert spaces

We recall the [affine incidence construction](../marked-annuli/incidence.md#2-an-abstract-hilbert-space). Use the limiting Gram Hilbert space $`\mathcal V`$ of the original sparse vectors and their affine copies. The finite representative of an original sparse vector is

```math
b_N(y,a)=\sum_w 1_{\{wy\in I_w\}}
1_{\{wa\in\widehat{\mathbb Z}\}} R_w(wa),
  \qquad (y,a)\in\mathbb R\times\mathbb A_f,\qquad dy\,da/N.
```

Here $`\mathbb A_f`$ denotes the additive finite adeles, with the integral part of volume one. The sum uses the sublist in question, $`R_w`$ is the original election mask of period $`w`$, and $`I_w`$ is the error interval. For a count at time $`q\theta+c`$ take the representative $`b_N(qy,qa+c)`$. Include every fixed positive rational $`q`$ and rational $`c`$, taking joint limits. The simultaneous dilation is unitary by the product formula. Translation extends to $`c\in\mathbb A_f`$ by strong continuity, since every generator is fixed by an open subgroup containing $`a_0\widehat{\mathbb Z}`$ for some fixed positive integer $`a_0`$. We use time $`\theta`$ uniform modulo $`N!`$ before taking limits.

In the limiting law given the ordinary and structured observations $`\mathcal Z`$ of the marker presentation, a vector $`b`$ is realized as a centered sparse count $`X_b`$. For generating vectors $`b,b'`$ write $`S_{b,b'}`$ for the count of pairs at the same center in the original time, and extend sesquilinearly.

By the [conditional Gram identity](../slope-colors/affine.md#1-statement),

```math
\mathbb E[X_b\overline{X_{b'}}\mid\mathcal Z]
  =\mathbb E[S_{b,b'}\mid\mathcal Z]=\langle b,b'\rangle.
\tag{2}
```

The matrix $`S`$ is positive semidefinite at every finite stage and in the limiting law on each finite collection. Thus the form

```math
Q(b,b')=X_b\overline{X_{b'}}-S_{b,b'}
```

has conditional mean zero, with conditional expected absolute value at most $`2\|b\|\|b'\|`$. Its dependence on $`b,b'`$ is continuous into $`L^1`$, also conditionally. We take the inner product linear in its first variable, and use the same notation summing over coordinates for vectors with a common auxiliary Hilbert space. These bounds still hold by Cauchy–Schwarz.

## 2. The recentered pairing

Take the [column incidence](../scaled-groups/widths.md#1-commuting-with-the-rational-action) in the horizontal box of the theorem. The column has real and finite horizontal positions $`x,u`$ and real and finite vertical positions $`z,l`$, with $`z=N(v_N\theta-l_N)`$ at finite size for speed $`v_N`$ and integer $`l_N`$. Its intensity is

```math
dx\,du\,dz\,dl
```

with probability Haar measures in the finite coordinates. Let $`v`$ be its finite speed from the limiting affine coefficients and $`u`$. Keep the ordinary conditions $`m\mid l`$ and $`v`$ a unit at all primes of $`S`$. Define the integral shift $`\tau`$ by $`\tau_p=l_p/v_p`$ at those primes and zero elsewhere. Use $`r`$ for the column mark and $`\bar r`$ for its conditional mean given these four coordinates.

Tensor $`\mathcal V`$ with $`L^2(\mathbb R^*,dz/|z|)`$. For test functions $`f,g`$ in this space, realize their sparse vectors at $`z`$ using $`\theta-\tau`$ in place of $`\theta`$, by integral representatives at the required precision. Denote these translated vectors by $`f^\tau(z),g^\tau(z)`$. Define $`\langle C_S f,g\rangle`$ by integrating

```math
\mathbb E\!\left[(r-\bar r)Q(f^\tau(z),g^\tau(z))
  \mid x,u,z,l\right] \tag{3}
```

against $`dx\,du\,dz\,dl/|z|`$ over the indicated columns. Conditional expectations here are taken on the incidence. One may first restrict to compact ordinary charts, then exhaust after the limiting law, as in the cited construction. Since the column and its data are read from the ordinary observations, (2) and its absolute bound apply conditionally before observing $`r`$. Thus $`\|C_S\|`$ is at most twice the box volume, and the definition extends to the entire space. For the original vectors with common vertical factor $`\sqrt{|z|}1_J(z)`$, this form gives the mixed discrepancy of the distinct-center sparse pair with the selected column count in $`J`$. Indeed the two centered single terms have zero pairing with $`r-\bar r`$ by the [single-mean identity with a line](../free-colors/README.md#1-substitution-lemma). The distinct-center term has the product unmarked mean by (2).

Define

```math
(U_q b_N)(y,a,z)=b_N(qy,qa,qz).
```

For $`q`$ supported on $`S`$, $`C_S`$ commutes with $`U_q`$.
Indeed the [integer-representative calculation](../scaled-groups/widths.md#1-commuting-with-the-rational-action) sends $`z`$ to $`qz`$, keeps $`l`$ fixed at $`S`$, sends $`l`$ to $`ql`$ elsewhere, and preserves the incidence law with the modified measure and the conditions on the finite coordinates. It keeps the horizontal data and bit fixed. For each sparse test at $`j(\theta-\tau)+c`$ the new test has time $`jq(\theta-\tau)+c`$. This includes any fixed rational shift $`c`$ since it is made after dilation. One uses the same representative for all tests, choosing it to the additional required precision. The common-center relation is preserved by this injective affine time change, giving commutation also with the subtraction in $`Q`$. All statements extend by the norm bound from finite combinations of generators.

## 3. Integral translations

At each prime $`p\in S`$ project in the finite coordinate by averaging translations by $`\mathbb Z_p`$. Write $`\Pi_p`$ for the projection, $`\Pi=\prod_{p\in S}\Pi_p`$ and use the same letters with any auxiliary factors. These fix the original count vectors by periodicity. Moreover $`U_p`$ preserves the range of $`\Pi`$, since multiplication by $`p`$ maps $`\mathbb Z_p`$ into itself and is a unit at other primes. Hence

```math
\Pi U_{1/p}(1-\Pi)=0.
```

Also $`(1-\Pi)U_{1/p}\Pi`$ has range in the kernel of $`\Pi_p`$ and the range of $`\Pi_{p'}`$ for all other $`p'\in S`$. These ranges are mutually orthogonal as $`p`$ varies.

For the column operator $`A`$ of the theorem, now interpreted as an operator to the space with the additional coefficient and $`u`$ variables, it follows that

```math
\|\Pi A-A\Pi\|\le1. \tag{4}
```

For each $`u`$ this is orthogonality and the squared coefficient sum, and then one integrates with a probability measure. This $`u`$ is the real modulation parameter in the theorem and is unrelated to the horizontal variable.

Finally, for $`q=a/b`$ in lowest terms supported on $`S`$, $`\Pi U_q`$ on an original sparse vector with marker factor $`\gamma`$ uses $`\gamma(qz)`$ and the ordinary average of the counts at times

```math
q(\theta-j),\qquad 0\le j<b. \tag{5}
```

Indeed the translated vector needs only the residue of the shift modulo $`b`$, which is uniform by the projection. In (3) the recentering therefore has no effect on this projected term. Its counts are independent of the choice of column once $`z`$ is fixed, in the sense that the same sparse random variables are used in each column test. We require no probabilistic independence of those variables and the horizontal bits.
