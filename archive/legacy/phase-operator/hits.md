# Application to triples of hits

[Operator estimate](README.md) · [Iteration](growth.md) · [Filling the circle](circle.md)

## 1. Selecting records

Take at most $`C_0 N`$ distinct positive integer speeds of arbitrary size and $`t`$ uniform modulo one. Use hits $`|vt-n_v|\le T/N`$ with $`n_v`$ integral, taking one common lift of $`t`$. Fix $`C_0,T,B>0`$ and $`0<\theta,\gamma\le1`$, and write $`L=\log N`$. Consider any ordered triple $`x,y,z`$ of hits at distinct centers $`n_v/v`$, with $`x\ge y`$. Use its primitive integral normal $`(a,b,c)`$ orthogonal to both the speed and the numerator vector, with $`c>0`$. Require

```math
e^{L^\theta}\le h=\max(|a|,|b|,c)\le N^B,\qquad
X=x/(x,y)\ge Nh\exp(L^\gamma).
\tag{13}
```

Select at most one such triple by any measurable rule at each time. Use the records in [§1 of the statement](README.md#1-setup), grouped by pair $`x,y`$ and dyadic band $`H/2<h\le H`$, with weight $`N^2`$ times the probability of that selection.

**Corollary 3.** Delete selections of total probability $`o(1)`$. In every remaining nonempty group, with $`M=H`$, we have

```math
X\le N^{2B+5},\qquad
d=2D_*/W\le H^{-1+o(1)},\qquad b=H/X\le 2\exp(-L^\gamma)/N.
\tag{14}
```

Thus (10) applies to sampling the third label conditionally in this group followed by a uniform multiplier up to $`H`$. The deletion is performed once before choosing any test functions, perturbations or starting sets.

Indeed take $`0<\eta<\min(\theta,\gamma)/4`$. The [normalization and pair estimate](../relative-digits/progressions.md#1-normalization) through its equation (6) give after deletion of probability $`o(1)`$ the bound on $`X`$ and

```math
HD_*\le\exp(4L^\eta).
```

As in [Counting distinct sums, §1 of the application](../phase-dilates/hits.md#1-reduction-to-a-fixed-pair), these steps hold before any restriction to additive structure. Drop groups with $`W<\exp(-L^\eta)`$. This costs $`O_{C_0,B}(L\exp(-L^\eta))`$ since there are $`O_{C_0,B}(N^2L)`$ groups and the normalization factor is $`N^2`$. The remaining assertions follow from (13).

## 2. Consequences

For example, for any nonempty set $`U`$ of at most $`N`$ integers, add one step from a remaining group, with any of the allowed corrections by $`x,y`$. Even for an arbitrary initial choice of $`U`$, every set capturing half the resulting distribution from uniform input on $`U`$ has size

```math
\gg_C\min(H^{1-o(1)}|U|,X/H).
```

For a fixed $`\sigma>0`$ and groups with $`H\ge N^\sigma`$, take any fixed integer $`k>(2B+5)/\sigma`$. The sum of $`k`$ independent steps from the group, starting from zero, has squared $`\ell^2`$ norm $`O_{C,k}(H/X)`$ by (11) and (14). In particular it needs $`\gg_{C,k} X/H`$ positions to carry half the mass.

There is also a conclusion for the phases at **every** location, proved in [Filling the circle](circle.md).

## 3. Representing an entire subgroup

The deletion for (14) can be made so that (19) holds within **each** remaining group further split by $`G=(x,y,z)`$, with

```math
k=O_B(1+L/\log H).
```

Indeed the same [normalization](../relative-digits/progressions.md#1-normalization) ensures $`u\le\exp(L^\eta)`$ and $`z\le x\exp(L^\eta)`$. There are at most $`\exp(L^\eta)`$ possible values of $`u`$ for a given pair. Drop refined groups of weight below $`\exp(-2L^\eta)`$, at total cost $`o(1)`$. On each remaining refined group $`D_*/W\le H^{-1+o(1)}`$, and (15) admits the displayed choice. For $`|v|\le x`$ in (19) the remaining coefficient satisfies $`|l|\le H^{1+o(1)}`$ by substitution. The same argument works on any fixed positive fraction of each refined group's weight.

In particular if $`H\ge N^\sigma`$ for fixed $`\sigma>0`$, a bounded number of third labels together with the fixed pair suffice to represent each such $`v`$. The choice here may depend on $`v`$. [Theorem 5](basis.md) gives a fixed list if signed coefficients are allowed.
