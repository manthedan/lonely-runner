# A residue change for moduli with bounded prime exponents

[Main results and proof index](README.md)

Use a positive modulus $`d_j`$ in each sufficiently high shell, all its prime exponents at most a fixed $`B\ge1`$. Write $`H_j=2^{j+1}`$ and $`A_j=H_j/d_j`$. Assume $`\sum_j A_j<\infty`$. The same proof allows up to $`b`$ moduli per shell, with the sum over all of them. Count these indices with multiplicity, using $`j`$ to denote the shell and suppressing the extra index. In particular $`A_j\le1`$ for all sufficiently large $`j`$. Logarithms are to base two.

## 1. The retained modulus

Use dyadic integers $`T\to\infty`$ and put

```math
C=1000Bb,\qquad K=10^{16}C^4,\qquad \kappa=10^{-3}.
```

Call an index early when $`j\le CT`$, late otherwise. Set aside the very large moduli

```math
\log d_j>8\max(j,CT), \tag{1}
```

for a direct estimate. Begin with $`M=\operatorname{lcm}(1,\ldots,\lfloor\sqrt T\rfloor)\prod_{p\le T}p^B`$ and write

```math
e_j=(d_j,M),\qquad r_j=d_j/e_j.
```

If for some $`p>T`$ the number of early indices outside (1) with

```math
p\mid r_j,\qquad p>K\log r_j
```

exceeds $`\kappa p`$, multiply $`M`$ by $`p^B`$ and repeat, always recomputing the $`e_j,r_j`$. This stops with $`\log M\le4BT`$. Indeed the initial logarithm is at most $`2BT+O(\sqrt T)`$ by the dyadic binomial bound for least common multiples. At any step $`p\le bCT/\kappa`$, and each charged index then has $`\log r_j\le bCT/(\kappa K)`$. Its subsequent charges satisfy

```math
\sum_{\text{charged steps}}\log p
  \le bCT/(\kappa K)
```

including the first step, since $`r_j`$ is divided by at least $`p`$ on each of them. Each increase $`B\log p`$ of the budget is at most $`B/(\kappa T)`$ times the sum of $`\log p`$ over the charged indices. This proves the asserted bound by summing over at most $`b CT`$ indices. In particular $`M`$ is deterministic and $`e_j,r_j`$ are coprime, with every prime of $`r_j`$ above $`T`$.

## 2. Preparations before sampling

