# Extracting rows at a projected level of exponent zero

[Main results and proof index](README.md)

This argument replaces the sampled fourth moment in [Projected §§3 and 7](../prime-window/projected.md) by the [row inverse theorem](../spectral-rows/README.md). It also gives an original-angle witness when the projected length has exponent zero. Throughout, all scales are polynomial in $`N`$, and $`N^{c_0}\le H\le N^{C_0}`$ for fixed $`c_0,C_0>0`$. All subpower comparisons may be taken in either base.

## 1. Setup and alternatives

Keep [Projected §1](../prime-window/projected.md#1-families-and-levels), without assuming an energy gap. In particular

```math
q=kdr,\quad k=(v,q/D_0),\quad v=kw,\quad D_0\mid d,
  \quad a\mid d/D_0,\qquad
L=\frac{Ha}{Qd},\quad T=h/k.
```

The labels lie in $`(Nh/2,Nh]`$. Write $`f_0`$ for their original subpower bounded coefficients and let $`\mu_j`$ count the multiples of $`j`$ divided by $`N`$. The input is restricted by $`(w,dr/D_0)=1`$ and projected to exact conductor $`r`$. In the angular variable take

```math
\theta=c/q+u/(NH^2),\qquad u'=hu/(QH),\quad c_* = c\bar a\bmod r,
```

where $`\bar a`$ is an inverse modulo $`r`$. The real coordinate is $`x=w/(NT)`$. The sign of both phases may be reversed. Write $`\mathcal F`$ for the Fourier transform of the projected input on the unit coordinate and real line, as in [Energy exponent, Rational §3](../energy-exponent/rational.md#3-when-the-projected-average-is-large). The operator is

```math
G(c_*,u')=\frac1L\sum_{n\asymp L}
\psi(n/L)c_n\mathcal F(n c_*,n u'/L).
```

Here $`\psi`$ has uniformly bounded derivatives to every fixed order and is supported on a fixed compact subinterval of $`(0,\infty)`$. Nonzero coefficients have subpower size. The actual multiplier at that term is $`m=(d/a)n`$.

Assume the selection of Projected with $`p=0`$ and ordinary sample separation in its §2. The value $`p=0`$ concerns the normalized operator. The original level exponent is $`p_B=1-l`$. We allow $`r=1`$ only on $`|u'|>H^{\eta}`$. In the local kernel use one of the following.

* Use the ordinary smooth test, with no extra multiplier condition.
* Use an ordinary prime interval as in Projected §7, excluding all prime divisors of $`q`$. If $`\ell>2\gamma`$ the interval assumption can be dropped. Here $`\ell=[L]`$ and $`\gamma`$ is the exponent of that prime window.
* Use either test above changed by an angular-dependent perturbation giving a power saving in the normalized operator's supremum. Keep the original actual-multiplier restrictions in extracting individual terms. For $`\ell=0`$ arbitrary subpower coefficients are allowed.

Then one of the following holds.

1. If $`\ell>0`$, some translate of a symmetric integer generalized arithmetic progression of rank at most two and volume $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ of the original labels, with one exception specified in item 3.
2. If $`\ell=0`$, then $`f=[a]=0`$ and $`l=0`$. At each angular sample with $`|G|\ge H^{-o(1)}`$ there is an actual contributing multiplier $`m`$ and a test

```math
F_{k,e,\lambda}(t)=\frac1N\sum_{\substack{v\text{ in the role}\\ke\mid v}}
f_0(v)\,\mathrm e(vt+\lambda v/k)
```

with $`\mu_{ke}\ge H^{-o(1)}`$ and $`\lambda`$ rational modulo one of denominator at most $`H^{o(1)}`$, such that

```math
|F_{k,e,\lambda}(\theta m)|\ge H^{-o(1)}.
```

The multiplier satisfies all restrictions kept literally on it in the projected expression. This statement does not infer an exact gcd of $`m`$ merely from having used a term of a Möbius expansion.
3. The exception requires an active ordinary prime test, $`C=[rU]=0`$ and $`0<\ell\le\gamma`$. Then $`\mu_k\ge H^{-o(1)}`$ and $`[T]\le\gamma`$. In particular this exception is excluded by absence of translated progressions of volume $`\le N^{1+\kappa}`$ capturing $`N^{1-\kappa}`$ labels whenever $`H^\gamma\le N^{\kappa/2}`$.

## 2. Counting rows

Write $`t=[T]`$ and $`\xi_0,\sigma,f,l`$ as in Projected. The exponent identities at $`p=0`$ read

```math
e=y=v_{\mathrm{def}}=0,\qquad
\sigma=t-\xi_0-l,\qquad
\ell=l+f,\qquad \sigma+\ell=t-\xi_0+f.
```

Here $`v_{\mathrm{def}}`$ is the exponent defect of the first norm, and $`e`$ in this display is an exponent, unrelated to the divisor in the first section. The first norm and operator lower level are at least $`H^{-o(1)}`$. At each fixed $`k,r`$ the index multiplicity costs at most $`H^{j+o(1)}`$ with $`j=[Qd]`$. Since $`\mu_k\ge H^{-o(1)}`$ and $`\sum_k\mu_k\le H^{o(1)}`$, one may fix $`k`$ and still retain $`H^{\xi_0-o(1)}`$ distinct $`r`$, one chosen index per $`r`$.

When $`C=0`$ we have $`\xi_0=0`$ since $`r`$ is subpower, and $`\sigma\le C=0`$. Hence $`t\le l\le\ell`$. In particular if $`\ell=0`$, counting multiples forces $`0\le t\le l\le\ell=0`$, so $`f=0`$ as desired. For $`\ell>0`$ the smooth kernel has negligible size at each unit residue, by Poisson summation since $`r>1`$ and $`rU\ll L`$ by a power. For a prime test the same argument after dividing the length by the prime works whenever $`\ell>\gamma`$. This proves the assertion in this case.

Now let $`C>0`$. For each index take $`M=H^{\max(0,\sigma)+o(1)}`$ samples $`(c_i,u'_i)`$, where $`c_i`$ denotes the residue $`c_*`$ in §1, with $`u'_i`$ separated by a constant within each residue. For $`\ell>0`$ a retained family of $`\gtrsim M`$ samples has integers $`n_i\ne0`$ and a common physical point $`(w_*,x_*)`$, $`w_*\in U_r`$, $`x_*\asymp1`$, such that for a common positive integer $`b\le H^{o(1)}`$,

```math
n_i\equiv b w_*c_i\bmod r,\qquad
|Ln_i+r b u'_i x_*|\le r H^{o(1)}. \tag{1}
```

Each $`n_i`$ occurs with subpower multiplicity. For the smooth case use Poisson summation with $`b=1`$. For a prime test use the [localization lemma](../prime-window/localization.md) or [Operator (3)](../prime-window/operator.md#2-pointwise-and-positive-bounds) if $`\ell>2\gamma`$. A perturbation with power-small supremum can first be removed to justify this witness. Each sample needs at least subpower mass of the normalized physical input in absolute value on the corresponding phase windows, so a common point follows by averaging and a common $`b`$ by pigeonholing. This is the product witness in [Projected §7](../prime-window/projected.md#7-consequences-on-a-short-interval). The integers cannot vanish, since zero would require $`r\mid b`$ and $`|u'_i|\le H^{o(1)}`$.

Each retained sample, or every sample when $`\ell=0`$, has $`\gtrsim L`$ multipliers $`n\asymp L`$ with

```math
|\mathcal F(nc_i,nu'_i/L)|\gtrsim1,\qquad (n,r)=1. \tag{2}
```

This follows from its high value and the first norm bound. Nonunits vanish by exact conductor. Bin by $`nc_i\bmod r`$ and unit intervals of $`nu'_i/L`$. A bin determines $`nn_i\bmod r`$ and confines $`nn_i`$ to a real interval of length $`rH^{o(1)}`$. The products are nonzero of polynomial size. The divisor bound and (1) give multiplicity $`H^{o(1)}`$ in each bin, including when $`b>1`$. For $`\ell=0`$ the multiplicity conclusion holds directly. There are only subpower many $`n`$ and for each such unit the residue $`c_i`$ is determined while $`u'_i`$ lies in an interval of bounded length.

Expand the conductor projection into unit permutations and the label restriction into divisors as in [Rational (6)](../energy-exponent/rational.md#3-when-the-projected-average-is-large). The exact real smoothing introduces a bounded common Fourier multiplier, by translation of the smoothing bump. Thus, writing

```math
\Phi_{k,e}(t)=N^{-1}\sum_{ke\mid v} f_0(v)\mathrm e((v/k)t),
```

one can choose a **single** permutation by a unit $`\gamma_r`$ and a **single** divisor $`e`$ at this $`r`$ with

```math
\left|\Phi_{k,e}\!\left(n\left(
  \gamma_r c_i/r+u'_i/(LNT)\right)\right)\right|\gtrsim1
```

for $`\gtrsim ML`$ pairs $`(i,n)`$ from (2). Indeed sum absolute values over the selected pairs before choosing the term. Total variation of the expansion is subpower, and every summand is subpower bounded. Also $`\mu_{ke}\gtrsim1`$, so keep one $`e`$ across the conductors, losing only a subpower. A unit permutation preserves the multiplicity bound and the exact reduced denominator.

Across conductors, delete the exceptional fractions of [Sparse §4](../sparse-paths/finite.md#4-cubic-estimate-on-a-sparse-family) if necessary. Their cost is at most $`O(EU)H^{o(1)}=o(T H^{-o(1)})`$ by the power gap there or the corresponding gap of Projected §2. In the low band ordinary spacing applies directly. The count before deletion is at least

```math
H^{\xi_0+\max(0,\sigma)+\ell-o(1)}
  = T H^{f+\max(0,-\sigma)-o(1)}. \tag{3}
```

The retained pairs have multiplicity at most $`H^{o(1)}`$ per arc of length $`1/(NT)`$. A color partition and the elementary separated sampling bound for $`|\Phi_{k,e}|^2`$ give at most $`T H^{o(1)}`$ such pairs, by Parseval on the labels divided by $`k`$. Thus $`f=0`$ and $`\sigma\ge0`$.

In the case $`\ell>0`$, put $`Y=\lceil NT\rceil`$ and replace the row length by a fixed sufficiently large multiple of $`L`$ rounded up. Keep rows with at least $`L H^{-o(1)}`$ surviving entries. The count (3) and at most $`H^{\xi_0+\sigma+o(1)}`$ original rows suffice. If necessary thin the list of conductors first to size $`H^{\xi_0+o(1)}`$. Coincident row parameters may be merged after this pruning since each row still contains at least $`L H^{-o(1)}`$ entries, and a fixed multiple lies in a bin of subpower multiplicity. There are therefore at least $`(T/L) H^{-o(1)}`$ distinct directions. Here $`T\ge L H^{-o(1)}`$ since $`\xi_0,\sigma\ge0`$. All hypotheses of the [Fourier row inverse](../spectral-rows/README.md#1-statement) apply to the list of $`v/k`$. Multiplying the resulting progression by $`k`$ proves the first alternative.

## 3. The short actual-angle witness

When $`\ell=0`$, use (2) for any one large operator sample, keeping the actual coefficients, also in the case $`C=0`$. Expand the exact projection differently. For a unit $`w\bmod r`$ and $`b_0=n c_*`$ also a unit, project the phase $`\mathrm e(b_0 w/r)`$ on its $`w`$ coordinate. The exact result is

```math
\sum_{\substack{t\mid r\\ (t,r/t)=1}}
  \frac{\mu_{\mathrm{ar}}(t)^2}{\varphi(t)}
\mathrm e\big(b_0 w\bar t/(r/t)\big), \tag{4}
```

with $`\bar t`$ inverted modulo $`r/t`$ and the phase one for $`r/t=1`$. Indeed expand the exact projection by $`\mu_{\mathrm{ar}}(t)`$ times averaging over unit lifts of $`w\bmod r/t`$. For squarefree $`t`$, if a removed prime still divides $`r/t`$, averaging the final digit gives zero. Otherwise CRT gives the Ramanujan sum $`\mu_{\mathrm{ar}}(t)`$ divided by $`\varphi(t)`$ and the displayed remaining phase. This establishes (4) at every prime power.

Use (4) in the physical label sum, then expand $`(w,dr/D_0)=1`$ by divisors $`e`$. There are subpower many terms. A term witnessing a high value must have $`1/\varphi(t)\gtrsim1`$, hence $`t\le H^{o(1)}`$, and $`\mu_{ke}\gtrsim1`$. Since $`f=0`$, also $`a\le H^{o(1)}`$. The rational phase from (4) is

```math
\frac{n c \bar a \bar t}{r/t}w
\equiv \frac{n c}{ar}w+\lambda w\pmod1,
  \qquad at\lambda\in\mathbb Z.
```

In fact $`t\bar t\equiv1\bmod r/t`$ and $`a\bar a\equiv1\bmod r`$, so $`a t\bar a\bar t-1`$ is divisible by $`r/t`$. The first term is the original rational phase $`mcv/q`$ for $`m=dn/a`$. The real phase remains $`n u' w/(LNT)=muv/(NH^2)`$. Hence the high Fourier sample supplies precisely the second alternative in §1.

At a chosen tolerance $`\epsilon_*>0`$ the list of all candidate functions may be specified before selecting an angle. Take every $`k,e`$ with $`\mu_{ke}\ge H^{-\epsilon_*}`$ and all rational twists of denominator at most $`H^{\epsilon_*}`$. Since $`\sum_{k,e}\mu_{ke}\le H^{o(1)}`$, the number of lists is at most $`H^{3\epsilon_*+o(1)}`$. Taking $`\epsilon_*`$ sufficiently small after the fixed [paired-peaks](../paired-peaks/README.md) saving allows all pairs of lists, and all signs of phases, in that estimate.

## 4. Centered version

Assume in the case $`\ell>0`$ that the test is smooth with the optional ordinary primes specified in §1, and an optional exact gcd restriction on the summation variable. Then the progression in alternative 1 can be taken **centered** whenever the physical localization (1) holds. Here, as in §2, the summand removed by a power-small perturbation can first be discarded. The unit condition $`(n,r)=1`$ itself is an exact gcd restriction. The proof uses [Centered kernel §4](../spectral-rows/kernel.md#4-centered-progression-conclusion).

Indeed choose the common permutation $`\gamma_r`$ and divisor $`e`$ in §2 by expanding the whole operator at each sample, before selecting the large Fourier entries. First discard the nonunit $`n`$ using exact conductor. In a retained summand the new entire sum has size $`\gtrsim L`$ on $`\gtrsim M`$ of the samples for which (1) holds. Its form is

```math
\sum_n \psi(n/L)\,\widehat\psi_0(\Delta u'_i n/L)\,
c_n\mathbf1_{(n,r)=1}\,
\Phi_{k,e}(n s_i),\qquad
s_i=\gamma_r c_i/r+u'_i/(LNT).
```

The smoothing function is that of [Sparse §3](../sparse-paths/finite.md#3-simultaneous-projection-bounds) with $`\Delta=P^{-\epsilon}/U`$. The new test has bounded total variation uniformly, since $`\Delta |u'_i|\ll1`$ and $`\psi_0`$ is fixed. The selection follows by summing absolute values first over the separated angular samples, then over the expansion with subpower total variation. Each expanded sum has size at most $`L H^{o(1)}`$, and each summand used has $`\mu_{ke}\gtrsim1`$. Thus we may again fix $`e`$ across $`r`$.

Each of the retained rows has $`\gtrsim L`$ unit multipliers $`n`$ for which $`|\Phi_{k,e}(ns_i)|\gtrsim1`$. They have subpower multiplicity in frequency bins as in §2, using (1) and inverting $`\gamma_r`$ on each residue. Discard exceptional fractions from these entries and prune rows with insufficient surviving entries exactly as there. The entire sum at every surviving row is still available with its original coefficients. Use centered kernel §4 with $`b=A=1`$, $`\theta=s_i`$ and the list of $`v/k`$ with $`ke\mid v`$, replacing the common $`L`$ by a sufficiently large constant multiple as in §2. Multiplication by $`k`$ carries the resulting centered progression to the original labels.

In applying this version to a shortened operator at a fixed index, if its length is $`L/B`$ with $`B=H^{o(1)}`$ and a unit modulo $`r`$, absorb $`B`$ into the unit permutation and use length $`L/B`$ in the real frequency and multiplier test. The selection retains the same exponents and the same multiplicity bound. Across the selected indices one may take a common upper bound for the row lengths within subpower factors. The shortened variable has only the single explicit gcd restriction $`(n,r)=1`$.
