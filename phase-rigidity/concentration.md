# Short lists and almost constant characters

[Results](README.md) · [Exchange](exchange.md) · [Multiplicity](multiplicity.md)

## 1. The tests

We use [the sampling of products](exchange.md#2-the-two-samples) and repeat the [conditional Parseval argument](../phase-digits/concentration.md#1-a-test-for-the-singular-part) with the multiplicity bound just proved. Write $`\xi>0`$ for an arbitrarily small loss parameter. The size of the real window and the exponents of the products stay fixed throughout the argument.

At targets $`z'`$ use trigonometric polynomials $`f_{z'}`$, chosen measurably with

```math
0\le f_{z'}\le1,\qquad
\int f_{z'}\,dm_{\mathrm{Haar}}\le\xi,\qquad
\int(1-f_{z'})\,d\sigma_{z'}\le\xi. \tag{13}
```

Use singularity and regularity on the compact group, then uniform approximation, with slack before approximation to choose from a countable list. For example one can approximate continuous functions taking values between $`\xi/8`$ and $`1-\xi/8`$, with the integral errors first bounded by $`\xi/2`$.

We may keep only tests having at most $`n`$ nonzero frequencies, each such frequency $`d_q`$ satisfying

```math
w_q=m d_q\in(\Gamma'_q)^*,\qquad
\|w_q\|_{*,X'_q}\le B \tag{14}
```

for fixed sufficiently large $`n,B`$ and a fixed sufficiently large factorial $`m`$. Use uniform absolute continuity in [Exchange §3](exchange.md#3-the-target-measure) to make the loss at most $`\xi`$ for large $`J`$.

Apply the [cuts of Multiplicity](multiplicity.md#1-lattices-at-the-sampled-positions). At the source require that every rational row of dual norm at most $`2B`$ has coordinates bounded by a sufficiently large constant in the chosen basis. This is possible by finite dimensionality at each fixed component and the source bound following (4). All discarded choices together can have upper limiting mass at most $`4\xi`$ in the weighted experiment on $`\zeta`$. Each discard depends on the data and branch alone, hence does not use the tested phase.

## 2. Fourier terms on the digit

Fix the source data and $`i,p`$. Use arbitrary choices of $`b_q`$, one per product. If any products remain, the digit succeeds by (9). Select one nonzero term of each retained test that has such a term. Its character pulls back to the one with row $`d=(q/p)d_q`$ up to a constant of modulus one. By the lattice inclusions in (9), $`m d`$ is integral on $`p\Gamma_0`$. In fact it is integral on each local module $`pK_{\ell,0}`$ by (8). Its real norm in source coordinates is bounded uniformly by the outer cut since its dual norm is at most $`2B`$ by the real scaling in (9).

Thus on representatives the character has the form

```math
g(x)e(k' Y_p(x)/l),\qquad
g(x)=e(d x_\infty)\psi(x_f),\qquad e(t)=e^{2\pi i t}.
```

Here $`\psi`$ is a character modulo $`m`$ in the finite coordinates and $`k'\in\mathbb F_l`$. Indeed for large $`J`$, $`(m,l)=1`$, and the finite character to power $`m`$ factors through the quotient at $`l`$ defined by the digit. The real sign is taken with the positive character convention.

All these $`g`$ belong to a family with a finite net in uniform norm at each fixed accuracy. Also each $`k'`$ occurs boundedly often. For given $`k',\psi`$, the finite character determines $`d`$ modulo $`\Gamma^*`$. The source box leaves boundedly many possibilities, and each such $`d`$ occurs boundedly often by [Multiplicity §3](multiplicity.md#3-a-bound-for-each-pulled-row) applied to $`m d`$.

## 3. Conditional Parseval

For a large fixed number $`D`$ keep the digit values with

```math
\sigma_z\{x:Y_p(x)=y\}\ge M_i/(D l).
```

Write $`\rho`$ for the restriction to all other values, or for $`\sigma_z`$ on failure of the rule. In particular $`\rho`$ does not depend on the substituted product. For any function $`g_0`$ of modulus at most one and successful digit rule,

```math
\sum_{k'\in\mathbb F_l}
  \left|\int g_0(x)e(k'Y_p(x)/l)\,d\rho(x)\right|^2
  = l\sum_y\left|\int_{Y_p=y} g_0\,d\rho\right|^2\le M_i/D. \tag{15}
```

Apply this to each member of a net of accuracy $`\tau`$ from §2. Cauchy and bounded multiplicity give the bound $`\tau+C(\tau)/\sqrt D`$ for the average absolute integral against $`\rho`$ of the chosen terms over all $`M_i`$ products, using zero terms for omitted choices. We used that the polynomial coefficients are bounded by one. The assertion is automatic when no choices remain.

For each retained choice the pulled test has integral at least $`\rho(1)-\xi`$ against $`\rho`$ by conditional transport and (13). Its constant term costs at most $`\xi`$. Thus, writing $`\theta`$ for the fraction discarded,

```math
\rho(1)\le \theta\,\sigma_z(1)+2\xi+
  n(\tau+C(\tau)/\sqrt D).
```

Indeed the discarded fraction costs at most $`\theta\rho(1)`$. Average over the fresh residues and integrate against the source with weight (4) of Exchange, now using $`d\nu(z)`$ alone. That measure has bounded total, and the integral of the first term on the right has upper limit at most $`4\xi`$ by construction. First take $`\xi`$ small, then $`\tau`$ small with $`n`$ fixed, and finally $`D`$ large. This makes the integrated loss as small as desired.

By (5) the list size is

```math
\le D l/M_i\ll D i/H^{k-1}
  \ll D\log p/(\log\log p)^{k-1}.
```

Take $`k-1\ge A`$. For arbitrary large $`T`$ take $`J=\lfloor\log_2 T\rfloor`$. Sampling uniformly among agreements up to $`T`$ can be replaced by mass $`1/H`$ per agreement with vanishing error by the [agreement count comparison](../phase-digits/README.md#2-proof). The indices below $`J^\delta`$ have mass $`O(\delta)+o(1)`$ by the Haar bound and Mertens' theorem. A possible final partial block costs $`o(1)`$. On the other blocks the masses are comparable to the weights used above. Choose $`\delta`$ small before the preceding argument. This proves Theorem 1.

## 4. Simultaneous approximation

For Theorem 2, use Theorem 1 with $`A+1`$ in place of $`A`$. The prime selection depends only on the data. By Markov's inequality the list can be required to capture $`\bar\sigma_z`$ mass at least $`1-\eta/8`$ off a loss of arbitrarily small upper limit. Denote its size by $`n_*`$.

For each $`h\in\mathbb F_l`$ take the rational row $`w_h`$ with entries in $`[0,1)`$ of denominator dividing $`l`$ whose finite character on $`K^r`$ is $`e(h Y_p/l)`$. These are unique by finite duality, as the form $`\gamma_p`$ is linear modulo $`l`$ in the chosen basis. The rows are distinct since the form is nonzero. Make the $`l`$ vectors in the unit box of dimension $`r+n_*`$ consisting of

```math
w_h,\qquad
\{h y/l\}\quad(y\text{ in the list}).
```

Partition each coordinate into $`B_0`$ equal intervals, taking $`B_0`$ so large that $`1/B_0<\eta`$ and $`2\pi(r+1)/B_0\le\eta/2`$. Some cell contains at least $`l B_0^{-r-n_*}`$ of the vectors. Subtract one of the corresponding rows from the others. The differences have real sup norm at most $`1/B_0`$ and denominator exactly $`l`$, with distinct classes modulo the integer lattice. For each such difference $`w`$, on all representatives with digit in the list we have

```math
|\chi_w(x)-1|\le2\pi(r+1)/B_0.
```

Since it is at most two on the remaining representatives, (2) follows.

For sufficiently large $`l`$,

```math
l B_0^{-r-n_*}-1
  \ge l\exp\big(-\log l/(\log\log l)^A\big)
```

because $`n_*\ll\log p/(\log\log p)^{A+1}`$ and $`l\in[p/2,2p]`$. The chosen prime tends to infinity in probability and the allowed loss was arbitrary, proving Theorem 2.

Finally take $`\eta`$ tending to zero and require the prime to exceed any fixed threshold. For almost every datum under $`(1-\alpha_z)\,d\nu(z)`$ such successes exist at unbounded primes, by the probability conclusion and a countable intersection over tolerances and thresholds. This proves the supremum statement by (1), also immediate where $`\alpha_z=1`$. For a unit character with integral of modulus $`1-\eta'`$, multiplying it by a unit scalar to make the integral nonnegative gives squared distance $`2\eta'`$ from one. This gives the $`L^2`$ conclusion.
