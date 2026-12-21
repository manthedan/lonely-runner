# Wave 42B — Covering the circle with Sidon speeds

We address the deterministic reading of [Perarnau–Serra, §11, Problem 10](https://arxiv.org/html/2409.20160v3).
Write $`L(V)=\max_t\min_{v\in V}\|vt\|`$ with distance to the nearest integer.
A $`B_h`$ set has unique unordered sums of length $`h`$ allowing repetitions. Sidon means $`B_2`$.
All speeds are positive integers. The asymptotic statements concern growing size $`k`$.

## 1. A uniform upper bound from cyclic Fourier uniformity

Take $`V\subset[1,M]`$ with nontrivial cyclic character averages bounded in modulus by $`\eta`$.
Then **$`L(V)=O(\eta^{2/3}+1/M)`$**. In particular even arbitrarily slow relative Fourier uniformity forces vanishing clearance.
This uses the stated relative normalization and canonical representatives. Absolute errors normalized by ambient size would be vacuous for sparse sets.

First, for any real time $`t`$ and $`0<g\le1/2`$, the interval contains at least $`(M+1)g/2-1/2`$ speeds with $`\|vt\|<g`$.
Indeed the tent $`T_g(x)=(1-\|x\|/g)_+`$ is the circular autocorrelation of an interval of length $`g`$ divided by $`g`$.
Its Fourier coefficients are nonnegative, absolutely summable, sum to one and have constant term $`g`$.
Summing it over differences of $`0,t,\ldots,Mt`$ gives at least $`g(M+1)^2`$ by squared moduli.
The diagonal costs $`M+1`$ and each positive index difference costs at most $`2M`$ (giving the stated bound when the remainder is positive).

For a weighted version apply the count with $`g/2`$. The uniform interval average of $`T_g(vt)`$ is at least $`g/8-1/(4M)`$.
For $`1\le H\le M/2`$ put $`w=1_{[1,M-H]}*1_{[0,H-1]}/H`$ using integer convolution.
It lies between zero and one, loses total mass $`H`$ and has no wraparound.
For every real $`u`$, the normalized cyclic Fourier coefficients of $`w(v)e^{2\pi iuv}`$ have absolute sum at most $`\sqrt{(M-H)/H}`$.
Indeed modulate each factor before convolution, then apply Cauchy–Schwarz and Parseval to the two unnormalized transforms, dividing by $`MH`$.
Expanding the tent therefore bounds the difference of empirical and uniform averages of $`w(v)T_g(vt)`$ by $`\eta\sqrt{M/H}`$.
If the time clears $`g`$, this gives

```math
g/8 \le 1/(4M)+H/M+\eta\sqrt{M/H}.
```

Take $`H=\max(1,\lceil M\eta^{2/3}\rceil)`$ (use the trivial bound if this exceeds half the interval).

For Singer parameters $`M=q^2+q+1,\ k=q+1`$, each nonzero difference occurs once, so squaring gives $`\eta=\sqrt q/k`$ and **$`L=O(k^{-1/3})`$** for every cyclic translate and unit dilation lifted to this interval.
For any cyclic Sidon set the same square is at most $`k-1+M-1-k(k-1)`$ before normalization, by subtracting missing differences.
This includes the standard Bose–Chowla and Ruzsa parameters $`(M,k)=(q^2-1,q),(p(p-1),p-1)`$ with the same rate.

Even ordinary integer Sidon sets with $`k\sim\sqrt M`$ qualify.
Let $`H=\lfloor M^{3/4}\rfloor`$ and count representations $`r(x)`$ by $`V+[1,H]`$ on $`[1,M+H]`$.
Unique positive differences give $`\sum r^2\le kH+2\sum_{j=1}^{H-1}(H-j)\le kH+H^2`$.
Thus the probability $`r/(kH)`$ has squared relative deviation averaged under uniform measure at most $`(M+H)(1/(kH)+1/k^2)-1=o(1)`$.
In fact the off-diagonal deficit $`D=H(H-1)-(\sum r^2-kH)`$ is nonnegative and $`o(H^2)`$ by the same lower bound $`\sum r^2\ge(kH)^2/(M+H)`$.
Replace each contribution of $`v`$ to $`r`$ by $`e^{2\pi iav/M}`$.
The resulting squared norm is at most $`kH+|\sum_{j=1}^H e^{2\pi iaj/M}|^2+D`$ by restoring the missing differences.
Cauchy–Schwarz on the total sum, divided by $`kH`$, thus gives vanishing character average whenever the normalized shift sum tends to zero.
Otherwise pass to a subsequence where its modulus stays bounded below. The unmodulated probability above differs from uniform in total variation by $`o(1)`$.
Its nontrivial character averages are therefore $`o(1)+O(H/M)`$ and equal the product of the two averages. This proves uniformity by contradiction.

## 2. Near-optimal order up to a logarithm for each fixed order

Fix $`h\ge2`$, let $`n=\lceil\log_2 k\rceil,\ M=k^{2h+1},\ g=32hn/k\le1/2`$.
Draw $`k`$ independent uniform speeds in the interval. Any two distinct index multisets of length $`h`$ collide with probability at most $`1/M`$ by conditioning on all but one uncancelled variable.
This also excludes repeated speeds. At each of the $`M^2`$ equally spaced times, the first count in §1 gives hit probability at least $`g/4`$.
The probability of a collision or uncovered grid point is at most

```math
k^{2h}/M+M^2\,2^{-kg/4}<1.
```

The nearest grid point costs at most $`1/(2M)`$ in clearance. Hence **$`L\le g+1/(2M)`$** is attainable, versus the universal measure bound $`1/(2k)`$.
A deterministic family is the lexicographically first increasing tuple passing these finite tests. No efficiency is claimed.

## 3. Strict lower bound for high order

For $`h\ge k`$ we have **$`L(V)\ge\sqrt{2/(7\pi^2 k)}`$**, strictly above $`1/(k+1)`$ for $`k\ge33`$ since $`\pi^2<10`$.
For any subset integrate the product of $`1-\cos(2\pi vt)`$ over the unit circle.
Its expansion sums $`(-1/2)^s`$ over signed zero relations with coefficients in $`\{-1,0,1\}`$ and support size $`s`$.
Two different relations with the same coefficient total would subtract to a balanced relation of positive mass at most $`k`$ (half the absolute sum), impossible by padding.
Only the empty relation has total zero. For positive total $`d`$ one needs $`s\ge d+2`$ of the same parity as $`d`$ by positivity of speeds.
Including negatives, the odd losses are at most $`2(1/8)/(1-1/4)=1/3`$ and the even gains at most $`2(1/16)/(1-1/4)=1/6`$.
Thus every such integral lies between $`2/3`$ and $`7/6`$.
At every time some factor is at most $`2\pi^2 L^2`$. Bound the product by this quantity times the sum of products omitting one factor and integrate to obtain the result.

## 4. Limits and finite checks

For the grid indicator of $`\|x\|<g`$ use normalized coefficients $`c_a`$ and unnormalized positive character sums $`S(a)`$ of the speeds.
Then $`Z(r/M)=\sum_a c_a S(ar)`$ with $`c_0=(2\lceil Mg\rceil-1)/M`$.
Orthogonality gives the exact mean square about $`kc_0`$ over all residues

```math
\sum_{a,b\ne0} c_a\overline{c_b}\,\#\{(v,w)\in V^2:av\equiv bw\pmod M\}.
```

These are multiplicative coincidences. Even perfect differences allow a translate containing residue zero, forcing hits at every grid time.
The tent majorant $`2T_{2g}`$ for $`g\le1/4`$ gives only $`Z\le2k(2g+O(1/M)+\eta)`$ at units by positivity and Riemann summation.
Neither calculation proves LRC for general Sidon sets. Relative uniformity alone allows the full interval, with exact equality by circular pigeonholing on the first $`k+1`$ multiples including zero and time $`1/(k+1)`$.
Strict LRC for all large Singer sets and ordinary LRC for arbitrary Sidon sets remain unresolved here.

Powers of two are Sidon by binary expansion and have clearance exactly $`1/3`$ from the first two speeds and time $`1/3`$.
The greedy prefix $`\{1,2,4,8,13,21\}`$ gives $`7/29`$ at $`10/29`$.
For $`q=2,3,4,5,7,8,9,11,13`$ the replay's Singer values in order are
$`2/7,2/7,5/16,1/4,1/4,4/19,23/107,31/123,51/283`$.
The replay enumerates primitive polynomial quotients, taking projective logs of the span of one and the generator for Singer and affine line logs for Bose.
It checks modular differences directly and prints exact oracle maxima and witnesses. Finite checks illustrate the proofs and do not certify their asymptotic steps.

