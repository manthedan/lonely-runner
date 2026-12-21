# Comparing representatives at an intermediate time

[Finite lists](transport.md) · [The observation cells](windows.md)

Use the [weighted experiment](transport.md) after the negligible discards there, so the two anchors use the same labels in the specified input and output cells. Fix a finite collection of cells $`\mathcal B`$ at a common radius parameter $`S`$ as in [the conclusion](transport.md#4-the-reverse-bound-and-conclusion). All primes of the offsets and the rational coefficients used in the collection are different from the sufficiently large $`p,k`$.

**Comparison.** In the weighted prime average the mass on which some third point, independent of the pair, is visible in $`\mathcal B`$ at both ends tends to zero.

A class of equal centers may change its representative between the two records. We will compare the least speed in the whole collection at one end with the corresponding least speed at the other. All comparisons of speed order and all finite membership and congruence tests used below can be made before the limit, retaining the corresponding flags on the finite lists. We use the rank law only after the limit for expected counts of independent tuples. In particular any two appearances of the same center there represent the same element, even if one of the two appears only through a different elected speed in its cell.

## 1. The necessary change at each prime

Suppose the third point has center $`z`$ on the input side and $`z'= (k/p)(z+j B_p)+lB_k`$ on the output side. Write $`v`$ for the least speed representing it in $`\mathcal B`$ at the input, with cell $`g`$ and numerator

```math
n=d_g v(z+b_g).
```

Fix ties of cells by their order. Use $`w`$ and cell $`h`$ at the output. We claim that except for a negligible mass,

```math
\nu_p(w)>\nu_p(v),\qquad \nu_p(w)\ge e,\qquad
\nu_k(v)>\nu_k(w),\qquad \nu_k(v)\ge f. \tag{M1}
```

Indeed we can exclude the event

```math
n+j d_g v B_p\in p\mathbb Z. \tag{M2}
```

For fixed $`j`$ and level indices, use the two extra cells for the anchors in [the erosion argument](transport.md#3-erosion-of-the-elections), and also the extra cell $`b_g+jB_p,d_g/p,S`$ for this point. They see the original centers. The product of the three mean bounds is $`O(p^{-3})`$, so the mass is $`O_r(1/p)`$ after multiplying by $`p^2`$. Here and below replace raw representatives by elected ones in each of the new cells. Independent triples remain independent by the identification of equal centers. There are finitely many choices of $`g`$.

If $`\nu_p(w)\le \nu_p(v)`$, the integrality of $`d_h w(z'+b'_h)`$ forces (M2). In fact $`b'_h`$ is congruent to $`(k/p)b_h`$ up to corrections divisible by every required fixed prime power. At $`p`$ all the offsets in the fixed collection and $`B_k`$ are divisible by arbitrarily high fixed powers, whereas $`d_g,d_h`$ are units. The output condition therefore gives

```math
\nu_p(z+j B_p)\ge 1-\nu_p(w).
```

Multiplying by $`d_g v`$ and adding $`d_g v b_g`$ proves divisibility by $`p`$ at that prime. The rational expression in (M2) is integral at every other prime, so (M2) follows. If instead $`\nu_p(v)<\nu_p(w)<e`$, then $`\nu_p(z)\ge-\nu_p(v)>-e`$ and $`\nu_p(jB_p)=-e`$ since $`j`$ is a unit. This contradicts the same output condition. Thus the first two inequalities hold outside negligible mass, and the last two follow by reversal at cost at most a factor of four.

## 2. A finite collection of ordinary gcd masks

Let $`P`$ be the finite set of primes appearing in the offset indices, in denominators or numerators of nonzero coefficients of the offsets, or in the parameters $`d_g`$ of $`\mathcal B`$. Use $`\nu_\ell(0)=+\infty`$. For a center $`z`$ as above and a potential competing cell $`h`$, define

```math
L_{h,\ell}=-\nu_\ell(d_h(z+b_h)),\qquad
\ell\in P.
```

At these primes a speed $`u`$ passes the integrality tests in cell $`h`$ precisely when $`\nu_\ell(u)\ge L_{h,\ell}`$ for all $`\ell\in P`$. Away from $`P`$ it must have

```math
\nu_\ell(u)+\nu_\ell(n)\ge\nu_\ell(v).
```

This uses that $`z=n/(d_g v)-b_g`$ and the offsets are integral away from $`P`$.

Fix a positive integer $`M`$. Up to an event with probability tending to zero as $`M\to\infty`$, for each $`v,g,N`$ the possible arrays of thresholds at its hits are contained in a deterministic list of bounded size depending only on $`\mathcal B,M`$. To see this use

```math
z+b_h=n/(d_g v)+b_h-b_g.
```

The numerator $`n`$ at a raw hit is uniform in each fixed prime-power modulus in the limiting first-moment calculation, independently of the offsets. This follows by integrating the uniform time over a sufficiently long fixed period conditional on the offsets. The difference $`b_h-b_g`$ is a linear combination of independent primary offsets. At $`\ell`$ let $`A`$ be the minimum valuation of its coefficients at $`\ell`$ minus their corresponding $`e_{\ell,r}`$, using only indices at $`\ell`$, combining equal indices and taking $`+\infty`$ if none remain. Thus $`b_h-b_g`$ has valuation at least $`A`$ and is Haar modulo every fixed number of digits above $`A`$ when $`A`$ is finite, for sufficiently large $`N`$. If $`A=+\infty`$ use that the difference is divisible by every fixed power of $`\ell`$. Indeed terms from offsets of a different prime have this property, and for the other terms one minimal term supplies the full uniform digits. In these statements an infinite lower bound describes only this latter fixed-precision conclusion.

Consequently the valuation of $`z+b_h`$ lies between

```math
A_0=\min(-\nu_\ell(d_g v),A)
  \quad\text{and}\quad A_0+M
```

except at cost $`O(\ell^{-M})`$ in the normalized raw count. If the minimum comes from the numerator term use its uniform residues conditional on the offsets. Otherwise use the independent offset digits and the uniform numerator in that same first-moment calculation. All comparisons require just boundedly many digits above the smaller level, which itself is bounded above by a fixed constant. Union over the finite choices and use the sum of the raw means. This gives the claimed deterministic list after subtracting the appropriate valuations for $`d_h`$ and changing signs. These exceptional events cost $`o_{M\to\infty}(1)`$ in the weighted experiment as well, by the averaged input domination of [Transport §1](transport.md#1-two-primes-and-a-pair-weight) and integrability of the pair count. Apply the output domination in the reverse direction.

For each possible pattern define a deterministic mask $`F_v(n)`$ at label $`v`$ as follows. Start with its ordinary election $`r_v(n)`$, and additionally require absence of any $`u<v`$ and any cell $`h`$ meeting the pattern thresholds at $`P`$ and the displayed inequalities away from $`P`$. This mask depends only on $`v,\gcd(n,v)`$, decreases under divisibility of that gcd and is bounded by $`r_v`$. Use a common indexing of the bounded lists across $`v`$, padding with zero masks. Whenever $`v`$ represents the least speed at a center in $`\mathcal B`$ and the pattern is the one for that center, $`F_v(n)=1`$. Indeed a smaller speed supplying the center automatically meets the real error test, by the common radius parameter.

## 3. Multiplying to the intermediate center

Use

```math
z''=kz+p l B_k=pz'-k j B_p
```

with every input offset in $`\mathcal B`$ multiplied by $`k`$. Equivalently take every output offset in $`\mathcal B`$ multiplied by $`p`$, since the corrections are invisible to the fixed integrality tests. The middle numerator for $`v`$ in cell $`g`$ is

```math
n''=kn+p l d_g v B_k.
```

This is integral by (M1). At every prime of $`P`$ the middle eligibility thresholds for **all** competitors equal those at the input, with the bounded-pattern restriction of §2. Indeed $`k`$ is a unit there, the added term in the center has arbitrarily high fixed valuation and $`\nu_\ell(z+b_h)\le A_0+M`$ is bounded above. Away from $`P\cup\{k\}`$ the gcd of $`n''`$ with $`v`$ is unchanged. At $`k`$ it does not exceed the $`k`$-part of $`\gcd(kn,v)`$ except when $`l`$ cancels a prescribed digit, of probability at most $`1/k`$. In fact the coefficient $`p d_g v B_k`$ has valuation $`\nu_k(v)-f`$ and cancellation beyond the valuation of $`kn`$ requires one residue of $`l`$ modulo $`k`$, or is impossible. For this upper bound return to the unrestricted $`l`$ of the input experiment, before any discards. The expected number of possibilities for the third point is bounded after weighting, using the two extra anchor cells and the original third cell, the independent triple identity and the finitely many choices as in §1. Thus the cancellation cost is negligible.

The original mask for the observed pattern still has $`F_v(kn)=1`$ except for a negligible mass. Indeed for a fixed pattern charge to the submask $`F_v(n)-F_v(kn)`$, bounded by the ordinary election. In the two extra anchor cells from §1 and the original cell of the third point use the [independent extension calculation](transport.md#3-erosion-of-the-elections), appending the submasked third count to the anchor pair. The weight $`p^2`$ is canceled by the two factors $`1/p`$ from the mean bounds. The resulting upper bound is a fixed multiple of the average block loss for this mask in (T6), hence tends to zero. Sum over the bounded number of patterns at fixed $`M`$, and let $`M`$ tend to infinity last.

It follows that at the middle center $`z''`$ no speed smaller than $`v`$ supplies any of the middle cells. Indeed such a speed would meet exactly the displayed thresholds at $`P`$ and all the inequalities off $`P`$ with $`kn`$ in place of $`n`$, contrary to $`F_v(kn)=1`$. The corresponding argument in reverse shows that no speed smaller than $`w`$ can supply any of the middle cells, and $`w`$ itself does supply one by (M1), as did $`v`$. Both assertions use integrality of the middle numerators. If real windows are included, take for instance the single enlarged middle radius parameter $`2kS`$, since $`p\le 2k`$. Thus $`v=w`$, contradicting (M1). This proves the comparison.
