# Numerical choices for the determinant

[Main results and proof index](README.md)

We give the finite comparisons for the [determinant](determinant.md), [local equations](support.md) and [record](records.md). All finite decimals here are exact.

## 1. The determinant tests

Use $`s=1-k`$ and retain the notation $`d=k+\ell`$, $`\gamma=\beta+k-\ell`$, $`\sigma=2k-\beta`$. After [the first count](determinant.md#2-what-the-record-must-do) we have $`0\le\sigma<k`$. At stage $`j`$ take

```math
\delta_0=\frac{.99999k-\sigma}{j+1},
  \qquad \delta=.49999k-\sigma/2.
```

The pilot and regular cutoffs are positive with $`(j+1)\delta_0+\sigma<k`$ and $`2\delta+\sigma<k`$.

Let $`C_{\mathrm{pilot}}=(D+1)\sum_{r=1}^D r^{j-1}`$. Use the [leading exponent restriction (1)](support.md#5-orders-in-the-good-case) to define

```math
C_{\mathrm{clip}}=
  \max_{w\in\{0,1\}^{j-1}}
\sum_{\substack{0\le e\le\mathbf D,\ |e|=M\\e\ {\mathrm{satisfies}}\ (1)}}
\min_{1\le i<l\le j}\bigl(|e_i-Dw_i|+|e_l-Dw_{l-1}|\bigr),
  \qquad \mathbf D=(E,D,\ldots,D).
```

The word $`w`$ is the word of signs in the local argument. Our parameters and exact values are

| $`j`$ | $`D`$ | $`E`$ | $`M`$ | $`h`$ | $`C_{\mathrm{clip}}`$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 220 | 462 | 692 | 372 | 43328403042169 |
| 6 | 180 | 348 | 640 | 378 | 1885980939762957 |
| 7 | 60 | 114 | 242 | 150 | 46482925895431 |
| 8 | 20 | 38 | 89 | 57 | 148351071231 |

Use the following thresholds $`p_j`$ on the exponent of the modulus before stage $`j`$. The value $`p_4`$ specifies a target for the final modulus.

| Case | $`p_4`$ | $`p_5`$ | $`p_6`$ | $`p_7`$ | $`p_8`$ |
|---|---|---|---|---|---|
| Fixed | $`.350-3s`$ | $`.2179-2.6s`$ | $`.0819-2.4s`$ | $`0`$ | $`0`$ |
| Progression | $`.350-.2s`$ | $`.2179`$ | $`.0819+.02s`$ | $`.08s`$ | $`0`$ |

Write $`n,\omega_0,\omega_1`$ for the [filtration counts (5)](determinant.md#3-a-space-with-prescribed-vanishing-order) and $`W=\sum_{q=0}^{M-1}(n-n_q)_+`$. At both choices

```math
(C,a)=(C_{\mathrm{pilot}},\delta_0),
  \quad(C_{\mathrm{clip}},\delta)
```

we have

```math
\begin{aligned}
  C<W,\qquad \beta+p_j-d-a&>0,\\
  (\gamma M+jD\ell-\beta h)n-\gamma\omega_0-j\beta\omega_1
  +(\beta+p_j-d-a)C&<p_jW.
\end{aligned}
```

Consequently [the determinant inequality (6)](determinant.md#4-differential-determinant) forces $`J>C`$ whenever the good collection is nonempty and $`p\ge p_j`$. Increasing $`p`$ only improves the comparison because $`W>C`$.

These are affine checks in $`(s,\beta)`$ on two polygons. The fixed case has vertices

```math
(0,1.650),\quad(0,1.754),\quad(.052,1.754).
```

For the progression case replace the last vertex by $`(.123,1.754)`$ and $`(.175,1.650)`$, since $`\beta\le 2k`$.

## 2. Record sizes

Use stage $`8`$ first in the progression case. In the fixed case start at $`7`$ when $`p_6>0`$, and at $`6`$ otherwise. Descend through stage $`5`$. At the $`r`$-th stage, numbered starting at $`r=1`$, choose the prime so that the modulus product reaches exponent $`p_{j-1}+r\zeta`$, with $`\zeta=10^{-6}`$. Every increment is strictly positive, even when $`p_7=0`$ in the progression case. At each stage $`p\ge p_j`$ before adding the prime. The final exponent strictly exceeds $`1+k-\ell-\beta`$ since $`p_4`$ is at least this large.

The [record construction](records.md#2-how-many-positions-to-retain) uses $`j-3`$ residues at stage $`j`$ and starts with $`m=2j_*-4`$ positions, where $`j_*`$ is the starting stage. Thus the exponent $`S`$ of its cost is at most the sum of prime exponents weighted by $`j-3`$. Put $`t=1-d`$, so $`t=s`$ in the fixed case and $`t=0`$ in the progression case. Before the margins, telescoping gives these bounds for $`mt+S`$.

| Case | $`m`$ | Bound |
|---|---:|---|
| Progression | 12 | $`2p_4+p_5+p_6+p_7=.9998-.3s`$ |
| Fixed, $`p_6>0`$ | 10 | $`10s+2p_4+p_5+p_6=.9998-s`$ |
| Fixed, $`p_6\le0`$ | 8 | $`8s+2p_4+p_5=.9179-.6s`$ |

The added margins increase each bound by at most $`(5+4+3+2)\zeta`$. Thus $`mt+S<1`$ throughout.

## 3. Exact computation

The [integer checker](check_clip.cpp) computes $`C_{\mathrm{clip}}`$ by counting at thresholds $`a=1,\ldots,2D`$. Each leading exponent contributes one at threshold $`a`$ if every pair in the minimum has cost at least $`a`$. Threshold zero checks the count of permitted exponents independently of the binary word.

Start with the scalar and first ordinary exponent satisfying the leading exponent restriction. After $`i`$ ordinary slots keep counts by the exponent sum $`S`$ including the scalar and by the minimum $`r`$ of the distances $`|e_p-Dw_p|`$, $`1\le p\le i`$. For a new ordinary exponent $`x`$ test

```math
r+|x-Dw_i|\ge a,\qquad
S+(S+x)\le M-h+E+iD.
```

The first inequality tests all pairs ending at the new slot. The second is precisely the new leading exponent restriction. Update the sum to $`U=S+x`$ and the minimum to $`\min(r,|x-Dw_{i+1}|)`$. At the final slot use the preceding bit as a dummy new bit and require $`U=M`$.

A strict drop to a specified new minimum fixes $`x`$, so one can sum over the old minima by a suffix sum. With unchanged minimum the allowed $`x`$ from the distance tests form an interval $`[l,u]`$ within $`[0,D]`$. For fixed $`U`$ the allowed old sums are

```math
\max(0,U-u)\le S\le\min(S_{\max},U-l,M-h+E+iD-U)
```

and are counted by prefix sums. As $`U`$ increases from $`l`$, the interval remains empty once its upper endpoint is too small, since $`U-l\ge\max(0,U-u)`$.

All prefix counts and partial sums are bounded by $`(E+1)(D+1)^j`$. The total over positive thresholds at fixed word is bounded by $`2D(D+1)^j`$, since the scalar is determined by the ordinary exponents at final sum $`M`$. Both bounds are checked to fit in unsigned 64-bit arithmetic. The direct tests compare the recurrence with enumeration on five smaller shapes and 124 words.

The [rational checker](check_ballot.py) uses the resulting four maxima. It computes the layer sizes by multiplying finite geometric sums and uses (5) for the filtration counts. It also checks the ranks and coordinate filtrations by direct elimination on four small shapes. It performs the 56 determinant comparisons at the vertices above and checks the schedules at each endpoint and switch. The [main page](README.md#4-exact-checks) gives the replay commands.
