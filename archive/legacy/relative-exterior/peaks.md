# Fourier values at two large multiples

[Main statements](README.md)

## 1. The scale

Fix $`C>1`$ and $`0<\tau<1`$. Let $`H\to\infty`$, $`\log N/\log H\to\infty`$. We write $`A\lesssim B`$ for $`A\le B H^{o(1)}`$, and use $`\asymp_*`$ for inequalities of this kind in both directions. All losses are uniform. In particular $`A\gtrsim N`$ can require far more elements than a bound $`N^{1-o(1)}`$.

Let $`V_i`$ be integer sets in $`[-NH^C,NH^C]`$, with $`|V_i|\le N`$ and fixed coefficients $`|f_i|\le1`$. Write $`F_i(t)=N^{-1}\sum_{v\in V_i} f_i(v)e(vt)`$, with $`e(x)=\exp(2\pi i x)`$. Let $`R_{m,n}=\max(|m|,|n|)/\gcd(m,n)`$ for nonzero integers.

**Theorem.** There exists $`\delta=\delta(C,\tau)>0`$ such that the set of angles $`\theta`$ admitting

```math
1\le |m|,|n|\le H,\qquad R_{m,n}\ge H^\tau,\qquad
\min(|F_1(m\theta)|,|F_2(n\theta)|)\ge H^{-\delta}
```

has probability Haar measure at most $`(H/N)H^{-\delta}`$ for all sufficiently large $`H`$. Equivalently one can require this for $`N\ge H^{C'}`$ with a sufficiently large fixed $`C'=C'(C,\tau)`$. The equivalence follows by taking $`C'`$ to infinity on a hypothetical sequence of failures. Coefficients and families of sums of subpower size are allowed after decreasing the exponent.

We prove this by strengthening the weighted row argument when more angles are present. This replaces the use of the interval-product inverse in [paired peaks](../paired-peaks/README.md), where the multiplier scale had a fixed positive exponent in $`N`$.

## 2. Two versions of the row estimate

