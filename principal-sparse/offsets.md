# Free offset columns

[Main results and proof index](README.md)

We complete the proof of [Theorem C](flow.md#2-the-conditional-statement), using the [prime identity (13)](averaging.md#2-a-prime-identity). The static lattice at any level could be correlated with the entire vector of auxiliary indicators. We use the conditional uniformity of its active offset columns instead.

## 1. A Fourier mode

For the fixed incidence and fixed observation level $`m`$, use the choice of coordinates of [Averages §1](averaging.md#1-what-has-to-be-averaged). The test minus its average in the free active columns can be approximated by finite sums of tests using a nonzero Fourier mode in at least one free column. For clarity, work on compact local frame charts, where each torus coordinate is identified with a fixed torus. Trigonometric approximation there is uniform for continuous functions on compact products. Use a partition of unity in the other coordinates. Subtracting the torus average removes the constant term. Uniform integrability of the unmarked counts and compact exhaustion justify this reduction in the original target integral. We prove that each of these tests contributes zero to the limiting marked integral.

Choose one such column $`Y`$ in a static factor of linear lattice $`\Lambda`$, of dimension $`D=d+1`$ in this factor. The target character at time $`pt`$ is

```math
\exp\big(2\pi i\langle\nu',Y'\rangle/m\big),
  \qquad 0\ne\nu'\in(\Lambda')^*,\qquad |\nu'|\le C.
```

The coefficient is bounded and independent of $`Y'`$. The frequency is a fixed dual index on a compact target chart, hence the physical bound. The transformation at $`p\equiv1\bmod m_0`$ is

```math
\Lambda'=J_p(\Lambda+\mathbb Z\widetilde w_p/p),\qquad
Y'=J_pY\bmod m\Lambda',
```

where $`w_p`$ is the extra nonzero vector in $`\Lambda/p\Lambda`$ and $`J_p=\operatorname{diag}(I_d,p)`$ in this factor. This is [the level convention of Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). It applies column by column. Thus the pulled-back frequency $`\nu=J_p^T\nu'`$ on the source torus satisfies

```math
0\ne\nu\in\Lambda^*,\qquad
\langle \nu,\widetilde w_p\rangle=0\bmod p,\qquad
|\nu_{\mathrm{hor}}|\le C,\quad |\nu_{\mathrm{vert}}|\le Cp. \tag{14}
```

The character on the source is evaluated at $`Y/m`$. All other transformed columns are independent of the value of this source column for fixed base data.

## 2. A shared dual frequency

For a block $`Q\le p<2Q`$ put

```math
\mathcal B_Q=\{\nu:|\nu_{\mathrm{hor}}|\le C,\ |\nu_{\mathrm{vert}}|\le2CQ\}.
```

For two different primes $`p,q`$ in the block let $`E_{p,q}`$ be the event that a nonzero $`\nu\in\Lambda^*\cap\mathcal B_Q`$ annihilates both extra lines modulo their respective primes. In the **unconditional** Haar law of the static lattice with its levels,

```math
\Pr(E_{p,q})\ll_C 1/Q. \tag{15}
```

Indeed a fixed nonzero linear form modulo $`p`$ annihilates a uniform line with probability $`(p^{D-1}-1)/(p^D-1)\le1/p`$. Given the real lattice the lines are independent. For a vector primitive at both of these primes the cost is at most $`1/(pq)`$. Bound the exceptions by counting all nonzero vectors in $`p\Lambda^*`$ or $`q\Lambda^*`$ inside the box. By the Siegel mean formula on the dual lattice the total expected cost is at most

```math
|\mathcal B_Q|\left(\frac1{pq}+\frac1{p^D}+\frac1{q^D}\right)
  \ll_C 1/Q
```

since $`D\ge2`$. The same argument works given the old level after averaging its real lattice over Haar measure.

## 3. The block bound

Sum the transformed tests including $`f_N(pt)`$ over this block, allowing a partial block. At each source incidence take absolute values outside the prime sum and drop the original mark. The unmarked limit is justified by the same fixed-level argument as [for the moving terms](averaging.md#3-averaging-over-moving-factors). Let $`\mathcal W_Q`$ be the fixed bounded horizontal position window with $`|z|\le K/Q`$, where $`K`$ bounds target heights. The unmarked primitive incidence mass of this window is $`O(1/Q)`$.

In fact, for an event of the static linear frames at any levels,

```math
\int_{\mathcal W_Q}\mathbf1_E\,dI_{\mathrm{unmarked}}
  \ll Q^{-1}\Pr(E). \tag{16}
```

Here the integral means expectation of the unmarked source count in the window times the indicator. For a moving incidence this is independence of the moving observation and the static frames. For a static incidence drop primitivity and integrate the distinguished active column. Its layer coefficient $`l_0\ne0`$ makes its contribution to the layer shift uniform modulo the linear lattice. The expected lattice sum over the window is then its volume, by translation on the torus. The same holds when the tested free column and the distinguished column belong to the same factor.

By [the conditional Haar law](flow.md#3-the-static-coordinates), conditional on all static linear and inactive data at the needed levels, all the indicators, the moving observations and the other active columns, the source column $`Y`$ is uniform on $`\mathbb R^D/(m\Lambda)`$. No information on this column is used to specify the unmarked incidence. In a static incidence its layer coefficient is zero, and changing its lift cannot change the original residue or primitivity of the point. The target primitivity condition in the prime sum likewise does not involve $`Y`$.

Expand the square of the absolute prime sum and integrate in $`Y`$. A cross term at $`p\ne q`$ vanishes unless the two pulled-back frequencies agree. By (14) this requires $`E_{p,q}`$. Taking the absolute bound for everything else, including the indicators, (15) and (16) give $`O_G(Q^{-2})`$ per ordered pair of different primes. Each diagonal term costs $`O_G(Q^{-1})`$. With at most $`Q`$ terms the integrated square is $`O_G(1)`$. Cauchy–Schwarz and the $`O_G(1/Q)`$ unmarked mass give $`O_G(Q^{-1/2})`$ for the integrated absolute value of the sum.

These bounds are summable over dyadic blocks. By (13), after $`N\to\infty`$ and then prime cutoff tending to infinity, the original integral of the nonzero mode is zero. This proves the free-column averaging used in the preceding chapter.

## 4. Identification of the conditional expectation

For a test $`G`$ as in [Averages §1](averaging.md#1-what-has-to-be-averaged), the two averaging arguments and [the position and residue identity](marginal.md#2-the-marginal-identity) now give

```math
\lim_N I_N(G)
  =\int \bar G(w,\eta,\mathcal D)\,f\,
d\pi(w,\eta)\,d\Pr(\mathcal D,f). \tag{17}
```

Recall that $`I_N`$ includes the multiplier $`f_N`$. The same equality holds without the multiplier on both sides. The right side in (17) is unchanged on replacing $`f`$ by $`\mathbb E[f\mid\mathcal D]`$. Also in the unweighted version one may multiply $`G`$ by any bounded static test and the same multiplier goes through the averaging into $`\bar G`$. First do so for continuous static tests at fixed levels, enlarging the residue level if needed. Bounded measurable tests follow by approximation or the monotone class theorem. In particular (17) says that in the limiting marked incidence measure the multiplier $`f`$ may be replaced by $`\mathbb E[f\mid\mathcal D]`$ against every test of the observed frames and point.

Use the fixed residue and position tests for $`c n\in\mathbb Z`$ and $`|c z|\le1`$ of [Position and residue §1](marginal.md#1-primitive-incidences), whose boundaries are null by unmarked domination. Sum over the primitive decompositions, using the same compact exhaustion there. This yields

```math
\mathbb E[X f\mid\mathcal O]=\mathbb E[f\mid\mathcal D]\,
\mathbb E[X\mid\mathcal O].
```

Finally (9) gives (8), completing Theorem C.
