# Paying for the changes from primitive partners

[Main results and proof index](README.md)

Keep the notation of the [lower rows](rows.md), with $`U=U_{210}`$, $`c=1/3`$, $`Q=2-s`$ and $`t=\min(s,2/3-2s)`$. Suppress the speed law subscript when unambiguous. The estimates hold for the ordinary law and all [allowed active levels](weights.md).

## 1. Two basic tests

At a lower gap in $`U_6`$ we have

```math
\boxed{\quad
  \tfrac32s\ge D+E(s)+B(s)-\tfrac12 B(t).
  \quad} \tag{1}
```

At a gap in $`U`$ with any active prime at least eleven, we also have

```math
\boxed{\quad
  \tfrac32s\ge D+E(s)+B_U(s)-\tfrac{13}{70}B_0(t).
  \quad} \tag{2}
```

Recall that $`B_U=(24/35)B_0`$, so the two estimates retain at least $`B(s)/2`$ and $`B_0(s)/2`$, respectively. The estimates differ because the first retains a portion of the speeds at all residues at five and seven, while the second retains more of the speeds prime to both.

Write the real first position of a changed row as $`x=c+r`$, $`0<r<t`$. Where the density has been raised, the original simultaneous absence probability at $`h,2h`$ is positive. By the primitive-partner test, almost every primitive partner at real position $`Y=2-y`$ is occupied when

```math
2r-c<y<r. \tag{3}
```

Indeed this is $`C-x<Y<3-2x`$. We first use just $`0<y<t`$, so the partners lie between $`Q`$ and two.

At two and three we will choose primitive classes. At each larger unrestricted prime $`p`$ couple the two divisibility indicators to be disjoint, with probabilities $`1/p,1/p,1-2/p`$ for only the first, only the second, neither, respectively. Then use independent conditional digits. At primes dividing the inactive denominator both labels are units. This gives an absolutely continuous coupling relative to the original product. The changes from independent Haar pairs have summable total variation, of order $`1/p^2`$ at unrestricted primes and $`1/p`$ at denominator divisors. The latter reciprocals sum to a finite number almost surely. Thus finite replacements are absolutely continuous and converge in total variation. The other compact labels can be sampled independently. The same construction applies with any specified disjoint classes at five and seven.