Use the contradiction setup of [the proof for first forced hits](../remote-repair/proof.md#2-preliminary-additions) with a fixed budget $`\epsilon N`$. Keep the two initial intervals, the exclusion of horizontal vectors, and the same input law with weight $`(1+x)^{-2}`$, making the following additional reservations before applying the input construction. Each assertion concerns a sufficiently high shell $`j`$ and uses only the original real and profinite data. All infinitely many requests use an increasing finite exhaustion in $`N`$ respecting the divergent cutoff. Their total cost can be made at most $`\epsilon N/8`$.

First reserve the full classes $`0<v/N<2H_j,\ d_j\mid v`$ costing $`2N\sum A_j`$ in the tail. Also impose the last exclusion of [the bounded multiples lemma](../divisor-repair/transversal.md#5-narrow-vertical-windows), with any fixed parameter there, say one. In particular there will be no nonzero original column with $`0<x\le R,\ |y|<2^{-j/3}`$ for any fixed $`R`$ once $`j`$ is sufficiently large in terms of $`R`$.

For each sufficiently large stage $`T`$, and each index outside (1), use the following extra reservations. Write $`e=e_j,r=r_j`$. The original congruence index of a column $`w`$ is $`J_w=\alpha w`$.

* For early indices with $`K\log r\ge T`$ exclude all original columns $`w`$ with

```math
0<x_w<2e A_j K\log r,\qquad e\mid J_w,\qquad
|y_w|< K\log r/r.
```

Use the bounded multiples lemma at modulus $`e`$ with multiplier cutoff $`\lfloor r/(K\log r)\rfloor`$, whose logarithm is at least $`(\log r)/2`$ for large $`T`$. This costs $`O(K N A_j)`$. For $`\log d_j\le 2j`$, occurrence requires $`j/C\le T\le2Kj`$, only a bounded number of dyadic choices. For $`\log d_j>2j`$, the cost is summable as well since there are at most $`O_K(1+\log\log d_j)`$ choices and $`A_j=2^{j+1}/d_j`$. These sums tend to zero after division by $`N`$ on taking a sufficiently high starting shell.
* For late indices exclude all original columns $`w`$ with

```math
0<x_w<2e A_j\sqrt j,\qquad e\mid J_w,\qquad
|y_w|<2^{-j/3}.
```

Use the same lemma with multiplier cutoff $`\lfloor 2^{j/3}\rfloor`$. The cost $`O(N A_j/\sqrt j)`$ is summable even over the $`O(1+\log j)`$ possible dyadic stages per index.

These exclusions pass to the limiting input by openness in the real coordinates and the finite congruence property in the profinite coordinates.

Choose $`D=D(T)>T^{12}`$ integral so large that $`\sum_{j\ge D/2} A_j\le T^{-4}`$. Put

```math
J_{\max}=D+\lceil 2\log T\rceil,\qquad
Y_j=\begin{cases}1&j<D/2,\\10T^2&j\ge D/2.\end{cases}
```

The sampling below need only treat $`j<J_{\max}`$.

## 3. The exceptional direction of a shell

Given the original inputs, change the profinite row to $`\alpha'`$ agreeing modulo $`M`$. At first use the independent uniform primitives at the primes outside $`M`$, and uniform extensions at the primes of $`M`$. We seek to make it unlikely that any integral column $`v`$ has

```math
0<x_v<2H_j,\qquad |y_v|<Y_j,\qquad
d_j\mid J'_v=\alpha' v. \tag{2}
```

Write $`H=H_j,Y=Y_j,e=e_j,r=r_j`$. As in [the relative primitive count](../divisor-repair/multiples.md#2-counting-after-the-row-change), such a $`v`$ is a positive multiple of a vector $`w`$ primitive in

```math
\Lambda_e=\{w:e\mid J_w\}
```

of index $`e`$ in the original integer coordinates. With $`f=(r,J'_w)`$ and $`a=r/f`$, we have

```math
0<x_w<2H/a=2eA_j f,\qquad |y_w|<Y/a. \tag{3}
```

Indeed $`a`$ is the first multiplier giving the congruence. For each $`p\mid r`$, $`w`$ has a unit entry at $`p`$ as $`(e,r)=1`$.

Call the possibility exceptional if $`ea^2>4YH`$. There is at most one such $`w`$ per index even before the row change. Test (3) over all divisors $`a\mid r`$. Two different possibilities have determinant strictly below $`4YH/(aa')<e`$ in absolute value, so must lie on the same ray, hence coincide by primitivity in $`\Lambda_e`$.

In early shells $`Y=1`$, and (3) together with the first reservations excludes $`f=1`$ since $`aw`$ would be active with $`d_j\mid J_{aw}`$. The early reservations then require $`f>K\log r`$ because any $`f>1`$ exceeds $`T`$. In late shells the exceptional case gives

```math
|y_w|<\sqrt{Ye/(4H)}<2^{-j/3},\qquad f>\sqrt j \tag{4}
```

by $`e\le 2^{4BT}`$, $`j>CT`$ and the late reservations. These conclusions here and below about reservations are for indices outside (1).

## 4. Initial changes at individual primes

For each prime $`p\nmid M`$ exclude the following projective directions of the new row modulo $`p`$, always conditioning independently across primes.

* For $`p\le T^4`$, at each early index outside (1) with $`p\mid r`$ and $`p>K\log r`$ forbid the direction annihilating its possible exceptional $`w`$, if present. This excludes at most $`\kappa p`$ directions.
* For late $`j<J_{\max}`$, independently of the modulus in that shell, consider any ordinary primitive vector $`c`$ satisfying

```math
0<x_c\le 2^{4BT+(\log j)^3},\qquad |y_c|<2^{-j/3}.
```

Forbid its annihilating direction at every $`p\nmid M`$ with

```math
2^{\sqrt{\log j}}<p\le j^3.
```

The second rule excludes $`O((1+\log p)^2)`$ directions per prime. Indeed group indices $`j`$ in dyadic blocks $`I\le j<2I`$ with $`I>CT/2`$. For all sufficiently large stages there is at most one such primitive vector $`c`$ throughout each block since $`4BT+(\log(2I))^3<I/4`$, so two such vectors have determinant less than one in absolute value. The lower cutoff on $`p`$ permits only $`O((1+\log p)^2)`$ blocks. Thus in all, at most $`2\kappa p`$ directions are excluded, and we have made changes at only finitely many primes.

## 5. Paired exclusions

At each early index outside (1) with an exceptional candidate $`w`$, and for each pair of distinct primes $`p,q\le T^4`$ dividing $`r`$, forbid the event that both $`p,q`$ divide $`J'_w`$. This costs at most $`4/(pq)`$ under the preceding independent laws.

We can condition on avoidance of every such pair. In fact this conditioning multiplies the probability of any event depending on a finite set $`S`$ of primes by at most $`2^{|S\cap\mathcal P|}`$, where $`\mathcal P`$ denotes the primes occurring in these pairs. To check this give each pair the parameter $`8/(pq)`$. The sum of parameters meeting a given $`p`$ is

```math
\ll \frac{bCT}{p}\max_{\log r\le8CT}
\sum_{q\mid r,\ q>T,\ q\ {\mathrm{prime}}}\frac1q
  \ll_{B,b}1/\log T,
```

using $`\omega(r)\le(\log r)/\log T`$ on these primes. The reciprocal product of $`1-8/(pq)`$ over all pairs incident to one prime is therefore below $`\sqrt 2`$ for large $`T`$. Apply [the elementary conditioning argument](../divisor-repair/divisor.md#3-changing-the-profinite-coordinates). Each pair is affected by at most the factor two required for that argument. This proves the claimed distortion and positive probability of simultaneous avoidance.

In particular, for any fixed column $`w`$ primitive in $`\Lambda_e`$ and any $`f\mid r`$,

```math
\Pr(f\mid J'_w)\le4^{\omega(f)}/f. \tag{5}
```

The initial costs at individual primes are at most $`2/p^h`$ per $`p^h\Vert f`$ by uniform higher digits. Here and throughout, probabilities in the sampling estimates are conditional on the original data.
