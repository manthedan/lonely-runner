# Affine clocks and an unrestricted marked first moment

[Main results and proof index](README.md)

Use the setting of [clock cells](../clock-cells/README.md#1-counts), including its sparse assumptions, threshold and ordinary observations at all levels. We drop the reciprocal hypothesis (2) there, and allow the [moving shifts of the affine Gram theorem](../affine-gram/README.md#4-moving-shifts-at-finitely-many-primes).

## 1. Statement

A clock now has time $`jt+\sigma`$, $`j>0`$ fixed rational. The shift $`\sigma=\sigma_N`$ is rational with denominator supported on a fixed finite set of primes. For some fixed positive integer $`h`$, require $`hv\sigma\in\mathbb Z`$ for each label $`v`$ tested at that clock. A real center $`c`$ has eligible labels $`v\in W`$ with

```math
n=v(jc+\sigma)\in\mathbb Z.
```

Elect the least eligible label in the whole of $`W`$. If this winner is among the tested labels, ask for its numerator in a prescribed set of residues modulo a fixed $`b`$, and

```math
N(v(jt+\sigma)-n)\in I_v\subset[-K,K].
```

Sublists, residues and bounded intervals may vary with the label and $`N`$. Use any fixed finite Boolean cell of such tests at one common $`c`$, false if every test is false. Write $`X_A`$ for its count and $`m_A`$ for its limiting mean. Use limits as in the cited clock theorem.

**Theorem.** The following identities hold for the ordinary observations $`Z`$.

```math
\mathbb E[X_A\mid Z]=m_A,\qquad
\mathbb E[X_A X_B-X_{A\cap B}\mid Z]=m_A m_B. \tag{1}
```

For one arbitrary horizontal mark at one measurably chosen primitive column of one presentation, the first identity still holds given that mark, with no additional condition on the speed coefficients. This includes horizontal dimension one at any layer. Consequently the covariance kernel conclusion of [the clock theorem](../clock-cells/mark.md#4-the-covariance-kernel) holds on every such countable set of cells.

## 2. Arithmetic of intersections

It suffices to count nonempty intersections of positive tests by inclusion-exclusion, and to clear clock denominators by replacing $`t`$ by a common multiple times a new time, as in [the arithmetic proof](../clock-cells/cells.md#1-reduction-to-intersections). In the marked calculation below we can equally keep rational clocks at the target. Use integer clocks in proving (1). Enlarge $`h`$ to cover all copies and write

```math
a=hjv,\qquad d_v=hv\sigma,\qquad l=hn-d_v.
```

Thus $`c=l/a`$ and $`N(at-l)\in hI_v`$. Put $`E`$ equal to the union of all denominator prime sets and the prime divisors of $`h`$. As in [the moving-shift argument](../affine-gram/README.md#4-moving-shifts-at-finitely-many-primes), truncate the tested winning numerators $`n`$ by excluding $`\ell^L\mid n`$ for every $`\ell\in E`$. This means each such divisibility is separately forbidden. Take $`b`$ divisible by all these powers and the original moduli, $`M`$ a common level divisible by $`hb`$.

The single conditional equality, including the mean of a shared tuple, is [the affine Gram theorem](../affine-gram/README.md). We verify the modifications needed for the second equality at distinct centers by following [the arithmetic proof](../clock-cells/cells.md) and [the lifting proof](../clock-cells/lifts.md). Take one anchor per tuple with scaled label $`a`$ and numerator $`l`$. Put $`d=\gcd(a,l)`$, $`l=d r`$. Then $`\gcd(r,a/d)=1`$. At another clock a tested label $`w`$ with scaled label $`u`$ can be eligible only if

```math
a/d\mid u,\qquad
l_w=(ud/a)r\equiv-d_w\bmod h.
```

These conditions suffice for eligibility of the tested label, independently of whether it wins. They are determined by $`d`$ and $`r\bmod h`$, before any interval or residue test.

Use the least *eligible tested* label in each required copy, including the anchor copy and its prescribed label. If that least one is defeated by any untested label, the test fails. To check its full winner mask, its original numerator $`n_w=(l_w+d_w)/h`$ is known modulo $`b`$ from $`d,r\bmod hb`$, where $`d`$ itself is fixed. After the truncation this gives its entire gcd with $`w`$ on $`E`$. Away from $`E`$ the gcd agrees with that of $`l_w`$ with $`w`$, since $`d_w`$ is locally divisible by $`w`$ there. Now

```math
\gcd(l_w,u)=ud/a,
```

so this gcd part too is determined. The winner mask tests precisely divisors of $`w`$ at the numerator. This argument does not require that untested competitors satisfy any denominator bound relative to their label.

After fixing $`d`$ and $`r\bmod hb`$, all tests therefore reduce to a single interval in the anchor error and the coprimality condition. Möbius inversion gives at most $`hb\,\tau_0(a)^2`$ terms with a single residue class on $`l`$ modulo a divisor of $`Ma`$ and a bounded interval, where $`\tau_0`$ counts divisors. This proves the same product estimate as (4) of the arithmetic proof by its translated trapezoid bound, with equal centers removed. The same conclusion holds with any restriction on participating labels or any extra condition on a participating gcd. Each participating label is usable as anchor. In particular the bounds on terms where $`p\mid l`$ apply on dropping the other conditions. Domination (5) there holds with $`hK`$ in place of $`K`$, using least winners of the union of the scaled anchor lists, ignoring all masks. The uniform integrability and narrow-window estimates follow unchanged.

## 3. Lifts

Use primes $`p\equiv1\bmod M`$ outside $`E`$ and larger than all clocks. For $`t'=pt-sM`$ the new numerators satisfy

```math
l'=p l-sMa,\qquad
n'=p n+(1-p)d_v/h-s M j v.
```

Hence the original numerator residue modulo $`b`$ and all tests on $`E`$ are preserved. At every other prime the gcd with $`v`$ is the one for $`pn`$, so a loss of the winner mask on a passing source is precisely charged by $`R_v(n)-R_v(pn)`$. Its single mean is bounded using uniform original numerators before the truncation. Thus the source loss argument using (8) of [the lifting proof](../clock-cells/lifts.md#1-losses-at-the-source) applies, summing over participating positions. The comparison with the opposite anchor uses the additional participating gcd condition allowed in §2.

For the early greater-divisibility cut and again for the target translations in (9) there, a translation by $`sM/p^r`$ when $`p^r\mid a`$ changes $`n`$ by $`sM jv/p^r`$, an integer. This fixes all original residue tests and all gcd parts off $`p`$. Whenever $`p\mid a`$, the valuation of $`n`$ truncated at $`\nu_p(v)`$ coincides with that of $`l`$ truncated there, since $`p`$ avoids $`h,j`$ and the shift denominators. Thus the same winner comparisons apply in both translation arguments. A companion with lower valuation in its scaled label forces divisibility of the scaled anchor numerator by $`p`$ exactly as before.

All simultaneous congruences, positive displacements, target orbit multiplicities and the prime-discrepancy estimate now use the scaled labels $`a`$ and their integer numerators $`l`$. These are precisely the data of [the lift](../clock-cells/lifts.md#2-averaging-the-target-translations). The comparisons just checked give its estimate (7). In each dyadic block a fixed tuple at a given center has participating labels and masks fixed independently of the comparison prime, and the error tests after narrowing still give an interval of primes. Thus the centered partial sum bound and prime-mean estimates apply unchanged using the same domination with $`hK`$. This proves (1) with truncation.

The expected number of removed hits in each copy is at most $`2K\sum_{\ell\in E}\ell^{-L}`$ for fixed $`L`$ and large $`N`$. The time average samples the original numerators at the fixed level in question. Use the untruncated union bound of §2 as dominator for pairs. Its uniform integrability allows removal of truncation after taking limits. This proves (1).

## 4. The marked first moment

Keep the original rational clocks. Take a fixed level $`M`$ divisible by the required observation level and such that all $`Mj`$ are integers divisible by the residue moduli. Use primes $`p\equiv1\bmod M`$ outside $`E`$, enlarging $`M`$ also to be divisible by $`h`$. Use $`X_p(t)=X_A(pt)`$ for one intersection $`A`$. At every clock the shift in this expression is still $`\sigma`$.

For distinct such primes $`(p,p')`$, if the same pulled center occurs at the designated clock at both times, its winning labels $`v,w`$ and numerators $`n,n'`$ satisfy

```math
p'n/v-pn'/w=(p'-p)\sigma.
```

If $`v>w`$ then $`v\mid p'nw`$ since $`(p'-p)w\sigma`$ is integral. Thus $`v`$ loses at numerator $`p'n`$. Similarly treat $`w>v`$. Equality of labels forces $`n\equiv v\sigma\bmod p`$, one residue at a prime off the shift denominators. This gives (11) of [the marked proof](../clock-cells/mark.md#2-batches-of-primes) with the same discrepancy bounds. By (1) the conditional Gram identity there applies. After excluding the primes of finite reciprocal sum given there for each fixed tolerance, this gives the conditional bound

```math
\mathbb E\left[\left|\sum_p c_p(X_p-m_A)\right|
  \,\middle|\,Z\right]
  \ll_K \sqrt k+k\sqrt\epsilon \tag{2}
```

for any batch of $`k`$ remaining primes and ordinary measurable coefficients of absolute value at most one. Here $`X_p`$ and all clock means refer to the limiting system. There is no requirement on the marker.

Work on incidence of **all** nonzero columns of the prescribed layer in a bounded position window. The unweighted intensity in the horizontal and vertical positions and the original finite coordinates is Lebesgue times integral Haar, by [the affine intensity calculation](../marked-fiber/extended.md#1-affine-incidence) at nonzero layer and the lattice mean value formula at zero layer. Use the positive numerator convention. Write $`v_*`$ for the marker speed, $`n_*`$ for its numerator, $`r\in[0,1]`$ for the horizontal weight and $`F`$ for a bounded ordinary test on the marked column and the observations at level $`M`$. Start with compact chart tests, so only boundedly many columns occur. We seek

```math
\int r F (X_1-m_A)\,d\mu=0 \tag{3}
```

for the unweighted incidence measure $`\mu`$.

Use the multiplier

```math
T_p=\frac1p\,1_{\{p\nmid v_*\}}
  +1_{\{p\mid v_*,\ p\mid n_*\}}.
```

For a finite set of these primes with reciprocal sum $`H`$, conditional on the finite horizontal indices the unweighted column intensity makes $`T_p`$ independent across primes, of mean $`1/p`$ and variance at most $`1/p`$. Indeed the speed residue is determined by the horizontal indices and the fixed layer, and the vertical finite coordinate has integral Haar law. Thus insertion of $`H^{-1}\sum_p T_p`$ in (3) costs $`O_{K,F}(H^{-1/2})`$. Drop $`r`$ in the absolute bound and use the first identity in (1) to replace $`X_1+m_A`$ by $`2m_A`$ against the absolute ordinary discrepancy. This is why primitivity was postponed.

At the target $`t'`$ use the $`p`$ lifts $`t=(t'+sM)/p`$, $`0\le s<p`$. A target marker lifts with source error divided by $`p`$ if and only if

```math
n_*+sM v_*\equiv0\bmod p.
```

Thus the fraction of lifts is exactly $`T_p`$, even for a speed divisible by an arbitrarily large power of $`p`$. The mark is unchanged at every lift. The period $`M`$ preserves the entire original affine clock counts, since the numerator shifts are multiples of the tested moduli and the pulled centers translate together. It also preserves the ordinary and coefficient observations at the tested level, increasing $`M`$ if necessary. It follows that

```math
\int r F T_p(X_1-m_A)\,d\mu
  =\int r F_p(X_p-m_A)\,d\mu. \tag{4}
```

Here $`F_p`$ evaluates $`F`$ on observations at $`pt`$ with the marked column's vertical error and original numerator multiplied by $`p`$. It is ordinary at a finer fixed level by [the lifted operation](../nil-marks/prime.md#2-changing-time-by-a-prime). The identity follows first at finite $`N`$ summing and integrating on a full period and then in the joint limit. The target chart bounds the number of columns in the term with $`F_p`$ as well by injectivity, and the count variables have bounded second moments. One may first also restrict to compact source charts and then exhaust by tightness.

In each block $`Q\le p<2Q`$ use batches of size $`k`$ with at most one incomplete batch. Sum the right sides of (4) over the batch before taking absolute values and dropping $`r`$. Its terms are supported on source columns in a fixed horizontal window and with vertical coordinate $`O_F(1/Q)`$. Such incidence has mass $`O_F(1/Q)`$. Apply (2) on each column, using $`F_p`$ normalized by a common bound, since the column is chosen from the ordinary data. Thus the batch costs

```math
O_{K,F}((\sqrt k+k\sqrt\epsilon)/Q).
```

Summing over the blocks and dividing by $`H`$ costs $`O_{K,F}(k^{-1/2}+\sqrt\epsilon)`$ on full batches and $`O_{K,F}((\sqrt k+k\sqrt\epsilon)/H)`$ on the others. Increase the prime cutoff along the remaining progression, then send $`\epsilon`$ to zero and $`k`$ to infinity. This proves (3).

Finally pass to ordinary measurable tests by chart approximation and exhaustion using the integrable unmarked count product from (1). Impose primitivity at finitely many primes and then at all of them by domination. This gives (3) at primitive incidence, hence for any chosen primitive column and any observed compact-valued horizontal mark by testing continuous bounded functions of it. The conditional kernel bound follows exactly as in [the clock proof](../clock-cells/mark.md#4-the-covariance-kernel).
