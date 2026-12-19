# Two translated progressions with the same step as a grid

[Main results and proof index](README.md)

Here we estimate the main trilinear integral when two lists can lie on translates of the third grid. The needed saving is for the absolute value of a **signed integral**. The proof averages first over the translations $`j/a`$ preserving the scalar angle $`a\theta`$, where a is the common step. This imposes an exact congruence on two multipliers. The same average gives a square bound for the low Fourier values.

## 1. Setting

Use the main range of [Trilinear](../near-linear-pairs/trilinear.md#1-setup), the notation of [Local](../filtered-winners/filter-local.md#1-statement) and the filter [Filter (10)](../filtered-winners/filter-transfer.md#4-the-filtered-tensor-estimate). Take $`H^{3-o(1)}\le N\le H^{C_*}`$, $`C_*>4`$, and write $`\mathcal I=NH^2\int_{\mathbb T}`$. The heights $`h_i`$ are those of the label bands $`(Nh_i/2,Nh_i]`$, and $`H=\max_i h_i`$. The two largest values among $`h_i/Q_i`$ are comparable as required by Filter. Use the common arcs, independent phase signs in each role, ordinary prime windows in all three roles and uniformly subpower coefficient bounds. Require the support triples of labels to be primitive, meaning that their common gcd is one.

The third role has labels $`v=a n`$, $`1\le n\le N H^{o(1)}`$, $`h_3/a=H^{o(1)}`$, on an integral grid of step a. The first two roles are ordinary with fixed grid exclusion exponent $`\kappa>0`$, but now the lists themselves have the form

```math
v=x_i+a n,\qquad |n|\le N H^{o(1)}
  \qquad(i=1,2). \tag{1}
```

Here $`x_i`$ is one of the labels of its role. Assume for some fixed $`0<\rho<.01`$ that

```math
b_1x_1+b_2x_2+b_3 a\ne0
  \quad\text{if}\quad 0<|b_1|,|b_2|\le H^\rho,\quad
|b_3|\le N H^\rho \tag{2}
```

for integers $`b_1,b_2,b_3`$. Our notation $`0<|b_1|,|b_2|`$ requires both nonzero.

**Proposition.** For some fixed $`c>0`$,

```math
\big|\mathcal I(\mathcal T(R_1,R_2,B_3))\big|
  \ll H^{-c}. \tag{3}
```

Here $`R_i`$ are the residual vectors, $`B_3`$ the full grid vector and $`\mathcal T`$ the filter. Take the first two prime ranges sufficiently small after the fixed data, and then the third range sufficiently small after these. As in Trilinear use disjoint prime ranges with exponents in compact subintervals of the allowed positive exponents. A common strip exponent can be taken sufficiently small afterwards. All subpower requirements in (1) and in the third grid data can be relaxed to sufficiently small fixed positive powers with a uniform saving once these parameters are chosen.

The other terms of Filter (11) with at most one center are $`\mathcal T(Z_i,R_j,R_3)`$ for $`i,j\in\{1,2\}`$ distinct. They save a power by [Trilinear §7](../near-linear-pairs/trilinear.md#7-a-weaker-separation-hypothesis) without any translate gap. More precisely use its first and third weighted-square bounds at an ordinary center and Cauchy, taking the grid losses sufficiently small. Terms with at least two centers are treated separately in [Exterior](exterior.md).

## 2. Grid centers outside the endpoint range

Write $`r_i=\|R_i\|_2`$ and $`z_i=\sum_E |Z_{i,E}|`$ as in Trilinear. For each fixed $`\alpha_0>0`$ sufficiently small, the integral

```math
\mathcal I\left(\mathbf1_{\max(r_1,r_2)>H^{-1+\alpha_0}}
|\mathcal T(R_1,R_2,Z_3)|\right)
```

saves a fixed power of H for sufficiently small first and second prime exponents. This follows from [Central-grid, item 3](../near-linear-grid/central-grid.md#1-setup-and-conclusions). We give the checks.

* Each ordinary role is in a centered box with steps $`(x_i,a)`$ and lengths $`(1,\lceil N H^{o(1)}\rceil)`$, choosing the subpower enlargement to bound (1). The two boxes cannot be compatible at distortion $`H^{\rho/10}`$. Indeed the short column of the transfer of the second box to the first gives $`x_2=u x_1+v a`$ with common denominator at most $`H^{\rho/10}`$ and $`|u|\le H^{\rho/10}`$, $`|v|\le N H^{\rho/10+o(1)}`$. Its coefficient u cannot vanish, since in that case the short output coordinate of the long input column would be nonzero, of absolute value at least $`H^{-\rho/10}`$, which violates its bound $`H^{\rho/10}/N`$. Clearing denominators contradicts (2). Central-grid thus applies at a fixed tolerance to base N below $`\rho/(20C_*)`$.

* The additional prime test in the third role preserves the envelopes of Central-grid §§1–2, which sum over all $`s\ll H`$. The only later bound on a specific grid center coefficient in its §4 uses $`d=q/(q,a)`$ on a common arc at the reduced fraction $`c/q`$. It remains

```math
|Z_{3,E}|\lesssim\frac1{Q_3\operatorname{lcm}(E,d)}. \tag{4}
```

Indeed for each prime $`\pi`$ count the multiples of $`d/(d,[E,\pi])`$ among the n, with multiplier density $`\lesssim1/[E,\pi]`$, using brackets for least common multiple. The resulting cost is bounded up to subpowers by $`1/(Q_3\operatorname{lcm}(E,d,\pi))`$. Summing over $`\pi\mid Ed`$ costs at most a subpower by divisor counting and all other primes by the reciprocal sum. Thus §4 and the remaining projection and packing arguments there apply.
* Even without the restriction on $`\max(r_1,r_2)`$ the same integral has a power saving for $`Q_3\ge H^b`$ at any fixed $`b>0`$. Indeed equality in [Central-grid §2](../near-linear-grid/central-grid.md#2-weighted-squares-at-equality) requires $`\lim\log_H Q_3=0`$. More generally that argument implies, without a restriction on $`Q_3`$, that an unsaved integral with grid center requires $`N H^{-o(1)}`$ ordinary labels in each role in the limiting exponent comparison.

In all these applications use the limiting choices of Central-grid §1, in particular successively small smoothing and strip exponents. When the ordinary strip also tends to zero use [Trilinear §6](../near-linear-pairs/trilinear.md#6-order-of-choices). At each fixed width the high real band at conductor one admits arbitrary power errors. The weighted-square equalities persist in the limit with the same positive margins.

## 3. Selecting scalar intervals

Put $`\lambda=\rho/20`$ and take $`\chi>0`$ sufficiently small. Precisely, let $`\delta_*`$ be the exponent of [Paired peaks §1](../paired-peaks/README.md#1-event-theorem) at parameter $`\lambda/(10C_*)`$, and choose

```math
0<\chi<\min(\lambda,\kappa,\delta_*)/10^4,\qquad
\nu=\chi/10^5,\qquad \alpha_0=\nu/100.
```

Use §2 at this $`\alpha_0`$, and take the scalar small-value threshold exponent $`\nu_0=\nu/100`$ of [the grid estimate](../scalar-grid/README.md#1-statement) for the third role.

We argue by contradiction. First choose the ordinary prime ranges so the estimates of §2 apply. If (3) fails for arbitrarily small grid prime ranges, take the successive limits of the strip widths tending to zero and the grid prime exponents tending to zero, after the limit in H at each fixed choice. A failure for arbitrarily small fixed progression length exponents also permits them to tend to zero **before** these latter limits. We may assume in the comparisons that follow that there is no power saving, i.e. an integral of magnitude $`H^{-o(1)}`$ on a diagonal sequence, with all fixed-parameter powers still available before those parameters vary. In particular [the scalar bound (3)](../scalar-grid/README.md#1-statement) gives

```math
\sup_E |R_{3,E}|\lesssim H^{-1},\qquad
\mathcal I(\|R_3\|_2^3)\lesssim1
```

in these limits. We will use its small-value saving already at fixed grid data, before any decrease of the prime ranges. Here and below $`\lesssim`$ absorbs subpowers in the indicated limits.

Both ordinary supports have $`N H^{-o(1)}`$ labels. Indeed for a contribution of the grid center this follows from §2. For the three-residual term use the pointwise bound by
$`H^{o(1)}r_1r_2\sup_E|R_{3,E}|`$ and

```math
\mathcal I(r_i^2+z_i^2)\lesssim H |W_i|/N
  \qquad(i=1,2).
```

Here $`W_i`$ is the ordinary support. The inequality is [Local (4)–(5)](../filtered-winners/filter-local.md#2-envelopes-and-the-level-to-exclude) keeping $`\sum_q b_q\lesssim |W_i|/N`$ and the support size in Parseval. In particular $`h_i\gtrsim a`$ by counting the possible indices in the band.

Use the variable $`s=a\theta\bmod1`$ for the grid. Take a smooth nonnegative partition of unity $`\varphi_I(s)`$ on a regular mesh as in [Squares](squares.md#1-the-estimate), with supports I, derivatives of order j bounded by $`O_j((NH)^j)`$. At each common arc $`c/q`$ let $`d=q/(q,a)`$. If $`\eta`$ is the strip exponent in the grid role then

```math
z_3\lesssim1/(d Q_3),\qquad
z_3>0\Longrightarrow
\|ds\|\lesssim d Q_3 H^\eta/(NH). \tag{5}
```

These are [Trilinear (2)](../near-linear-pairs/trilinear.md#2-basic-estimates).

Discard the mesh terms whose support contains some s with

```math
\|ds\|\le d Q_3 H^{\nu/4}/(NH),
  \qquad 1\le d\le H^{1-\nu}/Q_3.
```

Their union in $`\theta`$ has measure $`\lesssim H^{1-7\nu/4}/N`$, by adding $`O(d/(NH))`$ in the inequality and summing in d. Here s is uniform under the map $`\theta\mapsto a\theta`$. Replacing $`B_3`$ by $`R_3`$ on these terms costs only a negligible contribution of $`Z_3`$. Indeed use §2 on $`\max r_i>H^{-1+\alpha_0}`$ and on the rest bound the integral by

```math
H^{-2+2\alpha_0+o(1)}
H^{(3-7\nu/4)/2}\mathcal I(z_3^2)^{1/2}
  \lesssim H^{2\alpha_0-7\nu/8}.
```

The residual term here is itself negligible by $`r_1r_2\sup_E|R_{3,E}|`$ and Hölder on the ordinary cubics $`\mathcal I(r_i^3)\lesssim1`$ from [Residual](../near-linear-grid/residual.md#1-conclusion).

Among the other intervals mark the ones meeting either test below.

1. Some scalar test in [the grid estimate §1](../scalar-grid/README.md#1-statement) at exponent $`\nu_0`$ reaches $`H^{-\nu_0}`$ at $`ks`$ for an integer $`1\le k\ll H`$. Use its tests with original divisor index divisible by a, interpreted on the scalar circle. Either sign can be used.
2. We have $`\|ks\|\le H^{3\nu}/N`$ for some integer $`H^{1-3\nu}\le k\le H^{1+3\nu}`$.

The terms on unmarked intervals save a power. The integral with $`R_3`$ saves a power by its small-value estimate at the fixed grid data, since we are also outside its return event. Here use Hölder with the two ordinary cubic bounds. For the grid center use §2 if $`Q_3\ge H^\nu`$. Else on the support of $`z_3`$ we have $`dQ_3>H^{1-\nu}`$ by the initial discard and (5). If $`dQ_3\le H^{1+\nu}`$, test 2 must hold, again by (5), which is impossible. Thus $`z_3\lesssim H^{-1-\nu}`$ on the unmarked intervals left, giving the result by the ordinary squares.

On all the remaining marked intervals,

```math
\sup_E |B_{3,E}|\lesssim H^{-1+\nu} \tag{6}
```

by (5), the initial discard and the scalar supremum bound. Omit intervals meeting test 1 at $`k<H^{1-4\nu}`$. The union has measure $`\lesssim H^{1-4\nu+5\nu_0}/N`$. Indeed there are $`\lesssim H^{3\nu_0}`$ scalar tests. Each test is a polynomial of degree $`N H^{o(1)}`$ and normalized square integral $`\lesssim1/N`$. As in [Squares §2](squares.md#2-branches-and-multiplicities), its high points lie in $`\lesssim H^{2\nu_0}`$ bins, and enlarging the preimages by $`O(1/(NH))`$ costs only a bounded factor. The omitted terms therefore save a power by (6) and Hölder on the two ordinary cubics since $`4\nu-5\nu_0>3\nu`$.

The intervals retained form a family $`\mathcal J`$ as in Squares §1. For test 1 use all the high bins just counted and for test 2 the $`O(H^{3\nu})`$ bins meeting $`\|t\|\le H^{3\nu}/N`$. The combined number is at most $`H^{8\nu}`$. In particular the retained expression is

```math
\sum_{I\in\mathcal J}\mathcal I
  \left(\varphi_I(s)\mathcal T(R_1,R_2,B_3)\right), \tag{7}
```

a signed sum on which (6) holds.

## 4. Removing the ordinary centers

Put $`g_i=(a,x_i)`$ for $`i=1,2`$. Every label in the respective support is a multiple of $`g_i`$, so $`g_i/h_i\le N^{-\kappa}`$ by the ordinary grid exclusions and the support sizes. We have the stronger estimate

```math
\mathcal I(z_i^2)\lesssim H g_i/h_i. \tag{8}
```

Indeed use the central envelope $`b_q`$ of Local (4). For any $`l\ll H`$, the condition

```math
q\mid l(x_i+a n)
```

requires $`(q,la)\mid l x_i`$. In that case $`(q,la)=(q,l g_i)`$ and it selects one residue class of n modulo $`q/(q,l g_i)`$. The original index range has length $`\lesssim N`$ and $`q\le H^{2.05}\ll N`$, so

```math
b_q\lesssim\sum_{l\ll H}\frac{(q,l g_i)}{q l}
  \lesssim \frac{(q,g_i)}q.
```

For the second inequality sum by divisors of $`q/(q,g_i)`$. Thus $`q b_q\lesssim g_i`$ and $`\sum_q b_q\lesssim1`$, giving (8) by the strip duration.

By (6), (8) and the square bounds for $`B_i,R_i`$ we can replace both residuals in (7) by their full vectors, at power-saving cost. This remains true on any subset of the mesh terms. Write each full vector of an ordinary role as a sum over its positive multiplier m, with signed phase and factor

```math
H^{-1}\mathrm e(\pm m x_i\theta)P_i(\pm m s),
  \qquad P_i(t)=N^{-1}\sum_n f_i(x_i+a n)\mathrm e(n t). \tag{9}
```

The other factors are its smooth multiplier test, prime weight and divisibility by the corresponding divisor index. They are independent of the angle.

Two further restrictions follow on an unsaved sum.

* We have $`Q_i\le H^{2\nu+o(1)}`$ for $`i=1,2`$. Indeed (6) and the full vector square bound $`\mathcal I(\|B_i\|_2^2)\lesssim H/Q_i`$ force $`Q_1Q_2\le H^{2\nu+o(1)}`$. Both $`h_i`$ are therefore at least $`H^{1-2\nu-o(1)}`$. To see this, $`h_3\lesssim a\lesssim h_i`$ by §3. The largest of the $`h_j/Q_j`$ is at least $`H^{1-2\nu-o(1)}`$ by the two ordinary positions, and so is the second largest by the support comparison. If either such position is the grid, use the same inequality $`h_3\lesssim h_i`$.

* We have $`g_i\le H^{2\nu+o(1)}`$. Indeed $`(g_1,g_2)=1`$ by primitivity of every support triple. Write $`\theta=(s+j)/a`$, averaging over $`j\bmod a`$. Since $`\varphi_I`$ and $`B_3`$ are functions of s alone, the two ordinary terms with multipliers $`m_1,m_2`$ require

```math
a\mid \pm m_1 x_1\pm m_2 x_2 \tag{10}
```

with their respective signs. Thus $`g_i`$ divides the opposite multiplier, and we may first restrict that full vector to these multiples. Its normalized square integral is $`\lesssim H/g_i`$ by Parseval exactly as in Local (5), since there are $`O(H/g_i)`$ possible multipliers, and each frequency has subpower multiplicity by divisor counting on the products of the multipliers and labels. Thus (6) and Cauchy give the stated bound.

## 5. Squares on the mesh

For role $`i=1,2`$ call a positive multiplier $`1\le m\le C_1 H`$ low on I if

```math
\sup_{s\in I}|P_i(\pm m s)|<H^{-\chi},
```

and high otherwise, choosing the fixed constant $`C_1`$ to bound all multiplier supports. Split the corresponding vector on this interval into $`B_i^{L,I}`$ and $`B_i^{H,I}`$. We claim

```math
\sum_{I\in\mathcal J}
\mathcal I(\varphi_I(s)\|B_i^{L,I}\|_2^2)
  \lesssim H^{1-\chi/30+6\nu}. \tag{11}
```

In expanding the square at a fixed I average over $`j\bmod a`$ as in (10). This forces $`m-m'`$ divisible by $`a/g_i`$. In the resulting s integral the difference of the two outside phase frequencies in (9) has absolute value

```math
|m-m'|x_i/a.
```

If $`|m-m'|>aH^{4\nu}`$ this is at least $`NH H^{2\nu-o(1)}`$ by §4. The remaining smooth factor has derivatives of order l bounded by $`(NH)^l H^{o(1)}`$ by (1), (9) and the mesh. Repeated integration by parts makes these contributions negligible to any fixed power, including the polynomially many terms and normalizations. The remaining phase frequency is integral by the divisibility, so integration on the circle causes no boundary term.

For each m at most $`O(1+g_i H^{4\nu})\le H^{6\nu+o(1)}`$ choices of $`m'`$ remain. The divisor indices common to the multipliers cost subpowers. Estimating by the two squares gives for the left side of (11), up to negligible errors,

```math
\lesssim NH^2 H^{-2+6\nu}
\sum_{I\in\mathcal J}\frac{1}{NH}
\sum_{m\ll H}\min\left(\sup_{s\in I}|P_i(\pm m s)|^2,H^{-2\chi}\right).
```

[Squares (1)](squares.md#1-the-estimate) proves (11).

Both high vector families have total normalized squared integral with the same partition weights $`\lesssim H`$ by (11) and the bound on the full vectors. By Cauchy over the mesh and angle, the filter bound with two Euclidean norms and (6), terms using at least one low vector in (7) after the replacements therefore save a power.

## 6. The remaining high multipliers

We can delete whole mesh terms of (7) to assume that every high m in the two ordinary positions has

```math
m\ge H^{1-\lambda},\qquad (m,a)\le H^\lambda,
```

and every pair high on the same I has

```math
\max(m_1,m_2)/(m_1,m_2)\le H^\lambda. \tag{12}
```

Here use the whole summands before the high and low split for bounding the deletion. We explain the exceptional measure bound.

For each i use a mesh of $`O(H^{2\chi})`$ shifts u in $`[-C_2/N,C_2/N]`$ with step at most $`H^{-2\chi}/N`$, where $`C_2`$ exceeds $`mN|I|`$ uniformly on the supports. If m is high on I, at each $`s\in I`$ some test $`|P_i(\pm m s+u)|`$ reaches $`H^{-\chi}/2`$ by the derivative bound $`N H^{o(1)}`$. The shifts only change the Fourier coefficients by unit factors. For missing the first two bounds at most $`H^{1-\lambda+o(1)}`$ possible m occur, by divisor counting on a. Parseval and the union bound give exceptional measure $`\lesssim H^{1-\lambda+4\chi}/N`$ for their intervals.

For (12) use Paired peaks at the parameter in §3, with upper multiplier limit $`\lceil C_1 H\rceil`$ for sufficiently large fixed $`C_1`$. Its range holds by $`H^{3-o(1)}\le N\le H^{C_*}`$, and $`H^\lambda\ge N^{\lambda/C_*}`$. Shift each polynomial's spectrum by a fixed integer if needed for positivity of all frequencies. There are at most N labels per list, and each coefficient is subpower-bounded. After the union over test shifts the exceptional measure is $`\lesssim H^{1-\delta_*+4\chi}/N`$. Both measure estimates hold also on the original circle. Thus the original residual terms cost a power saving here by (6) and Hölder with the two ordinary cubic bounds. The replacements and the cost of the low vectors hold on arbitrary families of the retained intervals, so these terms may indeed be deleted.

It remains to integrate the two high vectors with $`B_3`$ against $`\varphi_I`$. For any multiplying pair we have (10), and on writing $`d=(m_1,m_2)`$, $`d'= (d,a)`$, the two signed integers

```math
b_i=\pm d' m_i/d
```

have absolute values at most $`H^{2\lambda}`$. Also $`d\ge H^{1-2\lambda}`$ by (12) and $`d'\le H^\lambda`$. The integer $`b_1x_1+b_2x_2`$ is divisible by a. By (2) we have

```math
\frac{|\pm m_1x_1\pm m_2x_2|}a
  =\frac d{d'}\frac{|b_1x_1+b_2x_2|}a
  > NH H^{\rho-3\lambda}.
```

As in §5 integrate by parts in s at this integral frequency. All remaining factors now include the **full** grid tests whose frequencies in s have absolute value at most $`NH H^{o(1)}`$, so the derivative bounds still hold. On each I the high multiplier choices are fixed, and the cutoffs are smooth. The gain is arbitrary polynomial and absorbs the polynomially many choices of multipliers, divisors and mesh intervals and the integral normalization. This eliminates (7), a contradiction. Hence (3) holds. The successive limits used in the proof yield uniform fixed small power allowances in (1) and the grid data by diagonalization.
