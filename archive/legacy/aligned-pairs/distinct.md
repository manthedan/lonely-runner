# Pairs in different residues

[Results](README.md) · [Averaging](means.md) · [Common residues](common.md)

Use one positive piece and the [pair measure and exchanges](../aligned-neighbors/alignment.md#1-pair-measures-and-transport) of Aligned Neighbors. Thus $`\nu`$ counts the distinct ordered pairs of $`Z`$ in the ordinary cell of the piece together with sample and width. Put $`d=z_y-z_x\in K`$ for the finite displacement. For each index $`v`$ of a rational line in one of the retained lattice factors write $`b_v`$ for its primitive generator up to sign and

```math
\begin{aligned}
  H_l(v)&=1_{\{b_v\bmod l\ \text{belongs to the defined hyperplane at }l\}},\\
  G_N(v)&=\frac1{A_N}\sum_{l\in\mathcal P_N}H_l(v),&
  D_N(v)&=\frac1{A_N}\sum_{\substack{l\in\mathcal P_N\\l\mid d}}H_l(v).
\end{aligned}
```

The indicator is zero on nondefinition. Enumerate the lines in each factor in increasing order of length. By [Alignment §§2–3](../aligned-neighbors/alignment.md#2-a-weak-limit) the subsequence in (3) satisfies, on every bounded pair box,

```math
\begin{gathered}
D_N(v)\overset{w}{\to}\rho_v\quad\text{in }L^2(\nu),\qquad
\rho_v\in\{0,1\},\qquad \sum_v\rho_v\le1,\\
\rho_v\big(G_N(v)-D_N(v)\big)\longrightarrow0
  \quad\text{in }\nu\text{-measure}.
\end{gathered} \tag{8}
```

## 1. The desired comparison

Fix $`R`$, $`|u|\le e^{2R}`$ and $`\lambda`$ large enough that every $`\delta_i<1/8`$. Use

```math
\mathcal H=\{3R\le\log h\le4R\},\qquad
\mathcal B=\{3R-1\le\log h\le4R,\quad |s_x|,|s_y|\le D+e^{2R}\}
```

and $`\delta_*=\max_{i\in I}\delta_i`$. With an empty tuple take $`\delta_*=0`$ and omit the sum over lines below. Define

```math
P_N(f)=\frac1{A_N}\sum_{l\in\mathcal P_N}\frac{l^{n-1}}{B(\lambda)}
  \left\langle 1_{\mathcal H}1_{E_l(\lambda)}
S_{f,L}^-(T_u X)\right\rangle.
```

We will show

```math
\limsup_N P_N(f)
  \le \int 1_{\mathcal H} f(T_u x,T_u y)\,d\nu
  +4\|f\|_\infty
\int_{\mathcal B}\sum_{v:\,|b_v|\ge1/(2\delta_*)}
\rho_v\,d\nu. \tag{9}
```

The error tends to zero as $`\lambda\to\infty`$ at fixed $`R`$ by (8), since the weak limits were chosen independently of $`\lambda`$.

The first term is an unweighted pair count in this piece. The averaging with weights $`\pi`$ will be essential for identifying its value. We prove (9) with an intermediate prime scale $`T`$ tending to infinity on the same subsequence while $`N`$ is fixed.

## 2. Testing near the original scale

First take $`f`$ simple on finitely many rectangles in the two times, labels and marks. Use bounded intervals in time, arbitrary Borel mark sets, and finite-coordinate tests modulo a fixed integer $`m_0`$. We only need the support condition on $`W_0^2`$ in this chapter.

For fixed $`0<\xi<1/4`$ and $`p\in\mathcal P_T`$ use the uniform distribution $`a_{pq}`$ on primes

```math
p<q\le(1+\xi)p,\qquad q\equiv p\pmod{m_0}.
```

When $`T`$ is large these relative weights are bounded by a fixed multiple of the uniform weights on primes in $`(p,2p]`$ by the prime number theorem for fixed arithmetic progressions. The multiple can depend on $`\xi,m_0`$. The primes are also outside the fixed exceptional list and greater than every $`l\in\mathcal P_N`$. Use the exchange on $`p\mid d`$, subtracting the root residue supported at $`p`$ alone, scaling by $`t=q/p`$ and adding a uniform residue supported at $`q`$ alone. Then $`q\mid d'`$ at the target. Both labels modulo $`m_0`$ are unchanged and $`l\nmid d`$ is equivalent to $`l\nmid d'`$.

For a fixed $`l`$ express the target clipped sum as a sum over pairs. Multiply each summand by the ratio of the clipped sum to the unclipped sum, with value zero at zero. Call the resulting summand $`f_l^*(X,x,y)`$, incorporating the shift by $`u`$ and the requirement $`l\nmid d`$. Thus each root contributes at most $`L`$ summed over all its partners and

```math
0\le f_l^*(X,x,y)\le f(T_u x,T_u y).
```

At the target include $`1_{\mathcal H}1_{E_l}`$ and test only pairs with $`q\mid d`$ in this summand. By [the root identity](../mixed-neighbors/compare.md#2-the-changes-at-an-ordered-pair), integrating at the source with weights

```math
\frac1{A_T}a_{pq}1_{\{p\mid d\}} \tag{10}
```

and averaging the new residue gives the target integral with pair weights $`\sum_{q\mid d}\beta_q`$, where

```math
\beta_q=\frac1{A_T}\sum_p a_{pq}\frac pq,\qquad
m_T=\sum_q\frac{\beta_q}q
  =\frac1{A_T}\sum_{p,q}\frac{a_{pq}}p\left(\frac pq\right)^2
  \ge(1+\xi)^{-2}.
```

We have $`\max_q\beta_q=O_{\xi,m_0}(1/A_T)`$. The sums $`\sum_{q\mid d}\beta_q`$ and $`A_T^{-1}\sum_{p\in\mathcal P_T,\ p\mid d}1`$ differ in $`L^1(\nu)`$ on $`\mathcal B`$ from $`m_T`$ and one, respectively, by $`o_T(1)`$. This follows from [the variance bound](../finite-neighbors/transfer.md#2-restricting-the-tests) by pair domination. Thus the integral with (10) equals

```math
m_T\left\langle1_{\mathcal H}1_{E_l}
S_{f,L}^-(T_u X)\right\rangle+o_T(1). \tag{11}
```

The source pair necessarily belongs to $`\mathcal B`$. There we can bound the target summand including its width indicator by

```math
f_\xi(x,y,h)=\sup_{1\le t\le1+\xi}
1_{\mathcal H}(th)
f\big((t s_x-u,z_x,\text{mark}_x),
(t s_y-u,z_y,\text{mark}_y)\big)
```

with the arguments grouped as position and mark. These are measurable for the stated simple tests, using just interval tests on $`t`$. As $`\xi\downarrow0`$ they converge almost everywhere for $`\nu`$ to $`1_{\mathcal H}(h) f(T_u x,T_u y)`$ by nullity of the boundaries in width and time.

## 3. Conditional and empirical fractions

By [the exchange rule](../aligned-neighbors/alignment.md#3-positive-agreement-forces-full-agreement) we can use

```math
\Lambda'_i=t^{1/r_i}
\{w/q:w\in L_{i,p},\quad w\bmod q\in\mathcal L_{i,q}\}, \tag{12}
```

where $`L_{i,p}`$ is the preimage of the hyperplane at $`p`$ in the source lattice $`\Lambda_i`$, and $`\mathcal L_{i,q}`$ is its specified line at $`q`$. The needed directions at $`p,q`$ can be assumed defined. At $`l`$ we can assume definition is unchanged and the hyperplane transported as in [Alignment (4)](../aligned-neighbors/alignment.md#1-pair-measures-and-transport).

Indeed the frame errors cost $`o_T(1)`$ against (10) by domination of the prime weights. The excluded users of $`l`$ are a finite list on the sample. Any eventual sample assertion may be used after a further $`o_T(1)`$ error by the source replacement in §2 applied to the indicator of exceptions for some $`p\ge T`$, followed by dominated convergence for the unweighted pair count. All these errors precede any limits involving $`l`$.

For the tests in (12) with the transported hyperplane, use [Fresh choices §§1–2](../aligned-neighbors/fresh.md#1-a-single-factor) with radii $`\delta_i`$ in the respective factors, filling undefined directions for the fraction estimates. Say that an index is old if $`\lambda_1(L_{i,p})<\delta_i`$. For almost every frame sample and all sufficiently large $`p`$ we have the following bounds on fractions of $`q`$.

* If there is an old index $`i`$ it is unique, the fraction for $`E_l`$ is at most $`2B/(w_i l^{n-1})`$ and success requires for some line $`v`$ in this factor

```math
|b_v|<\delta_i,\qquad H_p(v)=H_l(v)=1. \tag{13}
```

  The latter requirement uses the actual defined hyperplanes on the successful exchanges.
* If no index is old, the fraction is at most $`4 B/l^n`$. For any fixed $`\eta>0`$ this improves to $`(1+\eta)B/l^n`$, except possibly when for some line $`v`$ in a rank-two factor

```math
1/(2\delta_*)\le |b_v|\le M,\qquad H_p(v)=1 \tag{14}
```

  for a fixed sufficiently large $`M=M(\eta,l,\lambda,I)`$. Here we use the defined directions at $`p`$.

Here are the details for the improved bound. When the last successive minimum of $`L_{i,p}`$ is $`o(p)`$, the single-factor probability conditional on the base, lattices and directions at $`p,l`$ is at most $`w_i/l+o(1)`$ by [the primitive estimate (11)](../aligned-neighbors/fresh.md#1-a-single-factor). This applies in ranks at least three since the second minimum tends to infinity and no first minimum is below its fixed $`\delta_i`$. We use the product of the minima comparable to $`p`$.

In rank two, if the first minimum $`a_1`$ is less than $`1/(2\delta_*)`$, the bound on the second coefficient in [the proof of (12)](../aligned-neighbors/fresh.md#1-a-single-factor) is

```math
\delta_i\sqrt{t}\,a_1 < 1.
```

Only the shortest line can contribute, with probability at most $`1/(q+1)`$. If $`1/(2\delta_*)\le a_1\le M`$ we have (14) for all sufficiently large $`p`$, since a bounded shortest vector is primitive in the ordinary lattice for such $`p`$. Indeed a lost factor must be $`p`$. Finally when $`a_1>M`$ the last minimum divided by $`p`$ is $`O(1/M)`$. The primitive estimate gives probability at most $`w_i/l`$ plus any prescribed positive error for sufficiently large $`M`$ and then all sufficiently large $`p`$. Otherwise a sequence with $`M,p\to\infty`$ would contradict that estimate, which uses only the covolume and the last minimum condition.

Multiply the bounds over the independent factors, choosing the errors small enough to leave room within $`1+\eta`$. For the two coarser bounds in the list, the same proof as in [Fresh choices §2](../aligned-neighbors/fresh.md#2-the-empirical-estimate) applies since the tuple and radii are fixed. For all the bounds, condition only on the base, ordinary lattices and direction pairs at $`p,l`$. The fresh trials at the different $`q`$ are independent and their number is $`\gg_{\xi,m_0}p/\log p`$. Hoeffding's inequality and summability thus give the stated empirical bounds.

## 4. Pairs without an old index

Insert (11) in the expression for $`P_N(f)`$ by dividing the integral with (10) by $`m_T`$. When no index is old we bound by the source pairs subject to $`p\mid d`$ using $`f_\xi`$. Multiplying by the improved fraction of §3 and using $`m_T^{-1}\le(1+\xi)^2`$, the contribution, apart from (14), is bounded in the upper limit in $`T`$ by

```math
(1+\xi)^2(1+\eta)\int_{\mathcal B} f_\xi\,d\nu. \tag{15}
```

Indeed use §2 to replace the normalized agreement count by one, and $`B/l^n`$ cancels against the weight leaving $`1/(A_N l)`$.

For (14) use the bound $`4B/l^n`$ and $`\|f\|_\infty`$. At each $`l`$ the remaining normalized count satisfies

```math
\limsup_T
\int_{\mathcal B}\frac1{A_T}
\sum_{\substack{p\in\mathcal P_T\\p\mid d}}
1_{\{\text{(14) holds at }p\}}\,d\nu
  \le \int_{\mathcal B}\sum_{v:\,|b_v|\ge1/(2\delta_*)}\rho_v\,d\nu. \tag{16}
```

To see this first restrict the number of lines of length at most $`M`$ in each factor to a fixed finite bound. The excluded samples cost at most their pair measure in the limit by replacing the normalized agreement count by one. On the restriction use the union bound over this finite initial segment of line indices and (8) to pass to the weak limit. Now remove the bound, using finiteness of the number of lines in each fixed ball. In particular the right side is independent of $`M,l,\eta`$ and the testing modulus. After averaging over $`l`$ the error contributed by (16) is at most the second term of (9) times $`(1+\xi)^2`$.

## 5. An old index

Fix the old index $`i`$ and use $`\mathcal V`$ for lines of this factor with $`|b_v|<\delta_i`$. The estimate here is a version of [Aligned Neighbors, Comparison §§2–3](../aligned-neighbors/comparison.md#2-the-bound-for-an-old-index). We include the argument to specify where clipping enters.

Use $`2B/(w_i l^{n-1})`$ and (13) in the source bound. There is a remaining coefficient at most $`4/(w_i A_N)`$ per $`l`$ and we must sum over $`v\in\mathcal V`$ with weights

```math
H_l(v)\,\frac{1}{A_T}
\sum_{p\in\mathcal P_T}H_p(v) \tag{17}
```

applied to the source contribution at each $`p`$. For a bound using all partners of each root together we can use $`L`$ per root. For a bound using pairs instead we can use $`\|f\|_\infty`$ per pair subject to $`p\mid d,\ l\nmid d`$. Indeed for each successful exchange at a root, the partners pulled back from the target are a subset of precisely these source partners, and all the relevant pairs are in $`\mathcal B`$.

Put $`C_N=\sum_{v\in\mathcal V}G_N(v)`$. In sample and width integration on the indicated range, without a pair count,

```math
\sum_{v\in\mathcal V}|G_N(v)-1|\longrightarrow0
  \quad\text{in }L^1 \tag{18}
```

by [the hyperplane calculation at (17)](../aligned-neighbors/comparison.md#2-the-bound-for-an-old-index). It uses the integrable Haar count of these lines. In particular $`C_N`$ is uniformly integrable.

For a cutoff $`M'`$ discard the event $`|\mathcal V|>M'`$ or $`C_N>M'`$ using the first bound on contributions. The intrinsic line tests and discard event can be used in the conditioning for the first intensity. Thus we pay at most $`2(D+e^{2R})cL`$ times the integral of (17) there, with its coefficient and sums. At each fixed $`N,l`$ we may replace the inner average $`G_T(v)`$ in (17) by one using (18) at $`T`$. Summing over $`l,v`$ then costs a constant times the integral of $`C_N`$ on the discarded event.

This tends to zero uniformly in $`N`$ as $`M'\to\infty`$.

On the retained event use the pair bound in (17). The extra restriction $`p\mid d`$ gives $`D_T(v)`$, and the restriction $`l\nmid d`$ is kept. Pass to the weak limit at fixed $`N,l`$ on the pair measure with at most $`\lceil M'\rceil`$ indices. After summing over $`l`$ the resulting upper bound is

```math
\frac{4\|f\|_\infty}{w_i}
\int_{\mathcal B} 1_{\{|\mathcal V|,C_N\le M'\}}
\sum_{v\in\mathcal V}\rho_v\big(G_N(v)-D_N(v)\big)\,d\nu.
```

The integrand after the constant is bounded by $`M'`$ and tends to zero in measure by (8). We can now let $`N\to\infty`$ and then $`M'\to\infty`$. This removes the old contribution in all the finitely many factors.

## 6. Limits and summation

At any fixed $`N`$ the old bounds in §5 after taking the upper limit in $`T`$ depend on the test only through $`L,\|f\|_\infty`$, with the fixed box. Thus we can take $`\eta\downarrow0`$ and $`\xi\downarrow0`$ at this stage in (15) and the error bound from (16), using bounded convergence on $`\mathcal B`$. The same bounds then apply to bounded nonnegative Borel tests on $`W_0^2`$. In fact approximate by the stated rectangle tests with no increase in supremum under the finite pair measure after the time translation.

These tests span a dense class in $`L^1`$ by generation of the product Borel field. At fixed $`N,\lambda`$ the weights in $`P_N`$ are bounded, and clipping changes an error in the sum by at most its original absolute size. Taking the remaining limits of §5 proves (9).

Finally $`P_N(f)\le LR`$ by (2). Integrate over the shifts and parameters of (3), using the reverse Fatou inequality in $`N`$, then take the upper limit in $`J`$. The error in (9) tends to zero uniformly over the averaging interval for $`\lambda`$. We have obtained the first term of (9), averaged over $`u,V`$ and divided by $`R`$. Sum this bound over pieces with weights $`\pi`$, justified on the left by the bound $`L`$ after all normalizations. On the right the projected laws sum to the original law given $`E`$ times $`dh/h`$. By [the invariant pair formula](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) this gives

```math
\mathbb E_E\int f\,d(\mu_Z\otimes\mu_Z)
```

since the product intensity is unchanged by every common time shift and the width interval has logarithmic length $`R`$. The bound holds for each fixed large $`R`$, proving the first line of (4).
