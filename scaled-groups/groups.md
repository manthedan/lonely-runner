# Two kinds of group vectors

[Main results and proof index](README.md)

## 1. Inner products from conditional counts

Use [the hypotheses of the theorem](README.md#1-the-theorem), first without deletions. We may pass to further subsequences at all stages. Allow finitely or countably many of the sparse tests there, with a common modulus $`M`$ and a common finite set of group types on the long groups. On short groups first take intervals in a fixed finite collection for each test, as suffices by endpoint approximation. Include the intervals after any of the countably many real changes in §4 below.

For counts at $`jt,kt`$ with fixed positive integers $`j,k`$, conditional on ordinary observations in the joint limiting law, the centered counts have inner product equal to the limiting mean number of pairs at the same center in the source time. This follows by [the conditional moments](../slope-colors/README.md#1-statement) on the dilated lists, using the original masks. The same holds at positive rational dilations by [the affine version](../slope-colors/affine.md#1-statement).

To compute the inner products at integral dilations, ignore pairs across groups and elect separately within each group. The total error is $`o(1)`$ by [the cross-group calculation](../escaping-fiber/groups.md#1-common-centers). In detail a common center $`n/(jv)=n'/(kw)`$ modulo one with $`v>w`$ witnesses (1) at numerator $`kn`$ of $`v`$. The inverse image under multiplication by $`k`$ increases the exceptional fraction by at most $`k`$. Count each such larger hit at most once since each other count has just one winner at a center. Use $`j`$ for the reverse inequality. For the within-group pairs the effect of a winner suppressed by a different group is bounded by the same calculation at unit multiplication, with at most one within-group partner per suppressed hit.

The inner products therefore use an orthogonal sum over the short and long sectors. We describe the spaces and their positive rational dilation actions $`U_q`$. It suffices to use $`q`$ supported off the prime factors of $`M`$.

## 2. Short groups

Use the radial space and vectors of [the bounded-group calculation](../dilation-groups/groups.md#3-realizing-the-covariance-by-radial-functions). In one group type with multiplier set $`A`$ and intervals $`I_h`$ at $`b_i h`$, its vector is

```math
f(y,a)=\sum_{h\in A}1_{\{hy\in I_h\}}1_{\{ha\in\widehat{\mathbb Z}\}}
\prod_{h'\in A,\ h'<h}(1-1_{\{h'a\in\widehat{\mathbb Z}\}}).
```

Use $`dy\,da`$ on $`\mathbb R\times\mathbb A_f`$ with integral finite volume one, and $`U_q f(y,a)=f(qy,qa)`$. The formula for a pair at $`j,k`$ is the inner product after these actions, with weight $`1/N`$ per group. Indeed at finite level the cosets modulo $`\widehat{\mathbb Z}`$ index the possible centers in $`b_i t`$ modulo one, and the real integral divided by $`N`$ gives the hit overlap there. Along a subsequence retain the distribution of group data with this weight for the countable system of tests, using finite interval data for each coordinate. Use this limiting measure for the direct integral.

## 3. Long groups with residues

Write $`L=L_i`$, $`b=b_i`$. Use $`D`$ for the positive denominator of $`b t_0`$ modulo one at a possible source center $`t_0`$. The winner for time $`j t`$ has multiplier $`D/g_j`$, $`g_j=(D,j)`$, if that multiplier is at most $`L`$. Use the error coordinate $`u=NbD(t-t_0)`$. The winner's scaled error is $`j u/g_j`$. There are $`b\varphi(D)`$ such centers per period. Hence the inner product is the sum over $`D`$ of integrals in $`u`$ with weights $`\varphi(D)/(ND)`$ and the two tests just specified. This is [the denominator formula](../escaping-fiber/groups.md#1-common-centers).

Use $`v=D/L`$ and the coordinates $`e_p`$ of [the limiting group space](../escaping-fiber/groups.md#2-limiting-coordinates). Thus $`e_p=-\nu_p(D)`$ when $`p\mid D`$ and otherwise assign independent $`e_p\ge0`$ with law $`(1-1/p)p^{-e_p}`$. Also record the unit

```math
\xi_\ell=D/\ell^{\nu_\ell(D)}\pmod{\ell^{\nu_\ell(M)}}
  \qquad(\ell\mid M,\ \ell\text{ prime}).
```

Write $`\xi`$ for their product coordinate in $`(\mathbb Z/M\mathbb Z)^\times`$ via the Chinese remainder theorem, with its uniform probability $`\nu`$. At fixed group type the limiting space, weighted by the limiting sum of $`L_i/N`$ over this type, has measure

```math
\frac1{\zeta(2)}\,du\,dv\,d\pi\,d\nu,\qquad v>0,\qquad
\pi=\bigotimes_p\pi_p,\qquad
\pi_p(j)=\frac{p-1}{p+1}p^{-|j|}\quad(j\in\mathbb Z).
```

Indeed in the denominator formula expand $`\varphi(D)/D=\sum_{a\mid D}\mu(a)/a`$. On $`D\le C L`$ the error after $`a>A`$ is omitted, with normalization $`1/L`$, is at most $`C\sum_{a>A}a^{-2}`$. For any fixed valuation cuts and fixed $`A`$, ordinary residue frequencies and Riemann sums in $`D/L`$ give the limit. The weights depend only on divisibilities, so the indicated unit parts are independent uniform variables. One may truncate all valuations at finitely many relevant primes and then remove the truncation, since frequencies of valuations at least $`k`$ at a fixed prime $`p`$ are $`O_C(p^{-k})`$. The resulting single-prime weights for divisibility and the extra geometric choices give the displayed $`\pi`$. This calculation is uniform over the groups since the minimum length tends to infinity.

A vector for the undilated count is its prescribed test

```math
f(u,v,e,\xi)=1_{\{v\le1\}}1_{\{u\in I(v,e,\xi)\}},
```

where the residue class of $`D`$ is read from $`(-e_\ell)_+`$ and $`\xi_\ell`$ at $`\ell\mid M`$. For $`p\nmid M`$ let $`U_p`$ act by pullback under

```math
(u,v,e,\xi)\longmapsto
\begin{cases}
  (pu,v,e+\delta_p,\xi), &e_p\ge0,\\
  (u,v/p,e+\delta_p,p^{-1}\xi), &e_p<0.
\end{cases} \tag{4}
```

Here $`\delta_p`$ increases just coordinate $`p`$ by one. These maps commute, are invertible and preserve the measure by the ratios of consecutive $`\pi_p`$ weights. Their products give the denominator formula at the permitted integer dilations, including the residue of $`D/g_j`$.

For both sectors the inner products at any rational dilations now agree with the representation. Clear the common denominator in the time variable as in [the rational-copy argument](../escaping-fiber/groups.md#3-rational-copies) and cancel the common action by unitarity. The same comparison holds under an initial translation by an integer, chosen from the ordinary data to fixed residue precision as in [the marked incidence argument](widths.md#1-commuting-with-the-rational-action).

## 4. Real changes available as count tests

On the short sector the real unitary $`f(y,a)\mapsto c^{1/2} f(cy,a)`$ for $`c\ge1`$ multiplies the count vector with intervals $`I_h/c`$ by $`c^{1/2}`$. On the long sector use

```math
f(u,v,e,\xi)\longmapsto f(cu,v/c,e,\xi),
  \qquad 0<c\le1.
```

It is again unitary on the ambient space. On the test vectors it retains the labels with $`a/L_i\le c`$ and uses intervals $`I(a/(cL_i),e,\xi)/c`$, keeping the residue of $`a`$. Both changes are allowed tests, with the original election, for each fixed $`c`$. Only a countable sequence of $`c`$ tending to infinity or zero is needed.