If a prime is active, fill it last after all the other masks. The two divisibility probabilities sum to at most one by [the rate bounds](weights.md#4-primitive-partners). Use disjoint indicators with precisely those two probabilities, then use each position's own conditional digits. This preserves both speed marginals and absolute continuity. In the tagged case the earlier prime has already been assigned, and at most one label is tagged.

For a generic slope in the maps $`y=\lambda(r-a)`$ used below the partner implication holds at almost every $`r>a`$. Indeed the map from $`(r,\lambda)`$ to $`(x,Y)`$ has nonzero determinant there. Hence for each paired choice of source and partner classes the conditional fraction of altered source labels at $`r`$ is at most the mean occupancy at $`Y`$ in the partner class. We can take good slopes approaching a prescribed endpoint. Only an inequality for the integral on the full partner interval is needed in that limit.

The two source classes are the even $`h`$ with $`h\equiv q`$ or $`0\bmod3`$. Each has density $`1/2`$ per unit real length after the normalization by three. For $`h\equiv q\bmod3`$ take $`y=\lambda r`$ with $`\lambda`$ approaching one from below, using odd partners divisible by three. Condition (3) holds since $`t\le2/9<c`$. The partner density is also $`1/2`$, so the cost in this class is at most $`P_{\mathrm{odd}}/\lambda`$ in the notation of the lower count. Pass to the limit to pay it in full. For $`3\mid h`$ the same map into partners in $`U_6`$, of density one, costs at most $`B(t)/2`$. Together with [the row inequality](rows.md#3-counting-the-positions) this proves (1).

## 2. Separating five and seven

Now take $`q\in U`$ with any active prime at least eleven. Choose $`0\le a\le\min(t,c/2)`$. In the class $`3\mid h`$ only use lower partners for $`a<r<t`$. If $`a=t`$ this range is empty. Otherwise use $`y=\lambda(r-a)`$, taking $`\lambda`$ up to

```math
\lambda_*=\frac t{t-a}.
```

The strict inequalities (3) hold at nearby slopes from below throughout the open interval by checking the affine differences at $`a,t`$. At $`a=c/2`$ the first inequality is an equality at the left endpoint only.

Separate the masks at five and seven. We keep the partner in $`U_6`$. Here are the densities per unit of real length, in units of $`1/70`$ of normalized mass.

| Mask at five and seven | Empty | Five only | Seven only | Both |
|---|---:|---:|---:|---:|
| Source | 24 | 6 | 4 | 1 |
| Partner | 48 | 12 | 8 | 2 |

Multiply the target densities by $`\lambda_*`$. Assign the six units from the five-only mask to the seven-only target and the four units from seven only to the five-only target. The remaining capacity of nonempty target masks is $`22\lambda_*-10`$. Assign as much of it as needed, up to $`24`$ units, to the empty source mask. Send any remainder of the empty source and the one unit with both primes to the empty target mask. Each assignment uses disjoint masks. Fractional assignments divide the density of a class in the indicated proportions, using the same conditional law on each portion.

Multiply the conditional occupancy comparisons of §1 by the assigned source densities and integrate. For good slopes below $`\lambda_*`$ the cost assigned to nonempty targets is at most $`\lambda_*/\lambda`$ times their full occupied mass over $`0<y<t`$. In the limit this part is therefore paid by $`B(t)-B_U(t)`$. The cost assigned to the empty target mask is at most

```math
\frac{\max(1,\ 35-22\lambda_*)}{48\lambda_*} B_U(t)
  =\frac{L(t,a)}{70t} B_0(t),\qquad
L(t,a)=\max(t-a,\ 13t-35a).
```

For $`a=t`$ the last cost is zero. Taking $`a=0`$ proves (2), since $`B(s)-B(t)+B_U(t)\ge B_U(s)`$.

## 3. Comparing an upper gap at the same mask

The remaining short part $`0<r<a`$ admits a support test. For $`0<z<c`$ let $`\mathcal B(z)`$ be the family of masks $`S`$ of primes from five up for which the original profile is full almost everywhere on

```math
2<v<2+z,\qquad v\in U_6,\qquad S(v)\cap S=\varnothing.
```

Here $`S(v)`$ records divisibility from five up. The definition uses the original unweighted measure. Write $`b_\eta(z)`$ for the probability of this family in the speed law of the lower test. The endpoint $`z=0`$ can be assigned probability one. By (3) the entire upper interval $`2<Y<2+c-2r`$ is available when $`r<c/2`$. Positive probability of simultaneous absence at $`h,2h`$ therefore requires $`S(h)\in\mathcal B(c-2r)`$. This gives a bound for the cost of the short part.

For a further reduction take $`T`$ to be the mask of the denominator above seven, so any active prime is absent from $`T`$. Put

```math
d(T)=\sup\{z\in[0,c]:F=1\ \text{a.e. at }2<v<2+z
\text{ on }U\text{ with mask }T\}.
```

Use regular conditional measure over masks. Take $`d=d(T)`$, or any larger number up to $`c`$.

For almost every such $`T`$ the primitive-partner test holds for the law of an upper partner in $`U`$ of mask $`T`$ paired with the speed law avoiding $`T`$. To see this, start with a speed and an independent upper partner. Condition the latter to be in $`U`$, disintegrate its mask, and then restrict the first speed to avoid this mask. This restriction has positive conditional probability for almost every mask. For an active prime also condition the upper label to be a unit there, and change the first speed law by its absolutely continuous tilt. The resulting joint law still satisfies the original implication for almost every $`T`$, even though a fixed mask usually has probability zero. Thus at $`r<(c-d)/2`$ no change to the speed density is needed. Otherwise the profile on mask $`T`$ would be full throughout an upper interval of width $`c-2r>d(T)`$.

Combining these observations with §2 gives the simultaneous tests

```math
\boxed{\qquad
  \frac32s+W_d(a)+\frac{L(t,a)}{70t}B_0(t)
  \ \ge\ D+B_U(s)+E(s),\qquad 0\le a\le\min(t,c/2),
  \qquad} \tag{4}
```

where

```math
W_d(a)=\frac12\int_{\min(a,(c-d)/2)}^a b_\eta(c-2r)\,dr.
```

The factor $`1/2`$ is the normalized density of the even multiples of three. One may argue at a countable dense set of $`a`$ and use continuity. A larger width $`d`$ can in particular be a first upper gap width at almost any fixed finer choice of the denominator coordinates.

Two choices illustrate (4).

* At $`2t+d\le c`$, take $`a=t`$ to retain $`B_U(s)`$ in full with no loss.
* At $`a=6t/17`$ the two entries of $`L`$ agree and $`c-2a\ge3/17`$ since $`t\le2/9`$. Thus

```math
\boxed{\quad
  \left(\frac32+\frac3{17}b_\eta(3/17)\right)s
  \ge D+\frac{23}{34}B_0(s)+E(s).
  \quad} \tag{5}
```

If $`d\le3/17`$ the $`b_\eta`$ term can be omitted. More precisely, before replacing $`t`$ by $`s`$, the cost from §2 is at most $`11 B_U(t)/816`$. It can also be bounded by $`11t/1190`$ by paying outright for the source mask containing both primes.

## 4. A bound independent of the chosen speed law

Let $`\mu_i`$ be the probabilities of the four masks $`i`$ at five and seven under the ordinary unconditioned law. Put $`\rho_i=\prod_{p\in i}(1-1/p)`$ and let $`\bar H`$ denote the original $`H(c)`$ before conditioning or tilt. In the setting of §2, uniformly over all the permitted speed laws,

```math
b_\eta(z)\le\sum_i\mu_i\,
  \frac1{1+100\big(10\rho_i z/(11\bar H)-1\big)_+},
  \qquad 0<z<c. \tag{6}
```

At $`\bar H=0`$ use zero. Without an active prime the factor $`10/11`$ can be replaced by one.

The family $`\mathcal B(z)`$ is increasing in $`S`$, so one may restore all avoided inactive tail primes to their ordinary Bernoulli laws and include the active prime $`p`$ in the first mask unconditionally. This enlarges the original mask in a coupling, including when the active tilt depends on a tag. Conditional on the first explicit mask $`i`$, couple the ordinary tails off $`p`$ by the disjoint coupling of §1. In the second mask take explicit primes conditioned to avoid $`i`$, and exclude $`p`$. With no active prime omit the restrictions at $`p`$.

On the first mask use the indicator of the family. On the second use the conditional mean deficiency $`1-F`$ on $`U_6`$ at $`2<v<2+z`$. Their product vanishes almost surely by disjointness and the absolute continuity proved in §1. Write $`b`$ and $`e`$ for their respective means. Then

```math
1-e\le\frac{\bar H}{\rho_i(1-1/p)z}.
```

In fact this is simply the bound obtained by retaining the second mask class in the total upper occupancy.

For any two functions of the coupled tails the absolute covariance is at most $`1/10`$ times the product of standard deviations. For a finite product expand in the orthonormal basis of products of centered, standardized divisibility indicators. Only matching subsets contribute to cross expectation, and a nonempty subset contributes the product of $`-1/(q-1)`$ over its primes $`q\ge11`$. Apply Cauchy-Schwarz, then pass to the full product by approximation. Independent choices on the second explicit mask can first be averaged out.

Consequently $`be\le\sqrt{b(1-b)e(1-e)}/10`$. Solving for $`b`$ and using $`1-1/p\ge10/11`$ gives (6) on averaging over $`i`$. This also shows directly why the family is null at $`\bar H=0`$.
