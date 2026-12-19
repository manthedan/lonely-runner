# Transfer to the winning intervals

[Main results and proof index](README.md)

We use the notation and choices of [the capped lower bound](cap.md). Here the original labels are $`v_i`$ and the ordered triple is admissible in the sense of that chapter. Its weight is $`\Omega`$, counting ordinary window primes in the three determinant positions with the stated normalizations. We prove the upper bound

```math
\mathbb E\sum_{\substack{\text{ordered triples of winners}\\
\text{admissible labels}}}\Omega
  \le M^3+o(1). \tag{1}
```

This contradicts (4) of that chapter.

## 1. A divisibility majorant

For a speed $`v\in V`$ and numerator $`m\in\mathbb Z`$, the mark that this speed wins at $`m/v`$ is a function $`p_v((v,m))`$ on divisors of $`v`$. Indeed a slower label $`w`$ has this center exactly when $`v/(v,w)\mid m`$. In particular the set of divisors on which $`p_v`$ is one is closed under taking divisors, and $`p_v(1)=1`$.

Write $`L=L_P`$ and $`Z=Z_P`$ of the preceding chapter. Put $`b_v=\mu_{\mathrm{ar}}*p_v`$ by divisor convolution, with $`\mu_{\mathrm{ar}}`$ the Möbius function. Use

```math
A_v(m)=\left(\sum_{\substack{d\mid(v,m)\\d\le L^{12}}}b_v(d)
\right)^2
  =\sum_{\substack{a\mid(v,m)\\a\le L^{24}}}c_v(a).
```

At winners every term other than $`d=1`$ vanishes by closure under taking divisors. At nonwinners this square is nonnegative. Thus $`A_v`$ majorizes the winning mark, and agrees with it whenever $`(v,m)\le L^{12}`$.
Since $`\sum_d |b_v(d)|\ll L^2`$, we have

```math
\sum_a |c_v(a)|\ll L^4,\qquad
\sum_a \frac{c_v(a)}a
  = \mathbb E_{m\bmod v} p_v((v,m))+O(L^{-7}), \tag{2}
```

using a union bound $`O(L/L^{12})`$ for the exceptional gcds.

Fix a nonnegative smooth function $`\chi`$ of fixed compact support majorizing the indicator of $`[-1,1]`$. An upper bound for the left side of (1) is

```math
\sum_{\mathbf v\ {\mathrm{admissible}}}\int_0^1
\sum_{\substack{\mathbf m\in\mathbb Z^3\\
m_i/v_i\ {\mathrm{pairwise\ distinct}}}}
\Omega\prod_i A_{v_i}(m_i)\chi(N(v_i t-m_i))\,dt. \tag{3}
```

Distinctness on the real line and modulo one agree for the hits in this expression once $`N`$ is large.

Expand the three $`A_{v_i}`$. For a fixed tuple of divisors $`a_i`$ replace the speeds by $`v'_i=v_i/a_i`$ and write $`m_i=a_i n_i`$. Then the test in position $`i`$ becomes $`\chi(a_i N(v'_i t-n_i))`$. Centers are unchanged. Write $`g'=(v'_1,v'_2,v'_3)`$, $`w_i=v'_i/g'`$. The new determinant at position $`i`$ is the old one times

```math
\frac{g}{g' a_j a_k}
  \qquad(\{i,j,k\}=\{1,2,3\}).
```

Since $`g'\mid g`$ and $`g/g'\mid\operatorname{lcm}(a_1,a_2,a_3)`$, this ratio is a unit at every window prime. In particular $`\Omega`$ is unchanged. No new choice of prime window is made.

## 2. The modified scales

For fixed $`g,g',B_i,a_i`$ put

```math
h'_i=\frac{B_i}{g'a_i},\qquad H'=\max_i h'_i,
  \qquad x_i=w_i/(NH').
```

The labels $`w_i`$ lie in $`(Nh'_i/2,Nh'_i]`$. Order by the modified $`h'_i`$ for applying the estimates, retaining all assigned data under this permutation. Thus after ordering $`x_1\ge1/2`$. The energy in a role is at most $`N^3P^{-\kappa}`$ since the map to original labels is multiplication by the fixed integer $`a_i g'`$. Each role has size at most $`N\mu`$, $`\mu=\mu_g`$ from (3) of Cap. This uses $`g\mid v_i`$ even after the change, and $`\sum_g\mu_g\ll L`$.

Use the following two ranges.

