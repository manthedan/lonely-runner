# The far estimate on the reduced list

[Main results and proof index](README.md)

## 1. Statement

Let $`W`$ consist of at most $`N`$ distinct positive integers with a representation as in [the height reduction](normalization.md#1-the-reduced-list),

```math
v=S\,a_v/d_v,\qquad (a_v,d_v)=1,\qquad
a_v\le N^C,\quad d_v\le J,\quad \log S\ll J.
```

Here $`C`$ is fixed, $`J=N^{o(1)}`$, and all the parameters of the representation are positive, with $`S,a_v,d_v`$ integral. Use

```math
H=\lfloor H^*\rfloor=N^{o(1)},\qquad 1<Y\le H^{1/2},\qquad
\log\log N+\log J=o(\log Y).
```

Let $`W_f\subset W`$ consist of speeds satisfying

```math
|v\vartheta-a/q|>Y/(NH^*)\qquad(a\in\mathbb Z,\ 1\le q\le Y).
```

Throughout, retain at each real center the least speed in **all** of $`W`$. Thus a retained numerator mask is a function of the gcd of the numerator with the speed, nonincreasing under divisibility, and the sum of masks at each center is at most one.

Write $`C_f(t)`$ for the count of retained intervals of $`W_f`$ containing $`t`$, with radii $`1/(Nv)`$, and $`\mu_f`$ for its mean. Let $`m'`$ be uniform on the integers in $`[0,H)`$, and $`\mathcal R_B`$ the set of reduced fractions modulo one with denominator at most $`B`$, including zero. For $`B\ge1`$ with $`\log(2B)=o(\log Y)`$, we have

```math
\int_0^1\sum_{\alpha\in\mathcal R_B}
  \left|\mathbb E_{m'}(C_f(t+m'\vartheta)-\mu_f)e(-m'\alpha)\right|^2dt=o(1),
  \qquad e(x)=\exp(2\pi i x).
```

This is [the rational frequency estimate](../period-grid/far.md) with a relaxed height hypothesis. We give the necessary modifications to its proof.

## 2. Two divisor counts

The logarithm of a speed may exceed any fixed power of $`\log N`$. Two steps of the proof of [the absolute pair comparison](../period-grid/ideal.md) use the fact that a polynomially bounded integer has $`N^{o(1)}`$ divisors. The following counts avoid applying that fact to the full speed or to an auxiliary integer of comparable size.

* For fixed $`v`$, the number of possible values of $`v/\gcd(v,w)`$ over $`w\in W`$ is $`N^{o(1)}`$. Indeed this is the numerator of $`v/w`$ in lowest terms, hence divides $`a_v d_w`$. There are at most $`J`$ choices of $`d_w`$, and $`\tau(a_v d_w)=N^{o(1)}`$ uniformly, where $`\tau`$ counts divisors. This replaces the bound by $`\tau(v)`$ in [the small pair height argument](../common-periods/returns.md#2-small-pair-height), with no change of exponents.
* In the [short-height proof, §2](../period-grid/short.md#2-a-single-full-box), and its use in [the middle range](../period-grid/power.md#3-the-middle-exceptional-pairs-share-a-rational), we have endpoints $`v=z_1 r/s`$ with $`r,s`$ coprime and $`r,s\le N^3`$. The bounds follow from the product bound (1) there, since the corresponding parameter $`B`$ in both applications is at most $`N^3`$. Fix one endpoint to write

```math
z_1/S=\frac{a_v s}{d_v r}=\frac{b}{e}
  \quad\text{in lowest terms}.
```

Then $`b\le N^{C+3}`$. For every endpoint $`v'`$ with this scale, the denominator of $`v'/z_1`$ divides $`b\,d_{v'}`$. Thus at most $`J\max_{d\le J}\tau(bd)=N^{o(1)}`$ denominators occur. This is the required replacement for $`\tau(z_1)`$ in the endpoint count. The other side uses the same argument.

The extraction preceding the endpoint count uses only the maximizing graph estimate and the ratio of two dyadic ranges. Its sum over the ranges uses Cauchy at each difference of indices, independently of their number. Thus [the short-height estimate](../period-grid/short.md) and the common rational conclusion (P7) in the middle range hold unchanged.

## 3. Absolute errors and frequency estimates

In the [far comparison](../period-grid/far.md#1-the-comparison), choose the intermediate scale $`Z`$ with

```math
\log(2B)+\log\log N+\log J=o(\log Z),
  \qquad \log Z=o(\log Y).
```

In particular $`Z^{10^9}\le H`$ eventually. The [conditional determinant estimate](../period-grid/power.md#2-a-conditional-determinant-estimate) uses the reduced product

```math
\frac{vw}{\gcd(v,w)^2}\le a_v a_w d_v d_w
  \le N^{2C}J^2.
```

The prime count used for the absolute error in [the generic ranges](../period-grid/ideal.md#2-large-heights-and-the-generic-middle-range) is therefore still $`O_C(\log N)`$. The operator estimate (P6) for common primes is uniform over every subset of primes, including those from a large common factor. It is applied by orthogonal splitting, with no cost for their number or exponents. In [the progression case](../period-grid/ideal.md#3-a-progression-of-determinants) the extra factor $`T`$ in the reduced product is at most $`Z^{110000}`$, and the uniform residue estimates there allow any size of progression step. Together with §2 this gives the same absolute error (I3).

Set $`L=2+\log N+J`$. Each rational $`r`$ assigned to a speed $`v`$ in the comparison has denominator $`s`$ with

```math
s\le v N^{1/20},\qquad \log s\ll L.
```

This also covers the resonant rational $`a_v'/(q_v v)`$ when $`q_v\le Y^2`$. We have

```math
\sum_{p\mid s}\frac{\log p}{p-1}\ll\log L
```

by the elementary prime bound through $`L`$ and $`\log s\ll L`$ for larger primes. In [the exact alignment estimate (2)](../period-grid/frame.md#2-the-exact-alignment-term), replace $`\log N`$ by $`L`$ and $`\log\log N`$ by $`\log L`$. Indeed the number of relevant prime powers and their total $`\log p`$ weight are $`O(L)`$ and the preceding prime sum covers the remaining term. The bound still tends to zero since $`L=Y^{o(1)}`$ and $`B=Y^{o(1)}`$. In [the low-order estimate (1)](../period-grid/exposure.md) the same prime sum in (3) there suffices to replace $`1+\log\log N`$ by $`1+\log L`$. This gives the needed bound in [the group projection](../period-grid/far.md#2-projection-of-a-group). Likewise the [second resonant group estimate](../period-grid/transfer.md#2-projected-centers) for a cutoff $`A`$ applies whenever $`\log L=o(\log A)`$, as the expected matching weight is $`O(\log L+L/H)`$.

All remaining steps of the far estimate are algebraic projections or use the second moment at most six for the retained count. In particular the exclusion of equal projected centers has the [same sign after summation](../period-grid/far.md#3-the-excluded-terms-have-a-sign-after-summation), evaluating the masks from $`W`$ at the actual integer numerators. This proves §1.

## 4. Narrowing with fixed masks

Let $`B(t,m')`$ be a measurable indicator as in the [interval sieve, §2](../period-grid/sieve.md#2-prescribed-residues-and-far-counts). At each $`t`$ it uses congruence tests in $`m'`$ with moduli at most $`A`$, prime factors at least $`P`$, and a fixed bound on the number of compatible towers per prime. Here $`P,A\to\infty`$ and $`\log A=o(\log Y)`$. Let $`b_*(t)`$ be its probability for independent uniform prime-power coordinates.

For any $`0\le c_v\le1`$ use the count $`C_{\mathbf c}`$ on $`W_f`$ with radii $`c_v/(Nv)`$ and the same retained centers. Put

```math
\mu_{\mathbf c}=\frac2N
\sum_{v\in W_f} c_v\alpha_v(W).
```

Uniformly in these choices,

```math
\int_0^1\left|\mathbb E_{m'}
B(t,m')C_{\mathbf c}(t+m'\vartheta)
  - b_*(t)\mu_{\mathbf c}\right|dt=o(1).
```

Indeed for full radii this is (5) of the cited sieve using §1 at $`B=A^F`$ for every fixed $`F`$. The proof uses only the frequency estimate and the retained second moment bound. For other radii use the [finite mesh argument](../period-grid/sparse.md#2-narrowing-the-far-intervals). Omit zero radii and round $`c_v`$ up to a multiple $`c`$ of $`1/k`$ for a fixed integer $`k`$. In that bin enlarge to radius $`1/(N'v)`$ with $`N'=\lfloor N/c\rfloor`$. Then $`N\le N'\le kN`$ and the far condition persists at $`N'`$. All hypotheses of §1 apply with the same representation and parameters, still using the masks from all of $`W`$. The full-radius estimate therefore applies separately in each bin. The enlargement changes both terms in integrated absolute value by $`O(1/k+1/N)`$, using uniform time for each shift. Sum over the bins before letting $`k`$ tend to infinity.

In particular the count of retained intervals containing both times at separation $`h\ge0`$, with one real center, is of this form at the midpoint with $`c_v=(1-Nvh/2)_+`$. A translation of $`t`$ in the decision preserves the hypotheses. The [product bound for changes](../uniform-turnover/product.md) also applies to these masks on the original full intervals, since it permits arbitrary heights and every sublist with the election held fixed.
