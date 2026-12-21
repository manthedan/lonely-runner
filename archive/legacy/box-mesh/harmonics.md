# The twisted integral

[Theorems](README.md) · [Transfer](transfer.md) · [Large values](shells.md)

## 1. Fourier comparison

Use the parameters of [the results](README.md#1-results) and $`\lesssim_*`$ for subpower losses. In this chapter drop primes on $`J_i',m',h'`$. In particular $`h\asymp_* H`$. Write $`e(t)=\exp(2\pi\mathrm i t)`$, and use the Fourier transform with the negative sign. On $`\mathbb T^2`$ set

```math
\begin{aligned}
  F_i(\theta)&=\frac1N\sum_J b_i(J)
    \sum_m\psi_i(m/h)e(m J\cdot\theta),\\
  D_{i,p}(\theta)&=\frac1N\sum_J b_i(J)
    \sum_{p\mid m}\psi_i(m/h)e(m J\cdot\theta),\qquad
    U_{i,p}=F_i-D_{i,p}.
\end{aligned}
```

These $`F_i`$ are unrelated to the numerator weights $`F_{i,v}`$. The vectors $`J\in\mathbb Z^2`$ are nonzero, have subpower content and $`\|J\|_L\lesssim_*1`$. Allow arbitrary $`|b_i(J)|\lesssim_*1`$. The smooth tests have subpower bounds for every fixed derivative and support on $`|u|\asymp_*1`$. In particular they may depend on the group being tested. Set $`\mu_h=h/N`$, $`K=(s_2,-s_1)`$, $`T_0=K/(hL)`$ componentwise, and use integers $`0<|k|\lesssim_*1`$. For primes in $`[H^\delta,H^{1-\delta}]`$ write $`w_p=(\log p)/\log H`$ and $`c_H=\sum_p w_p/p`$.

**Lemma 2.** With a uniform power error $`O(H^{-\rho})`$ for some $`\rho>0`$ depending on $`\epsilon,\delta`$, the integral

```math
\frac{1}{\mu_h}\sum_p w_p\int_{\mathbb T^2}
e(-kK\cdot\theta)D_{1,p}(\theta) U_{2,p}(\theta) U_{3,p}(\theta)\,d\theta \tag{9}
```

equals

```math
\frac{c_H}{N^3}
\sum_{\operatorname{rank}(J_1,J_2,J_3)=2}
  \left(\prod_i b_i(J_i)\right)
D_0\,1_{\{kK\in\Lambda\}}\, f(kT_0), \tag{10}
```

where $`\Lambda=\sum_i\mathbb Z J_i`$, $`D_0=[\mathbb Z^2:\Lambda]`$, and $`f`$ is the density of the pushforward of $`\prod_i\psi_i(u_i)\,du`$ by the map $`u\mapsto\sum_i u_i J_i/L`$.

The meaning of uniformity is that one exponent works along any sequence satisfying the subpower bounds. Orthogonality in (9) implements [the integer equation](transfer.md#5-dividing-the-labels) with the prime test and the prefactor $`1/(N^2h)`$.

## 2. The region of small values

Fix $`\kappa>0`$ sufficiently small in terms of $`\delta,\epsilon`$. Split off the arcs

```math
\theta=a/q+\Delta/(hL),\quad (a_1,a_2,q)=1,\quad
q\langle\Delta\rangle\le Y=H^{1-\kappa},\qquad
\langle\Delta\rangle=(1+|\Delta|^2)^{1/2}. \tag{11}
```

Use a smooth cutoff depending on $`q\langle\Delta\rangle/Y`$, one up to $`1/2`$ and zero from 1 on. The arcs are disjoint since $`Y^2/(h\min L_i)`$ saves a power, by the separation of distinct reduced rational vectors in at least one coordinate. On the support of the complementary cutoff we have

```math
|F_i|,\ |D_{i,p}|\lesssim_* H^{2\kappa}. \tag{12}
```

Here are details for the second sum, with $`p=1`$ giving the first. Write $`m=p l`$ and use Poisson summation in $`l`$. Bound the transformed test by a subpower times a fixed nonnegative envelope $`(1+y^2)^{-A}`$ at $`y=(h/p)(n-pJ\cdot\theta)`$, summed over $`n`$ with prefactor $`h/p`$. We can take $`A`$ arbitrarily large and fixed. Enlarge the sum over $`J`$ to a smooth nonnegative majorant of the entire scaled box, paying subpower factors. Fourier expansion of the periodized envelope, followed by Poisson summation in both integer coordinates, therefore bounds the result by a subpower times the number of integers

```math
|r|\le h H^\nu,\qquad
\|r\theta_j\|\le H^\nu/L_j\quad (j=1,2),
```

up to a negligible error, for any sufficiently small fixed $`\nu>0`$. Indeed the Fourier frequencies in $`J\cdot\theta`$ are $`r`$ divisible by $`p`$, and their coefficients before the box sum are $`O_B((1+|r|/h)^{-B})`$ for every fixed $`B`$. The smooth box gives the same decay in $`L_j\|r\theta_j\|`$ times a subpower, after division by $`N`$.

By cross multiplication all nonzero $`r`$ here must give the same rational vector since $`h H^{2\nu}=o(\min L_i)`$. Writing it as $`a/q`$ in (11) without the upper bound on $`q\langle\Delta\rangle`$, the possible $`r`$ are multiples of $`q`$ of magnitude $`O(h H^\nu/\langle\Delta\rangle)`$. This proves (12) when $`\nu<\kappa/4`$.

## 3. Two residual factors on the lifts

On one dyadic prime band $`P\le p<2P`$ in (6), use $`u=p\theta`$ and define

```math
d_p(u)=D_{1,p}(\theta),\qquad
E_{i,p}(u)=\mathbb E_{a\bmod p}
\min\left(1,|U_{i,p}((u+a)/p)|^2\right)
  \qquad (i=2,3)
```

with $`a`$ uniform on pairs of residues. There is $`c>0`$ depending only on $`\epsilon`$ such that

```math
\int\sup_p|d_p|^2\lesssim_* \mu_h/P,\qquad
\int\Big(\sum_p E_{i,p}\Big)^2\lesssim_* \mu_h P^{1-c}. \tag{13}
```

For the first estimate extend $`p/P`$ in $`\psi_1((p/P)lP/h)`$ to a real parameter in $`[1,2]`$. The extended sum and its first parameter derivative have square integrals $`\lesssim_*\mu_h/P`$ by Parseval. Indeed there are $`\lesssim_*Nh/P`$ terms with coefficients $`\lesssim_*1/N`$ and each nonzero frequency $`lJ`$ has subpower multiplicity by divisors. Apply the fundamental theorem of calculus and Cauchy.

The second estimate uses the [bound on lifts](../lift-radial/lifts.md). We detail its application here since truncation on the exceptional shapes is important. Separate the subpower many contents $`b`$ of $`J`$, replacing $`J`$ by $`J/b`$ and $`u`$ by $`bu`$. This permutes the lifts up to an integer translation since $`p\nmid b`$. The torus map preserves Haar probability. Split the multiplier tests by sign and into smooth dyadic bands, changing the sign of the primitive vector for negative multipliers. Each resulting positive multiplier scale $`M`$ satisfies $`M\asymp_* H`$, with derivative bounds on its rescaled test of size $`H^{o(1)}`$. We may sum the estimates with subpower loss because for $`J_0`$ summands,

```math
\min(1,|\textstyle\sum z_j|^2)
  \le J_0\sum_j\min(1,|z_j|^2).
```

For a single band with primitive indices, enlarge the two sides by a common subpower to contain all indices. Its volume $`N'`$ satisfies $`N'\asymp_*N`$, with $`N'/N`$ absorbed into the coefficients. In the notation of [the band proof](../lift-radial/bands.md#2-reduction-to-a-bound-for-the-lifts), $`U_{i,p}((u+a)/p)=S((u+a)/p)-d_p`$ for this sum. Our $`E_{i,p}`$ has all three bounds used for (7) there.

* Its integral is $`\lesssim_*\mu_h`$ by Parseval, and it is at most one even on the smallest dual shapes.
* It is bounded by the lift average of $`\min(|S-d_p|,|S-d_p|^2)`$. The identity (9) of [the lattice argument](../lift-radial/lifts.md#1-coordinates-and-congruences) applies to this very difference. Thus the estimate (10) there holds with subpower losses. The estimates use boundedness and decay of the rescaled smooth test and its derivatives with at most subpower losses here. They require no smallness of an individual Fourier transform.
* Indeed $`P\le M`$ for large $`H`$ and $`W=N'P/M\ge P^{2+110\kappa_0}`$, $`\min L_i\ge P^{110\kappa_0}`$ for a sufficiently small $`\kappa_0>0`$ depending only on $`\epsilon`$. These are the two numerical hypotheses of that argument. Its [four shape ranges](../lift-radial/lifts.md#3-exceptional-shapes) now give (13). Subpower factors are harmless also to base $`P`$, since $`P\gg H^\delta`$.

On the support of the complementary cutoff in §2, the product $`|U_{2,p}U_{3,p}|`$ is at most

```math
\lesssim_* H^{4\kappa}
\sum_{i=2,3}\min(1,|U_{i,p}|^2)
```

by (12). Use positivity to drop the cutoff in this bound and condition separately for each prime on $`u=p\theta`$. Thus the contribution of this band to (9) is

```math
\lesssim_*\frac{H^{4\kappa}}{\mu_h}\int
  \sup_p |d_p|\sum_{p,\ i=2,3}E_{i,p}
  \lesssim_* H^{4\kappa}P^{-c/2}
```

by (13). Take $`0<\kappa<c\delta/20`$. Summing dyadic bands gives a power saving. We continue on [the arcs (11)](shells.md).