* If $`H<P^{.995}`$ there are no prime tests. We can use the estimates of [Four thirds §3](../four-thirds/README.md#3-assembly-of-the-moment) at multiplier scale $`H'`$ with height parameter $`P'=H'P^{.0003}`$. Indeed $`P^{\kappa/9}\le H'\le P^{.995+o(1)}`$, $`h'_i\ge P^{-.0001-o(1)}>H'/P'`$ by Cap (3), and $`N\ge (P')^{3+.005}`$ for our small $`\Delta`$. The energy and size requirements hold, for instance with $`\kappa/10`$ in place of $`\kappa`$. The proof there on a single dyadic piece uses only these hypotheses, divisor bounds and prime separation of the supports. In particular it gives a power-saving error relative to $`\mu`$ for the continuum approximation.
* For $`H\ge P^{.995}`$ use $`P'=P L^{100}`$. Then $`(P')^{.99}\le H'\le P'`$, $`N\ge(P')^{3-2\Delta}`$, $`N\le(P')^4`$ and $`h'_i\ge H'/P'`$ since the ratio of modified endpoint heights is at most $`P L^{24}`$. Use the original range of [Decomposition](decomposition.md) with $`P',H',h'_i`$, decreasing the energy exponent as above. Split each ordinary window into dyadic prime bands. A prime omitted through the mass cutoff is one of $`O(D^{1/2} L)`$ omissions on a band of size $`D`$, as required. Every active prime satisfies the required bound on multiples in each role since $`w_i`$ divides its original label and that map is injective. The product can be summed over all choices of bands, with only logarithmic losses. The reciprocal masses and the normalizing factors refer throughout to the **whole** windows.

In this second range, a short position $`i`$ has fixed original opposite gcd $`e`$ after the refinements below. Recompute its opposite gcd

```math
D=(w_j,w_k).
```

Then $`g'D\mid e`$ and $`e/(g'D)\mid\operatorname{lcm}(a_j,a_k)`$. In particular the dyadic ratio $`\max(h'_j,h'_k)/D`$ differs from $`\max(B_j,B_k)/e`$ by at most $`L^{O(1)}`$ in either direction. The latter ratio lies between $`P^{\kappa/8}`$ and $`P^{.01}`$, ensuring the conditions of [Short](short.md) and [Central](central.md), with $`\rho=\kappa/20`$. In the Fourier formula impose $`D\mid A_i`$ on the new coefficient. This is exact since the modified triple is primitive. For an ordinary position, the same comparison of ratios shows

```math
\max(h'_j,h'_k)/(w_j,w_k)<(H')^{.005}
  \quad\Longrightarrow\quad
\max(B_j,B_k)/(v_j,v_k)\le P^{.01}. \tag{4}
```

When using Alignment and Diagonal, keep the original heavy and light designations. We spell out why these work. In the original order $`w_i`$ is the old divided label times the fixed fraction $`(g/g')/a_i`$, of numerator and denominator at most $`L^{O(1)}`$. A light role still has height above $`(H')^{.24}`$, and for any divisor $`k`$ within a factor $`(H')^{\delta_0/2}`$ of $`h'_i`$ the normalized count of multiples is less than $`(H')^{-\delta_0/2}`$. Indeed in the old coordinates these were multiples of $`k/(k,g/g')`$, to which the light condition applied. Every heavy role of modified height above $`(H')^{.26}`$ is covered by at most $`(H')^{2\delta_0}`$ sets of multiples of divisors within a factor $`(H')^{2\delta_0}`$ of $`h'_i`$, by replacing each old $`Y`$ with $`Y/(Y,a_i)`$.

These weaker properties suffice directly in [Alignment §§2–7](alignment.md#2-the-threshold-conclusions). The light tests use the mass condition only on the short part and in (8) there, with exponent errors below $`\delta_0/2`$. The heavy calculation (10) there now uses $`2\delta_0`$ in both places. Its conclusion on the label missing part of $`K`$ holds with $`20\delta_0`$, and all three heights in the final contradiction exceed $`(H')^{.26}`$. The shared divisor still has positive exponent. All tolerances in Cap are chosen sufficiently small for these changes.

## 3. Linear restrictions

Fix the original ranges and $`g`$, the assignment of classes and short position if present, all the $`a_i`$, and $`g'`$. We describe how to apply separated Fourier estimates while keeping these data exact.

* A short position, if present, is treated separately for each frequent $`e`$ satisfying its prescribed inequalities. Choose the possible $`D`$ from §2 separately. For every ordinary position exclude all frequent opposite gcds with $`\max(B_j,B_k)/e\le P^{.01}`$. This exclusion is the complement of a disjoint sum of exact pair gcd tests, so expand the product of these complements.
* Require every specified gcd exactly, in both original and modified coordinates. Require the obvious individual divisibilities and enforce no common prime in the remaining quotients. For three labels use the independent bit construction at each prime of [Speed energy §3](../speed-energy/README.md#3-separation-and-the-main-term). For two labels choose one of $`(1,0),(0,1)`$ uniformly, multiplying the selected bit by two when the prime divides a label's quotient. These constructions give the exact required indicator on average, with every realized product supported on pairs or triples satisfying the corresponding condition. Use independent bits at different tests and primes. The finite cutoff $`P^{110}`$ already exceeds all labels. The products have subpower size since only boundedly many gcd conditions are imposed and each label has $`o(\log P)`$ distinct prime divisors.
* Every other restriction at fixed data is on individual labels. Each role is therefore separated for every bit choice. The signs from the $`c_v(a)`$ may be included by linearity, or split into their two signs. For each $`g`$ there are at most $`P^{o(1)}`$ choices of data and expansion terms. This uses the bounds on $`a_i`$ and $`g/g'`$, the $`O(LZ)`$ frequent gcds and the possible divisors $`e/(g'D)`$. Thus power errors relative to $`\mu`$ sum to $`o(1)`$, even with any fixed power of $`L`$ or $`Z`$ in addition.

The order of these operations matters. Use the analytic estimates for the power errors on each separated term. Restore the exact label restrictions by averaging the bits and undoing the finite expansions **before** charging any exceptional triples in Central (6). This is permissible because the remaining four integrals of Central (4) are sums over individual label triples with the same prescription for every expansion term at the fixed data. They involve only the original $`B,Z`$ tests or the corresponding averaged signed tests. No short-part selections involving masses survive in them. We give the details of this analytic step next.

## 4. From multiplier sums to a continuous plane

Keep the notation $`A_i`$ for the new coefficients, and consider a tensor test

```math
\prod_i f_i(w_i)\psi_i(A_i/H')
```

with the separated weights above, also allowing individual label factors. The smooth tests have fixed compact support, possibly at zero. In the determinant formula sum over nonzero coefficients with $`\sum w_i A_i=0`$, at prefactor $`1/(N^2 H')`$, and include the prescribed divisor or normalized window counts. Split into signs and dyadic scales $`1/Q_i`$ through $`Q_i\asymp H'`$ as in [Speed energy §3](../speed-energy/README.md#3-separation-and-the-main-term). After rescaling, all tests have support at fixed positive distance from zero. One can take $`1\le Q_i\le H'`$ with a modified final smooth cutoff.

The discrete sum on a piece equals $`NH'^2`$ times the circle integral of the product of three $`B`$ factors. The equation itself lets us restrict to the supports allowed in Central (1). In the smaller range of §2 use the indicated Four thirds estimate. In the larger range the following reductions leave only the expressions in (4) of Central and a relative power error.

* With one short slot use [Short (2)](short.md).
* With all slots ordinary and heavy use [Mixed (2)](mixed.md) and [Alignment (11)](alignment.md#7-three-heavy-roles). Expand $`B=R+Z`$, discarding the product of three residuals and the three terms with one center. Rewrite the remainder as the sum over central pairs minus twice the all-central term.
* With all slots ordinary and at least one light, subtract the averaged signed product of [Diagonal](diagonal.md). This changes the integral by a power error by [Common](common.md). Expand both products. The terms with one center have a power saving by Mixed, and the difference of the three-residual terms has one by Diagonal (1). The same four central expressions remain in each product with opposite signs.

The signed center expressions cost just a relative power error by [Central §3](central.md#3-exceptional-prime-coincidences). At this point restore the admissible triples as in §3. Apply the calculation at fixed labels in Central to the unsigned center expressions, retaining their errors. In the four expressions the coefficients sum to $`3-2=1`$. The factors of reciprocal prime sums cancel the window normalizations after summing the prime bands. The power-error estimates of Central use only upper bounds on absolute label weights, the individual support sizes and the prime mass bounds, so including the remaining zero-one tuple restrictions causes no difficulty.

Summing the real integrals on the dyadic pieces by Fourier inversion now gives, per admissible modified label triple,

```math
\frac{\prod_i f_i(w_i)}{N^3|\mathbf x|}
\int_{\mathbf x^\perp}\prod_i\psi_i(y_i)\,d\mathcal H^2(y).
\tag{5}
```

Here all bit weights and expansion signs enforcing the tuple restrictions have been restored to the exact restrictions, with the individual factors left in $`f_i`$.
The omitted strips $`|y_i|\ll1/H'`$ in (5) have area $`O(1/H')`$ in fixed support for $`i\ne1`$, by solving in $`y_1`$. For $`i=1`$ use $`O(\min(1,1/h'_2))`$ by also solving in $`y_2`$. When $`h'_2<P^{\kappa/20}`$ the second role has at most $`O(NP^{-\kappa/5})`$ labels by Cauchy on sums. These losses thus save powers after summation: use the bound $`\mu N`$ for the first role in the latter case.

We specify the cost of the exceptional error in (6) of Central. It only applies for the larger range. On the actual admissible triples any pair in (4) above has gcd with $`\mu_e<1/Z`$, since otherwise it would occupy a short position. The proportion of ordered pairs with this property is $`O(L/Z)`$ by Cap §2. In summing over all choices of ranges and gcds, each original triple belongs to just one actual choice of $`g`$, class data and short position. At fixed $`a_i`$ it also determines $`g',D`$ uniquely when used. Thus for weights and smooth norms bounded by fixed powers of $`L`$, the total exceptional cost is $`O(L^C/Z)=o(1)`$ for some fixed $`C`$, even summing $`L^{O(1)}`$ choices of tests. We used $`\Lambda\ll1`$ and at most logarithmic numbers of bands per variable. The constants in the exceptional estimate need only finitely many smooth norms: in (9) of Central bound the short sums trivially and use two integrations by parts for the decaying continuous factor. The smooth replacement itself has a power error handled separately.

For clarity all fixed derivatives of tensor tests may be bounded by $`L^{O_j(1)}`$ at order $`j`$. The analytic power estimates with uniformly bounded tests imply the same estimates up to a subpower: divide each test by $`L^{A(P)}`$ where $`A(P)\to\infty`$ sufficiently slowly to maintain $`L^{A(P)}=P^{o(1)}`$. Every fixed derivative is then bounded uniformly, including after the dyadic rescaling. Alternatively this follows by applying the estimates to any sequence of tests violating the claim. Retain the original normalization in the elementary bound for the exceptional terms just discussed.

## 5. The geometric kernel

We now apply this to (3). For each choice of $`a_i`$ the [exact determinant identity](../speed-energy/README.md#2-an-exact-triple-identity) gives the coefficient sum just considered with

```math
K(\mathbf x,\mathbf y)=
  \int_{\mathbb R}\prod_i
\chi\left(a_i
  \left(\frac{\mathbf x\times\mathbf y}{|\mathbf x|^2}
  +s\mathbf x\right)_i\right)\,ds \tag{6}
```

as test in place of the tensor, where $`\mathbf y=\mathbf A/H'`$. Indeed the center classes and all weights are constant along the numerator classes at fixed determinant, and the integration in that identity simply uses this smooth function instead of the cube. Multiply by a fixed smooth cutoff in $`\mathbf y`$ equal to one on all relevant support in the plane $`\mathbf x^\perp`$. Since $`x_1\ge1/2`$, the $`s`$ integral then lies in a fixed bounded interval. The kernel on a compact domain is bounded with first derivatives $`O_\chi(L^{24})`$, using the corresponding smooth extension in $`\mathbf x`$.

Approximate (6) by a product-coordinate smooth partition of unity at mesh $`L^{-1100}`$ with sampled values. This uses at most $`L^{O(1)}`$ tensor terms, with uniformly bounded suprema and fixed-order derivatives $`O_j(L^{O_j(1)})`$. The error of the whole approximation is $`O_\chi(L^{-1000})`$ on fixed support. Both the discrete and continuous errors tend to zero after summation. To check the discrete assertion without any prior bound for (3), take a fixed nonnegative compactly supported smooth tensor majorant of one on the support, use absolute mask coefficients and apply §4 to that single majorant. Its continuous contribution over all choices is $`O(L^{12})`$ by (2), since every original triple has a unique selection at given mask divisors and the plane has uniformly bounded area on fixed support after the cutoff. The analytic and exceptional errors are $`o(1)`$. This bounds the discretized cost of the majorant as well. Normalized window counts are nonnegative, so the uniform approximation error suffices.

Thus (5) applies to the geometric kernel itself up to $`o(1)`$ in total. Its plane integral is

```math
\frac1{|\mathbf x|}
\int_{\mathbf x^\perp} K(\mathbf x,\mathbf y)\,d\mathcal H^2(y)
  =\frac{(\int\chi)^3}{a_1a_2a_3}
```

by the Jacobian in the determinant identity. In particular the main term after summing the three divisibility tests is independent of all the intermediate gcds and of the window choices. Crucially the admissibility indicator remained a function only of the original labels.

Using (2), and dropping admissibility only after summing the mask coefficients, we conclude that (3) is at most

```math
\left(\frac{\int\chi}N
  \sum_{v\in V}\mathbb E_{m\bmod v} p_v((v,m))\right)^3+o(1)
  =\left(\frac{\int\chi}{2}M\right)^3+o(1).
```

In the last step, the length at an individual center of speed $`v`$ is $`2/(Nv)`$. Take fixed majorants with integral decreasing to two, after the upper limit in $`P`$. This proves (1).
