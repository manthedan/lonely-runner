# Exhaustion of the common divisors

[Main results and proof index](README.md)

We prove the [conditional moment formula](README.md#1-the-result). Work on a comparable list and one linear factor satisfying the stated bounds. Write $`R_0=M/N`$. Make [the sparse deletion](../cusp-pairs/lift.md#1-setting) so all but $`o(N^2)`$ pairs have reduced height above any fixed multiple of $`N`$. This preserves the old masks on retained labels and costs $`o(1)`$ in the joint limit by uniform integrability. In upper bounds we can use a new election on the retained list, including when the original election used a containing list.

Use the narrowing prime $`q`$, block averages and order of limits of [the witness construction](../cusp-pairs/witness.md#1-choice-of-blocks). At each fixed $`q`$ take raw ordered pairs from the retained list in the enlarged region

```math
s=qN(vt-m),\qquad d_0=m w-v n_w,\qquad
|s|\le1,\qquad 1\le|d_0|\le D_0=C_1M/(qN).
\tag{1}
```

By [the centered-lattice argument](../slope-palm/anchor.md#1-the-centered-lattice) we choose fixed constants so this contains all distinct-center pairs having both errors at most one, and both errors in (1) are bounded by $`K`$. All pair masses below include multiplication by $`q^2`$, with the block average understood when taking limits.

## 1. Truncations at an anchor

Fix a prescribed $`J=(m,v)`$. The cost of omitting $`J`$ above any growing cutoff vanishes in upper limit by [the marked pair estimate](../slope-palm/composite.md#1-reducing-the-gcd-ranges) under the numerator hypothesis in the theorem. This also applies to $`(n_w,w)`$ at the second label. The only use of pair gcd tightness in that marked estimate was to guarantee the reduced height hypothesis, now obtained by deletion.

For fixed $`J`$ use only good anchors with growing shortest lengths as in [the composite argument](../slope-palm/composite.md#2-the-lift-of-a-congruence), at cost $`o(1)`$ by the elementary distinct-center bound. Put $`V=v/J`$, $`\gamma=\gcd(V,b_1,\ldots,b_d)`$, $`b=aB`$. Use one additional deletion of arbitrarily small cost. Take $`H`$ sufficiently large and discard first labels $`v`$ with $`\Pr((m_v,v)>H)>1/2`$ for uniform $`m_v\bmod v`$, again applying the elementary distinct-center bound. On the remaining anchors $`\mathcal V`$,

```math
\sup_{v\in\mathcal V}\sum_{p\mid v}1/p\ll_H1,\qquad
  \lim_{Y\to\infty}\limsup_N \frac1N
\sum_{v\in\mathcal V}\sum_{\substack{p\mid v\\p>Y}}1/p=0. \tag{2}
```

Here and below $`p`$ denotes a prime in the factorization of an anchor. Indeed the events $`p\mid m_v`$ are independent on these primes, so for $`Y\ge H`$ the inner sum is at most $`-\log(1-\Pr((m_v,v)>Y))\le2\Pr((m_v,v)>Y)`$. Consequently

```math
\lim_{T\to\infty}\limsup_N \frac1N
\sum_{v\in\mathcal V}\sum_{\substack{d\mid v\\d>T}}1/d=0. \tag{3}
```

In fact $`\sum_{d\mid v}1/d\ll_H1`$ by the first bound in (2). Divisors containing a prime above $`Y`$ or a power $`p^k`$ with $`p\le Y`$ cost at most this full sum times
$`\sum_{p>Y,\ p\mid v}1/p+\sum_{p\le Y}1/p^k`$. All remaining divisors are bounded for fixed $`k,Y`$.

We use a further cap on the number of raw partners at a fixed anchor hit $`(v,m)`$ in (1). The weighted mass from anchors with more than $`B_0`$ partners vanishes in upper limit as $`B_0\to\infty`$. To see this first fix $`T'`$ and consider $`(n_w,w)>T'`$. Where at least half the partners have this property the cost is at most twice the full exceptional cost at the second label. Otherwise the remaining partners account for at least half the total and number more than $`B_0/2`$. At any center at most $`T'`$ labels have numerator gcd at most $`T'`$. Replacing each center by its winner on the list only decreases the error. Thus the raw pairs in this case cost at most $`2JT'`$ times the full winning pair mass with winning count above $`B_0/(2T')`$ at radius $`K`$. Use [the narrowed tail](../cusp-pairs/lift.md#2-a-narrow-count-tail), first letting $`B_0\to\infty`$ then $`T'\to\infty`$.

## 2. Splitting by a prime power

For each partner put $`g=(w,V)`$ and

```math
\beta=g/(g,\gamma),\qquad
\delta=\gamma/(g,\gamma).
```

Fix a prime cutoff $`Y`$ and a positive integer $`k_0`$. For this anchor assign each label with a prime $`p>Y`$ dividing $`\beta`$ to one such prime $`P=p`$. Among the remaining labels, if $`p^{k_0}\mid\beta`$ for some $`p\le Y`$, assign it to one such $`P=p^{k_0}`$. These choices depend only on $`v,J,w`$. All unassigned labels have bounded $`\beta`$.

For an assigned group $`P=p^k`$ put $`P_*=p^{\nu_p(\gamma)+k}`$, so $`P_*\mid g`$ throughout that group. We can omit it if $`P_*>D_0/J`$ since $`Jg\mid d_0`$. Put $`A=V/P_*`$.
When $`r=(m/J)^{-1}\bmod V`$, the number of partners in this group depends only on $`y=r\bmod A`$. Explicitly define $`C_P(y)`$ on unit $`y`$ by counting $`w`$ in the group together with

```math
1\le |d'|\le D_0/(Jg),\qquad
d'y\equiv w/g\bmod V/g.
```

Set it to zero on nonunits. This is well-defined because $`V/g\mid A`$. It counts precisely the allowed displacements in (1) with $`d_0=Jg d'`$. There is at most one per $`w`$ for large $`N`$. Necessarily $`d'`$ is a unit modulo $`V/g`$. Thus for $`x_P`$ the size of the group divided by $`N`$,

```math
\frac1A\sum_{y\bmod A} C_P(y)\ll x_P/q, \tag{4}
```

since the proportion of residues for any fixed $`w,d'`$ is at most $`g/V`$.

Keep only groups with $`C_P(y)\le B_0`$ at that residue. This is a selection of individual groups at each anchor hit and its loss is bounded by the cap error in §1. Use the signed count $`S_v`$ of [the lift estimate](lifts.md#2-the-signed-count) for each kept group, with the two directions fixed by $`v,J,P`$. For each displacement and each inverse $`r`$ the length in $`t`$ is $`2/(qNv)`$. Thus after weighting by $`q^2`$, the signed contribution of this group at this label $`v`$ is precisely

```math
\frac{2q}{JN}\ \frac1A\sum_{y\bmod A}
C_P(y)1_{\{C_P(y)\le B_0\}}\mathcal S_P(y).
```

By (4), Cauchy and [the squared bound (2)](lifts.md#2-the-signed-count), this has absolute value at most

```math
O\left(\frac{\sqrt{B_0 x_P}}{N p^{\lceil k/2\rceil/2}}\right).
```

The labels in the groups are disjoint. Summing and applying Cauchy again gives the following bound on the absolute sum over all anchors and assigned groups,

```math
\ll \sqrt{B_0}\left(
  \frac1N\sum_{v\in\mathcal V}
\sum_{\substack{p\mid v\\p>Y}}1/p
  +\sum_{p\le Y} p^{-\lceil k_0/2\rceil}
\right)^{1/2}. \tag{5}
```

This holds for sufficiently large $`N`$ at each fixed $`q,L`$ and the constant is independent of both parameters. The upper limit is arbitrarily small by (2) for fixed $`B_0`$ on choosing $`Y`$, then $`k_0`$.

## 3. Unassigned groups

For each of the remaining bounded values of $`\beta`$, keep all raw partners without a cap. Use the single translation of [the residual estimate](residual.md#1-the-normalized-average). Its signed contribution at fixed $`v,\beta`$ is

```math
\frac{2q}{JN}\ \frac1N\sum_g\
\sum_{\substack{w\in W\\(w,V)=g}}\mathcal A_g(w/g).
```

The prefactor follows again from the length $`2/(qNv)`$ and the normalization $`R=V/N`$ of $`\mathcal A_g`$.

For bounded $`\delta`$ this contribution summed over all anchors vanishes at fixed $`q,L`$, by [the fixed-height argument](residual.md#3-summation). For $`\delta>T`$ the cost summed over all anchors is

```math
\ll_{\beta,J}
  \left(\frac1N\sum_{v\in\mathcal V}
  \sum_{\substack{\delta\mid v\\\delta>T}}
1/\delta\right)^{1/4}+o(1)
```

by [the residual bound (1)](residual.md#1-the-normalized-average) and Hölder. This vanishes in upper limit as $`T\to\infty`$ by (3). Thus for any fixed choices of $`Y,k_0`$ the entire unassigned contribution vanishes.

## 4. Translated terms

Choose $`\phi,\psi`$ at least one on the projections of any given bounded witness window, enlarged under [the change to the centered lattice](../slope-palm/anchor.md#1-the-centered-lattice). The two signed tests used above are bounded below by $`-2\phi(0)\psi(0)`$ after summing over nonzero points of that lattice. Each sum is nonnegative and counts the desired witness with weight at least one unless some point $`(x,z_0)`$ occurs with

```math
L-A_0\le |x|\le L+A_0,\qquad |z_0|\le A_0.
```

The [translation removal](../slope-palm/composite.md#4-removing-the-translation) gives vanishing upper limiting mass of all raw pairs in (1) with this exception as $`L\to\infty`$, at fixed $`J`$. It applies to the whole annulus displayed here. In detail, remove the second numerator gcd above a cutoff $`T'`$, then compare to the unrestricted winning pair measure with multiplicity at most $`JT'`$. The large-horizontal-coordinate and small-centered-vertical-coordinate estimates use only the annulus radii and this domination. Finally send $`T'`$ to infinity. The argument incurs no multiplicity for the different translation directions, since each raw pair is used at most once.

Indeed for any desired error first keep finitely many $`J`$, then choose $`H`$ for the deletion and $`B_0`$ for the cap in §1. Choose $`Y,k_0`$ for (5). For these fixed choices the unassigned contribution vanishes, while (5) bounds the remaining signed sum uniformly in $`L`$ after the bracket limit. Let $`L\to\infty`$. The total mass of winning pairs with both errors at most one and a witness in the given bounded window is therefore arbitrarily small. This proves the exclusion required in [the conditional pair theorem](../slope-palm/README.md#2-proof-of-the-theorems).
