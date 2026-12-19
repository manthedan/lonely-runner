# Rational sampling

## 1. Two estimates

Use the data and retained portions of [Projected sampling §§1–3](projected.md#1-proposition). Keep its $`K`$ and $`A_0`$ with $`K A_0^2\asymp_* H^3`$. Work on one rational band, with

```math
q\asymp Q,\quad |u|\asymp U\ge1,\quad
t=a/q+u/(NH),\qquad P=QU\lesssim H^2.
```

Allow also bounded $`u`$ for $`U=1`$. As there, an assignment of a representative to a band uses its whole retained portion, with the real window enlarged by a bounded additive amount. A bounded band can always be treated by the translation of [Blocks §1](blocks.md#1-arithmetic-of-the-lifts).

**First estimate.** For $`P\ge H^{1+\lambda_0}`$ with $`\lambda_0>0`$ fixed, assume that on the retained portions under consideration the scalar sum in (3) of Projected sampling satisfies $`|V|\gtrsim1`$. For each such $`q`$ there are at most $`\lesssim H P^{3/8}`$ representatives assigned to its band.

**Second estimate.** It is impossible to assign $`\gtrsim K`$ of the representatives to the band using $`\lesssim K^2/P^2`$ different denominators. Use the condition of the first estimate whenever $`P\ge H^{1+\lambda_0}`$ for some fixed $`\lambda_0>0`$.

For each $`q`$ the assigned portions are disjoint, and each has $`du`$ measure $`\gtrsim1`$. Indeed the cells are disjoint, the representative portions have relative measure $`\gtrsim1`$ and the rational windows at this one denominator are disjoint since $`P\ll NH`$. In the second estimate we assign just one fraction per representative even if several are available.

To prove the first estimate, apply [Blocks](blocks.md) on the scalar list with $`b_0=B=1`$. Pass to a subsequence with $`U`$ either subpower or growing as a fixed positive power up to subpowers, as we shall also do below. If $`U\lesssim1`$, the principal contribution is $`\lesssim H/q`$, negligible by the assumed power gap. Otherwise the low real frequencies of that character are negligible. Hence by (4) of Blocks and Plancherel, for each $`d\mid q`$ the squared integral summed over reduced numerators after removing these terms is

```math
\lesssim d L (r U)^{3/8} E_r\lesssim H P^{3/8}
```

by its (2), since $`r=q/d,\ L=H/d`$. The factor $`d`$ bounds the lift multiplicity. Sum the subpower many choices of $`d`$ and use the lower bound for $`|V|`$ on each of the portions. This proves the first estimate.

## 2. A principal obstruction

Suppose the assignment of the second estimate exists. Use $`\log_H`$ exponents along subsequences with limits

```math
K\asymp_* H^k,\qquad P\asymp_* H^p.
```

In particular $`0\le k,p\le2`$. We estimate the $`X`$ output in squared norm integrated on the assigned portions in $`du`$ and summed over their allowed lifts $`J(t)`$. Its size in this squared norm is $`\gtrsim H^3`$.

Use (1) of Blocks for the $`X`$ list with $`b_0=b`$. There are subpower many $`B`$ and $`s`$, and subpower many choices of $`d`$ at each $`q`$. As the lift classes for $`B`$ are disjoint, first choose a common $`B`$ such that the original $`X`$ output on the allowed lifts in this class has norm $`\gtrsim A_0`$ at each point of a set of total $`du`$ measure $`\gtrsim K`$. Retain just this set. In particular the original $`Y`$ output on these same lifts has norm $`\gtrsim A_0`$ there by the defining condition on $`J(t)`$. We may next select common $`s`$ and a dyadic size $`D\asymp_* H^\beta`$ of $`d`$. For the test with these parameters we sum squared norms over $`d`$ in this range. These selections suffice by Cauchy with subpower loss. We likewise select one sign and term of the separation in §1 there.

We first exclude the possibility that on a set of total $`du`$ measure $`\gtrsim K`$, for these parameters the $`X`$ principal term at $`U\lesssim1`$ has lift norm $`\gtrsim A_0`$ for some $`d`$ at each point. Here lift norm is the square root of the sum of squares over the indicated lifts. Use the full lifts in upper bounds. Only the case $`U\lesssim1`$ is at issue by [Blocks §5](blocks.md#5-individual-transformed-inputs).

At a denominator in use choose $`d`$ maximizing the bound of (9) there, and a divisor $`\ell\mid A`$ maximizing $`\ell\mu_\ell`$ in that bound. Thus the square of the lift norm is

```math
\lesssim B\left(\frac{H\ell\mu_\ell}{BQ}\right)^2.
```

Each $`q`$ carries $`\lesssim Q`$ real measure, and for fixed $`\ell`$ there are $`\lesssim Q(\ell,B)/\ell`$ such $`q`$, since $`\ell\mid Bq`$. By summation,

```math
H^3\lesssim H^2\sum_\ell \ell\mu_\ell^2\,\frac{(\ell,B)}B
  \lesssim H^3. \tag{1}
```

Here $`\sum_\ell\mu_\ell\lesssim1`$ and $`\ell\mu_\ell\lesssim H`$. Also $`(\ell,B)\lesssim1`$ whenever $`\mu_\ell\ne0`$ by the hypothesis $`(x,b)\lesssim1`$. Consequently $`B\lesssim1`$. We may restrict to $`\ell\mu_\ell\asymp_* H`$ retaining $`\gtrsim K`$ measure. Indeed terms below $`H`$ by any fixed power cost a fixed power saving in (1), and we diagonalize. For these $`\ell`$ we have

```math
\ell>H N^{\epsilon/2}. \tag{2}
```

Otherwise $`\ell\gtrsim H`$ and hence $`x/\ell\le N^{1+\epsilon}`$ on those multiples. The grid bound in (1) of Projected sampling would give $`\ell\mu_\ell\le H N^{-\epsilon/2}`$.

The number of these denominators is $`\lesssim Q/H`$, by summing $`Q(\ell,B)/\ell\lesssim Q\mu_\ell/H`$. The lift norm upper bound is $`\lesssim H^2/Q`$. Thus

```math
K\lesssim Q^2/H,\qquad
H^3/K\asymp_* A_0^2\lesssim H^4/Q^2.
```

It follows that $`K\asymp_*Q^2/H`$, so $`Q\lesssim H^{3/2}`$. There are $`\gtrsim Q/H`$ denominators each with $`\gtrsim Q`$ assigned measure. Here $`Q\gtrsim\ell`$ by $`B\lesssim1`$.

Apply the same arithmetic split to the $`Y`$ list at one such denominator. Each $`y`$ has

```math
(y,Bq)\lesssim Bq/\ell
```

since some $`x`$ is divisible by $`\ell`$ and $`(x,y)\lesssim1`$. Thus the principal term in (9) of Blocks is $`\lesssim H/\ell`$, uniformly over the choices in the $`Y`$ split. The nonprincipal squared norm at this denominator summed over all lifts in the class and all reduced numerators is $`\lesssim QH`$. Indeed by (5) of Blocks applied to each term this norm is at most a subpower times

```math
d_Y A_Y E_{A_Y}\lesssim QH,
  \qquad A_Y=Bq/d_Y.
```

Here $`d_Y`$ is the multiplier gcd on that list and the input bound follows from (2) there. This does not need a lower size condition on $`y`$. Using the retained $`Y`$ norm, we obtain

```math
H^3\lesssim(Q/H)QH.
```

Therefore $`Q\asymp_* H^{3/2}`$.

The scalar sum is $`\gtrsim1`$ on the assigned portions by hypothesis. Use $`r=q/d_Z`$ for its reduction with multiplier gcd $`d_Z`$. By (5), (9) and the trivial multiplier estimate of Blocks, at each of our denominators there is such an $`r`$ with

```math
Q\lesssim d_Z\min(r,(H/d_Z)^2) E_r.
```

Indeed there are subpower many possible $`d_Z`$ and the principal contribution is $`\lesssim H/q`$. Thus $`E_r\gtrsim1`$ and $`r\gtrsim(Q/H)^2\asymp_* H`$. Use one dyadic size $`R`$ of $`r`$ retaining $`\gtrsim Q/H`$ denominators. By (2) of Blocks there are $`\lesssim1+R^2/N`$ distinct $`r`$, each dividing $`\lesssim Q/R`$ of the denominators. Hence

```math
R/H\lesssim1+R^2/N.
```

As $`R\lesssim H^{3/2}`$ and $`\nu>14/5`$, this gives $`R\asymp_*H`$. There are just subpower many $`r`$ left.

Fix one such $`r`$ retaining $`\gtrsim Q/H`$ denominators. Each $`Bq`$ is now a multiple both of $`\ell`$ and of $`r`$. Thus

```math
\frac QH\lesssim
\sum_\ell\frac Q\ell\,\frac{(\ell,r)}r
  \lesssim \frac QH\sum_\ell \mu_\ell\,\frac{(\ell,r)}r.
```

It follows that $`\sum_\ell\mu_\ell\gtrsim1`$ over some of these $`\ell`$ with $`r/(\ell,r)\lesssim1`$. By the divisor bound a subpower fraction of the labels $`x`$ are divisible by a common $`(\ell,r)\asymp_*H`$. Their quotients are $`\lesssim N`$, contradicting the second hypothesis of (1) of Projected sampling. This excludes the principal obstruction.

## 3. A reduction to smaller character multipliers

By the pointwise triangle inequality we may retain one selection of $`s,D`$, sign and separated term as above, with

```math
\left(\sum_{\text{lifts in class}}
  |G_{q,d}(w,u)|^2\right)^{1/2}\gtrsim A_0 \tag{3}
```

at each point in a set of total measure $`\gtrsim K`$. Here choose one $`d`$ at each point. If $`U\lesssim1`$ we may replace the expression in (3) by its nonprincipal part. Indeed otherwise the obstruction of §2 would occur, by summing over the subpower many choices at each point and then selecting common parameters. If $`\beta=1`$, there are subpower many multipliers for each $`d`$, so the full term in (3) before removing the principal contribution has norm $`\lesssim H^{1/2}N^{-\epsilon/2}`$ by (8) of Projected sampling and $`(m,b)\lesssim1`$. Thus this case is already excluded as $`A_0\gtrsim\sqrt H`$.

Write

```math
l=1-\beta>0,\qquad L\asymp_*H^l,\qquad
A U\lesssim H^{l+p}.
```

We give a useful way to remove large spectral values from (3). Use a number $`\gamma\ge0`$ with $`\gamma<l`$ and define the exceptional set by

```math
|\lambda|>L H^{-\gamma/2}
```

within the cutoff of [Blocks §3](blocks.md#3-characters-and-the-real-frequency). Use only the retained characters of (3) when $`U\lesssim1`$. For $`U`$ growing as a fixed positive power, use all characters except the low real frequencies of the principal one, whose output is negligible.

Choose positive integers $`j,j_1`$ with $`jl\ge l+p,\ j_1l\ge p-\beta`$. The total exceptional character-frequency measure is $`\lesssim H^{j\gamma}`$ by (6) of Blocks, and the measure in each coset for $`A_1=(A,q)`$ is $`\lesssim H^{j_1\gamma}`$ because $`A_1 U\lesssim H^{p-\beta}`$. By (4) and (8) there, every spectral entry on this set contributes in absolute value per unit Fourier measure at most

```math
\lesssim \frac{|\lambda|}{\sqrt{fU}}
  \lesssim L^{4/3}|\lambda|^{-5/3}
  \lesssim H^{-l/3+5\gamma/6}.
```

Here $`f`$ is the conductor. In one fiber the cosets are orthogonal as in §5 there. Hence the exceptional contribution to the lift norm is

```math
\lesssim\sqrt B\,
H^{-l/3+5\gamma/6+(j+j_1)\gamma/2}. \tag{4}
```

The same bound holds for any subset of this exceptional set. In particular we may use a sufficiently small fixed $`\gamma>0`$ at a cost negligible in (3), since $`A_0\gtrsim\sqrt H`$. We will use a larger $`\gamma`$ only with a strict margin in (4).

Consider first the direct squared norm estimate on the remaining output. Its sum over all $`q,d`$ with our parameters is at most

```math
\lesssim D^2 H\min\big(H^{2l-\gamma},H^{l+3(l+p)/8}\big)
\big(1+H^{2(p-\beta)-\nu}\big). \tag{5}
```

Indeed each lift costs at most $`d`$ in squared norm, and at fixed $`r=q/\delta`$ there are $`\lesssim D`$ possible $`q,d`$ as $`s`$ is fixed. Apply (2) of Blocks with $`C=B/s`$ and $`R\asymp_* Q/D`$, using $`U\ge1`$. The multiplier bound uses both our cutoff and the hybrid estimate.

The lower bound from (3) is $`\gtrsim H^3`$. Since (4) permits a small fixed positive $`\gamma`$, (5) implies both

```math
2(p-\beta)>\nu,\qquad
19p-11\beta\ge5+8\nu. \tag{6}
```

## 4. A bound using the number of denominators

We now show

```math
3k\ge 2p+\nu. \tag{7}
```

This step uses the hypothesis of $`\lesssim K^2/P^2`$ different denominators. Suppose to the contrary there is a strict gap in the other direction. Use sufficiently small fixed $`\gamma>0`$ in (4), depending on that gap and $`l`$.

At each point in (3) use a unit vector in its lift coordinates testing the remaining output, scaled by $`1/\sqrt K`$, and extend by zero. This gives functions $`a_{q,d}(w,u)`$ on the units modulo $`Bq`$ and positive reals, with

```math
\sum_{q,d}\|a_{q,d}\|_2^2\lesssim1,\qquad
  \sup_{a,u}
  \left(\sum_{w\equiv a/g\bmod q}|a_{q,d}(w,u)|^2\right)^{1/2}
  \lesssim 1/\sqrt K.
```

The integral pairing with the remaining output, summed over $`q,d`$, is $`\gtrsim H^{3/2}`$. The total support in the scalar coordinates has measure $`\lesssim K`$ by the disjointness of the original cells and choice of a single denominator and $`d`$ per point.

Move the spectral cutoff and deletions onto the test functions at modulus $`Bq`$, using the characters lifted from $`A`$ for the deletions. This is exact since the full output of the operator $`T`$ from Blocks lifts from $`A`$. Call the resulting functions $`a'_{q,d}`$. The total squared norm bound remains valid, and throughout $`u\asymp_* U`$ the second bound becomes

```math
\left(\sum_{w\equiv a/g\bmod q}|a'_{q,d}(w,u)|^2\right)^{1/2}
  \lesssim H^{j\gamma}/\sqrt K. \tag{8}
```

For detail, the smooth cutoff alone is convolution on the logarithmic line with a kernel of bounded integral norm. The real normalization factors cost subpowers in this annulus since the original input is supported on $`u\asymp_* U`$. The deleted sets have total character-frequency measure $`\lesssim H^{j\gamma}`$, including at most a subpower extra for the principal term. Their kernel on this annulus against the support is bounded by $`\lesssim H^{j\gamma}/(\varphi(B q) U)`$, by the unit normalization and the two logarithmic half-powers. Sum the original absolute values first on each fiber by Cauchy, then over at most $`q`$ numerators and a length $`\lesssim U`$ interval. Taking the output norm on one fiber costs at most another $`\sqrt B`$, proving (8).

Pair now against the full $`T F_A`$. Its input contains the smooth annular cutoff on $`v`$, so the only relevant $`u=vL/n`$ for $`a'`$ are in the annulus of (8). Use Cauchy on the $`X`$ label weights, completing the sum of squares over all integer $`x`$ against a smooth nonnegative majorant $`\Psi(x/(N b))`$ equal to one on the support. Use support and all fixed derivatives bounded by subpowers in this normalization. The result is

```math
H^3\lesssim b\,\mathcal G,
```

where $`\mathcal G`$ is the completed dual squared norm averaged with factor $`1/(N b)`$.

Explicitly, replace $`F_A(w,v)`$ in the full pairing by

```math
\rho(v/U)e\big(x(w/A\pm v/(N b))\big),
```

and take the completed average of the squared absolute value of this pairing. This defines $`\mathcal G`$. The factor $`b`$ above comes from $`\sum_x |f_x/N|^2\lesssim1/N`$.

Expand the square. Its two frequencies have the form

```math
\alpha\pm v/(N b),\qquad
\alpha=nw/A=m w/(Bq),\qquad v=nu/L=m u/H,
```

and the analogous primed expression. First take $`\alpha=\alpha'\bmod1`$. The fractions are reduced, so $`A=A'`$ and their numerator classes agree. After grouping the test functions by this $`A`$ and applying the adjoint of the lifted $`T`$, we have the squared integral kernel on $`v,v'`$ bounded by

```math
\lesssim(1+|v-v'|)^{-2}
```

by Poisson summation in $`x`$, since $`|v|,|v'|\lesssim U\ll N`$. Integration thus costs at most a subpower times the sum of the grouped adjoint squared norms. For each $`q,d`$ the adjoint output norm is at most

```math
\lesssim\sqrt d\, L H^{-\gamma/2}\|a_{q,d}\|_2.
```

Indeed the lift adjoint contributes $`\sqrt d`$ at most, the surviving characters on modulus $`A`$ have multiplier bounded as stated, and multiplication by $`\rho`$ costs at most a subpower. This uses Plancherel on the whole real line after the logarithmic change, before imposing the input cutoff. At each $`A`$ there are $`\lesssim D`$ choices of $`q,d`$. Hence grouping by Cauchy gives the total equal-fraction bound

```math
\lesssim D^2(H/D)^2 H^{-\gamma}
  =H^{2-\gamma}. \tag{9}
```

For unequal fractions, Poisson summation and smoothness allow us to restrict to

```math
\left\|\alpha-\alpha'\ \pm (v-v')/(N b)\right\|
  \lesssim 1/(N b)
```

at negligible cost, with a sufficiently large subpower factor chosen by diagonalization. All remaining variables and masses have polynomial bounds. For fixed $`q,q',d,d',m,m'`$ we must therefore have

```math
0<\|m a/q-m'a'/q'\|\lesssim U/N. \tag{10}
```

In fact multiplication of the rational part by $`b`$ gives the indicated difference modulo one. If that difference were integral, the distinct lifted fractions would be at distance at least $`1/b`$, which is impossible.

There are $`\lesssim q q' U/N`$ numerator pairs satisfying (10). To see this, allow all numerators. The difference map into the circle has finite cyclic image with uniform fibers, and the fraction of its image in the given interval **excluding zero** is $`O(U H^{o(1)}/N)`$ even when the interval is shorter than the spacing. For fixed $`a,a'`$ the lifts can only realize one value of $`\alpha-\alpha'`$ modulo one this close to zero. At each fixed first lift there are at most $`(m',b)\lesssim1`$ second lifts realizing it, and conversely. Thus Cauchy on the fibers and (8) cost $`\lesssim H^{2j\gamma}/K`$ for each $`u,u'`$. Moreover $`v-v'`$ then lies in a fixed interval of subpower length, so the real integration costs $`\lesssim U`$ since $`m,m'\asymp_* H`$.

Sum over the $`\lesssim H^2`$ multiplier pairs, the subpower choices of $`d,d'`$ per denominator pair, and the assigned denominators. This bounds the unequal-fraction contribution by

```math
\lesssim H^{2+2j\gamma}\,\frac{P^2}{K N}
  \left(\frac{K^2}{P^2}\right)^2
\asymp_* H^{2+2j\gamma+3k-2p-\nu}.
```

For sufficiently small $`\gamma>0`$ this and (9) contradict $`\mathcal G\gtrsim H^2`$. This proves (7).

## 5. Concentration of scalar energy

By (6), (7) and $`k\le2`$ we now have

```math
\frac{5+8\nu}{19}\le p\le 3-\nu/2,\qquad
  \frac{2p+\nu}3\le k\le2. \tag{11}
```

In particular $`p>1`$, so $`|V|\gtrsim1`$ throughout the assigned portions. Use the subset retained for (3). Split $`V`$ by (1) of Blocks, again removing the principal part if $`U\lesssim1`$, at negligible cost by $`p>1`$, or its negligible low real frequencies otherwise. On total measure $`\gtrsim K`$ we can select terms with absolute value $`\gtrsim1`$, with one common translated sign and separated term if used, and a common dyadic size of the multiplier gcd

```math
d_Z\asymp_* H^{\beta_Z}.
```

One $`d_Z`$ suffices per point. Put

```math
L_Z=H/d_Z,\qquad r_Z=q/d_Z,\qquad
R_Z=H^{p-\beta_Z}\asymp_* r_Z U.
```

As in (5), but using only the hybrid bound and $`b_0=1`$, we get

```math
k\le1+\beta_Z+\tfrac38(p-\beta_Z)
  +\max(0,2(p-\beta_Z)-\nu).
```

The branch $`2(p-\beta_Z)\ge\nu`$ would give $`41p\ge32\nu-24`$ by (11), impossible since $`p\le3-\nu/2`$ and $`\nu>14/5`$. Thus

```math
2(p-\beta_Z)<\nu,\qquad
\beta_Z\ge (7p+8\nu-24)/15.
```

Consequently $`p+\beta_Z\ge2`$, since $`22p+8\nu>54`$ by (11) and $`\nu>14/5`$. In particular $`R_Z\gtrsim L_Z^2`$.

For the distinct $`r_Z`$ the scalar input energies sum to $`\lesssim1`$ by (2) of Blocks. Select a dyadic size

```math
E_{r_Z}\asymp_* H^{-\sigma}
```

retaining total measure $`\gtrsim K`$. Here $`\sigma\ge0`$, and the energies needed are at least an inverse power by the lower bound on the output and the polynomial multiplier and lift bounds. For precision one may drop all energies below any sufficiently small fixed inverse power by summing those squared norm bounds. There are now at most $`\lesssim H^\sigma`$ distinct $`r_Z`$. We claim

```math
\sigma\le 2-k=:\Delta. \tag{12}
```

Take $`\eta>0`$ arbitrarily small and split the scalar multiplier at

```math
|\lambda|=L_Z H^{-\sigma/2+\eta}.
```

Above this threshold, (6) of Blocks with $`j=2`$ and $`A_1=A=r_Z`$ shows

```math
\sum_\chi\int_{\mathrm{above}} |\lambda_\chi(\tau)|^2\,d\tau
  \lesssim \frac{L_Z^2(R_Z+L_Z^2)}
{L_Z^2 H^{-\sigma+2\eta}}
  \lesssim R_Z H^{\sigma-2\eta}.
```

By Cauchy, this part of the output has sup norm $`\lesssim H^{-\eta}`$ on the annulus. Indeed use input norm $`\sqrt{E_{r_Z}}`$ and Fourier inversion factor $`\lesssim R_Z^{-1/2}`$ per entry. The remaining squared integral at each $`q,d_Z`$ is at most

```math
\lesssim d_Z L_Z^2 H^{-\sigma+2\eta} E_{r_Z}
\asymp_* H^{2-\beta_Z-2\sigma+2\eta}.
```

There are $`\lesssim H^{\beta_Z+\sigma}`$ possibilities for the pair $`r_Z,d_Z`$. Since the lower bound for the selected scalar terms still holds after dropping the small sup norm, this gives $`k\le2-\sigma+2\eta`$. Let $`\eta\downarrow0`$ to get (12).

## 6. Summing over the scalar denominators

We apply (4) to $`X`$ once more, now using the scalar families of §5. Take $`j_1=2`$ and $`j=\lceil1+p/l\rceil`$. We check that

```math
3\le j\le4,\qquad p-\beta\le2l,\qquad
\Delta<\frac{2l}{3j+8}. \tag{13}
```

Indeed (6), (11), (12) give

```math
137/95<p<8/5,\qquad
l\ge(16+8\nu-19p)/11>(192/5-19p)/11,\qquad
\Delta<(16/5-2p)/3.
```

In particular $`l>8/11`$, $`p\le1+l`$ and $`1<p/l<3`$, proving the first two inequalities of (13). For $`j=3`$, compare $`(16/5-2p)/3`$ with $`2(192/5-19p)/(11\cdot17)`$. The former is strictly smaller already at $`137/95`$ and decreases faster. For $`j=4`$ we have $`p>2l`$, hence $`p>384/245`$. Then $`\Delta< (16/5-2\cdot384/245)/3<(8/11)/10`$, proving (13).

Thus we may choose a fixed $`\gamma>\sigma`$ sufficiently close to $`\sigma`$, with $`\gamma<l`$, so that

```math
-l/3+5\gamma/6+(j+2)\gamma/2<\Delta/2.
```

In fact at $`\gamma=\sigma\le\Delta`$ this follows from (13). Since $`A_0\asymp_*H^{1/2+\Delta/2}`$, (4) shows that removing this exceptional spectrum costs a negligible amount in (3) on the lifts, even after restriction to the families of §5.

Fix one such scalar denominator $`r_Z`$. We need only $`q`$ divisible by $`r_Z`$. In the $`X`$ inputs $`A=(B/s)r`$, $`r=q/\delta`$, group further by $`h=(r_Z,\delta)`$. There are subpower many such $`h`$, and $`r`$ is a multiple of $`r_Z/h`$. The overlap term in (2) of Blocks for distinct $`r`$ in this family is

```math
\lesssim\frac{(Q/D)^2 U h}{N r_Z}
  \lesssim H^{p+\beta_Z-\beta-\nu}.
```

This saves a fixed power as $`p\le8/5,\ \beta_Z\le1,\ \nu>14/5`$. Hence in (5) the spacing factor can be replaced for this family by a subpower. Using the first entry of the minimum there gives $`\lesssim H^{3-\gamma}`$ for the squared norm on this family. There are $`\lesssim H^\sigma`$ families, so their sum contradicts (3) since $`\gamma>\sigma`$. This proves the second estimate.