Take $`N_0=H^{\omega(1)}`$, $`N_0\le Y\le N_0 H^C`$ and $`H^\tau\le L\le H^C`$. The theorem and Fourier corollary of [spectral rows](../spectral-rows/README.md#1-statement) hold with the following convention. The linear scale is $`N_0`$ and all exponent losses are powers of $`H`$. In particular
$`|S|\gtrsim Y/(N_0L)`$, $`|E_s|\gtrsim L`$, the multiplicities cost $`H^{o(1)}`$ and the near-return lower bound is $`\gtrsim N_0`$. A weight of size $`\lesssim 1`$ and total mass $`\lesssim N_0`$ suffices by rescaling. The output is weight $`\gtrsim N_0`$ on a centered progression of rank at most two and volume $`\lesssim N_0`$, or the analogous translated conclusion for Fourier magnitudes $`\gtrsim1`$.

Here are details of the scale change, including a second variant. Keep $`N_0`$ as the normalizing mass in the kernel proof of the Fourier corollary. In [row §§2–4](../spectral-rows/README.md#2-a-lattice-fact) take $`0<\eta<\min(1,\tau)`$ and replace every $`N^{\pm\epsilon_j}`$ by $`H^{\pm\epsilon_j}`$. The stopping argument uses
$`|A_0|\le3N_0H^C`$ and $`|A_j|\gtrsim N_0`$. Hence it stops before a fixed number of steps with $`\sum_{j}\epsilon_j>C+1`$.
At stopping, $`r\epsilon=\eta/1000`$. Use $`M_i>H^{3\epsilon}`$ as the cutoff for long axes. The kernel frequency interval has length $`\asymp_* L`$ with $`L H^{-\epsilon}\to\infty`$. Equations (8)–(9) there give $`q_s\lesssim H^\epsilon`$, $`w(P_1)\gtrsim N_0 H^{-3r\epsilon}`$, $`U\ll_r Y`$, and
$`\|q_s u_i s\|\lesssim H^{2\epsilon}/(L M_i)`$. All these conclusions precede any use of the multiplicity condition.

Put $`B=L H^{-3\epsilon}`$. The angle separation argument of [row §5](../spectral-rows/README.md#5-growth-through-the-multiplier-scale) gives

```math
|S_3|\gtrsim |S|H^{-(3r+1)\epsilon},\qquad
|P_B|\lesssim Y L H^\epsilon/|S_3|
  \lesssim N_0 B^2 H^{(3r+8)\epsilon}
```

on a common $`q`$. With $`\Delta=(6r+8)\epsilon`$ we have $`H^{2\Delta}=o(B)`$ and (11) gives at most one exceptional orthogonalized length exceeding $`B`$. The projection in [row §6](../spectral-rows/README.md#6-the-two-possible-ranks) therefore gives the same volume bound $`N_0H^{(33r+48)\epsilon+o(1)}`$ if one length exceeds $`B`$. Otherwise the occupied frequency bins give $`U/g\lesssim N_0 H^{(3r+3)\epsilon}`$, where $`g=\gcd(u_i)`$. This proves the stated changes by letting $`\eta`$ decrease sufficiently slowly.

**Variant with additional angles.** Suppose instead $`|S|\gtrsim Y/N_0`$ and the angles are separated by $`1/(YL)`$, with the same near-return hypothesis and no restrictions involving $`E_s`$. Then a centered progression of **rank one** suffices.

Indeed this separation directly gives the overlap bound in the Parseval step. We now have $`|P_B|\lesssim N_0 B H^{(3r+5)\epsilon}`$. Thus (11) gives

```math
\prod_{i=1}^{t-1}\min(B,\max(1,\ell_i))\lesssim H^\Delta=o(B),
```

so every length is below $`B`$. As in the first case of row §6, integer orthogonality forces the nearest integer vector $`z`$ to be parallel to $`u`$. Consequently $`\|qg s\|\lesssim g H^{2\epsilon}/(UL)`$ for every $`s\in S_3`$. By separation, counting on the $`qg`$ inverse branches gives

```math
(Y/N_0)H^{-(3r+1)\epsilon}\lesssim |S_3|
  \lesssim qg+YgH^{2\epsilon}/U
  \ll_r YgH^{2\epsilon+o(1)}/U.
```

This gives the same bound for $`U/g`$ as before, and $`P_1\subseteq g[-tU/g,tU/g]`$ proves the variant.

## 3. The summed squares

Suppose $`H^\tau\le R\le 2H`$ and

```math
\sum_{m,n\le H:\ R/2< R_{m,n}\le R}
\int |F_1(m\theta)F_2(n\theta)|^2\,d\theta
\gtrsim H/N, \tag{1}
```

using positive multipliers. We show that a common step $`g`$ exists for which a translate of $`g[1,NH^{o(1)}]`$ captures $`\gtrsim N`$ labels in each list. The translates may differ. For this assertion only, the coefficients in the Fourier sums can also depend on their respective multiplier.

We record the replacement for pointwise divisor bounds at the label scale. For $`x\ne0`$ let $`T(x)`$ count positive divisors through $`H^D`$ with $`D`$ fixed. For every fixed $`k`$,
$`\sum_{1\le x\le NH^D}T(x)^k\lesssim NH^D`$
by [the divisor moment estimate](../speed-energy/README.md#1-a-harmless-deletion). Thus for any fixed $`a,b`$ with $`0\le a\le b`$ and any fixed $`\sigma>0`$,

```math
\sum_{1\le |x|\le NH^D:\ T(x)>H^\sigma} T(x)^a
  \le H^{-\sigma k}\sum_{1\le |x|\le NH^D}T(x)^{k+\lceil b\rceil}
  \le NH^{-100}
```

for $`k`$ large enough. We may take $`\sigma\to0`$ sufficiently slowly and keep the last bound for finitely many applications.

Use $`D=C+4`$. Set $`w_i(x)=N^{-1}\#\{(v,v')\in V_i^2:v-v'=x\}`$ and $`U_i(k)=\sum_{r\le R} w_i(rk)`$ for $`k\ge1`$ and positive integers $`r`$. Then $`\sum_k U_i(k)\lesssim N`$ by the tail bound and $`w_i\le1`$. The expansion of (1) as in [paired peaks §2](../paired-peaks/README.md#2-a-quantitative-inverse-for-the-summed-squares) gives $`\sum_k U_1(k)U_2(k)\gtrsim RN`$, since the zero differences contribute $`O(HR/N^2)`$. Keep only $`k`$ with both $`U_i(k)\gtrsim R`$, choosing the subpower cutoff small enough to retain half that bound. Put $`w(k)=U_2(k)/R`$ there and zero elsewhere. Thus $`0\le w\le1`$, $`\sum_k w(k)\lesssim N/R`$, and $`\sum_k w(k)U_1(k)\gtrsim N`$.

Let $`L=\lfloor R\rfloor`$, $`N_0=N/R`$, and put
$`r_*(x)=\sum_k w(k)\sum_{1\le|j|\le L}{\mathbf1}_{x=jk}`$. It has mass $`\lesssim N`$, and $`r_*(x)\le T(x)`$ on its nonzero support. The same tail bound gives $`\sum_x r_*(x)^2\lesssim N`$. With $`S(t)=\sum_{v\in V_1} e(vt)`$ we obtain

```math
N^2\lesssim\int\widehat r_*(t)|S(t)|^2\,dt
  \le \|\widehat r_*\|_4\|S\|_{8/3}^2
  \le \|\widehat r_*\|_4 N^{5/4}.
```

Here $`\widehat r_*(t)=\sum_x r_*(x)e(xt)`$. Consequently $`B(t)=\widehat r_*(t)/N`$ satisfies
$`\int |B|^4\gtrsim 1/N`$, $`\int |B|^2\lesssim1/N`$, and $`\|B\|_\infty\lesssim1`$. There is a set of measure $`\gtrsim1/N`$ with $`|B|\gtrsim 1`$. On this set, $`\gtrsim N_0`$ weight of $`w(k)`$ has $`\|kt\|\lesssim1/L`$ by the geometric sum bound $`|\sum_{1\le |j|\le L}e(jkt)|\ll\min(L,\|kt\|^{-1})`$.

Take $`Y=2NH^C`$. A maximal $`1/(YL)`$-separated subset of that set has size $`\gtrsim Y/N_0`$. The variant of §2, increasing $`C`$ and decreasing $`\tau`$ there if necessary, yields $`g`$ and $`\gtrsim N_0`$ weight on $`g[1,N_0H^{o(1)}]`$. Each such $`k`$ in the support gives $`\gtrsim R`$ to both $`U_i`$. Replacing $`rk`$ by $`x`$ and using the divisor tail bound once more gives
$`\sum_{x\in g[1,NH^{o(1)}]}w_i(x)\gtrsim N`$
for both lists. Fixing a suitable $`v'`$ in each list proves the claim.

## 4. The event estimate

Assume the theorem fails. By taking a sequence with $`\delta\downarrow0`$ and fixing signs we have positive multipliers witnessing the event with threshold $`H^{-o(1)}`$ on a set of measure $`\gtrsim H/N`$. Put $`\xi=\tau/10^4`$. In each list greedily remove translated progression pieces of length at most $`NH^\xi`$, with at least $`NH^{-\xi^2}`$ remaining labels. A residual sum cannot have size at least half the given threshold at the corresponding witness multiplier on half the event for either list. More precisely, if this occurred even on a quarter of the event, that residual and the other full sum would satisfy (1) for a dyadic $`R`$, contradicting §3. Discard also witnesses with a multiplier below $`H^{1-\xi}`$, at cost $`\lesssim(H/N)H^{-\xi}`$ by Parseval on the full sum.

Thus on a set of measure $`\gtrsim H/N`$ there are two removed pieces whose Fourier magnitudes are each at least $`H^{-2\xi^2}`$. There are at most $`H^{2\xi^2}`$ pairs of pieces. Each step is at most $`H^{C+\xi^2+o(1)}`$ by the number of distinct labels it contains and the label range. We can now use [paired peaks §§3–5](../paired-peaks/README.md#3-removing-progression-pieces), leaving $`N`$ as the linear length and replacing all exponent losses by powers of $`H`$. For clarity we give the bounds after this replacement.

Write the steps as $`ga,gb`$ with $`\gcd(a,b)=1`$, and $`m=dr,n=ds`$ with $`\gcd(r,s)=1`$. Partition $`\max(r,s)`$ dyadically as before, so $`d\le 2H/R`$ and $`\min(r,s)\ge R H^{-\xi}/2`$. A polynomial sum after translation and step removal of degree at most $`NH^v`$ needs $`O(H^{v+7\xi^2})`$ arcs of radius $`1/N`$ to cover its large values, by differentiation and Parseval. The measure of a pair of conditions $`\|u y-\beta\|,\|v y-\beta'\|\le1/N`$ for positive integer multipliers is $`O(N^{-2}+\gcd(u,v)/(N\max(u,v)))`$ by counting inverse branches.

When $`A=\max(a,b)\ge H^{100\xi}`$, discard $`\gcd(a,n)`$ or $`\gcd(b,m)`$ at least $`H^{10\xi}`$. Since $`a,b`$ are polynomial in $`H`$, the divisor bound and Parseval on the corresponding piece charge $`\lesssim(H/N)H^{-10\xi+4\xi^2}`$. On the remainder $`\gcd(ar,bs)\le H^{20\xi}`$. At each pair of arc centers take $`y=dg\theta`$, $`u=ar,v=bs`$ and sum over $`O(HR)`$ triples $`d,r,s`$. Since $`\max(ar,bs)\ge A R H^{-\xi}/2`$, this costs $`O((H/N)(R/N+H^{-79\xi}))`$ before the $`O(H^{2\xi+14\xi^2})`$ pairs of centers.

When $`A<H^{100\xi}`$ absorb $`a,b`$ into the polynomial degrees, leaving $`O(H^{204\xi})`$ center pairs. At each pair use $`u=r,v=s`$. If at most $`R^2H^{-500\xi}`$ pairs satisfy $`\|s\beta-r\beta'\|\le2R/N`$, the cost is $`O((H/N)H^{-500\xi})`$. Otherwise the [filling lemma](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) applied to a horizontal and a vertical fiber of size at least $`R H^{-500\xi}`$ gives $`q,q'\le H^{501\xi}`$ with
$`\|q\beta\|,\|q'\beta'\|\le 8 H^{501\xi}/N`$. Indeed all multiples up to $`\lfloor R\rfloor`$ are within $`4R H^{501\xi}/N=o(1)`$ of integers, hence their nearest integers progress linearly. Now $`\|qq'ry\|,\|qq'sy\|\le9 H^{1002\xi}/N`$. Since $`R H^{1002\xi}/N=o(1)`$ and $`(r,s)=1`$, the nearest integer pair is a multiple of $`(r,s)`$. Thus $`\|qq'y\|\le18 H^{1002\xi}/(RN)`$ independently of the pair $`r,s`$. Summing over $`d`$ costs $`O((H/N)H^{-2\tau+1002\xi})`$. All these bounds save a fixed power after summing over centers, pieces and dyadic scales, a contradiction.
