# Varying the row exponent

[Main results and proof index](README.md)

We prove [Theorems 2 and 3](README.md#2-an-interval-of-attained-heights). The possible pairs of height and regular row exponents form a compact subset of $`[0,1]^2`$, allowing subsequences. Indeed choose a sufficiently late instance of each family along a converging sequence of pairs, with all errors in exponents tending to zero. This proves closedness. In particular the boundary minima $`L(\lambda)`$ exist.

## 1. The family at a threshold

Fix a threshold $`\rho>0`$ not exceeding the greatest regular row exponent. In this proof take $`h=L(\rho)`$ and among the families there with row exponent at least $`\rho`$ take the greatest row exponent $`r`$. Thus $`r\ge\rho`$. Put

```math
\theta=h-r,\qquad H_0\le\theta<h,
```

using [the marked row bound](minimum.md#4-the-minimum-among-all-primes) with the trivial mark. Work in a regular critical family at these exponents, imposing (5) of [the minimum proof](minimum.md#the-prime-of-least-exponent). Write $`s_c=|c|/P_c`$ and use analogous notation at the other two positions.

Two properties of [the minimal height argument](../raw-walks/minimal.md) remain valid at this threshold.

1. On every set of ordered row pairs of exponent $`2+h+r`$, the projection (6) gives a critical family at height $`h`$ after passing to primitive equations and a full restriction, with only subpower loss in height and regular row exponent $`r`$.
2. On a full restriction,

```math
[s_c]\le r,\qquad
s_c\text{ is specified by }x,y,P_c. \tag{9}
```

As before, specified means contained in a subpower list. These assertions hold with all permutations of the positions.

Here are details of the threshold change. Consider the row $`x,z,b`$ in (6). Maximize the exponent $`f`$ of $`F\mid c`$ specified by this row, keep one choice per row, and regularize. In the ordered pairs of completions one may impose that the gcd of the two copies of $`c/F`$ is subpower while retaining the pairing exponent. Otherwise the divisor list of a chosen first completion specifies a larger factor on a full restriction of second completions, as in [the common divisor test](../raw-walks/minimal.md#1-a-divisor-fixed-by-a-row). Thus the content of (6) is $`F`$ times a rational of subpower height, since it is divisible by $`F/(F,b)`$ and divides $`J(c_1,c_2)`$. The regularized family after division has height $`h-f`$ and can be taken with row exponent at least $`r`$, by [the projected row argument](../raw-walks/minimal.md#2-the-multiplicity-after-division). Indeed a first record fixes $`x,y_1,c_1,F`$, hence the normalized coefficient opposite $`x,y_1`$ up to subpowers. Different partners give different $`y_2`$. Rows with fewer than $`N^{r-\epsilon}`$ choices therefore cost at most $`N^{2+h+r-\epsilon+o(1)}`$ pairs for fixed $`\epsilon>0`$.

This gives $`f=0`$ by minimality of $`L(\rho)`$, since $`r\ge\rho`$. Now on any full-exponent collection of pairs we may impose subpower content by the same common divisor test. The same row argument gives exponent at least $`r`$, and it equals $`r`$ by the choice of the greatest exponent at this height. This proves the first property. The second follows exactly as [in the large-prime argument](../raw-walks/minimal.md#3-using-the-large-prime), using the exclusion $`f=0`$ and the odd path theorem.

## 2. Complete and partial profiles

As in [the prime prescription](minimum.md#4-the-minimum-among-all-primes), use the projection (6) forcing any profile of size $`r`$ into its first coefficient. The two properties of §1 show that the primes survive primitive normalization and fill the cofactor after removing the largest prime. The largest prime has exponent $`\theta`$. One may then place this coefficient in the role of $`c`$, repeat the projection forcing any other profile of size $`r`$, and retain the initial profile and largest prime in both copies of $`c`$. This proves the two-profile assertion at these $`h,r`$.

Now fix $`0<\lambda<r`$. We will obtain a regular critical family with

```math
\text{height }t=\theta+\lambda,\qquad
\text{row exponent }\lambda. \tag{10}
```

Take two profiles of size $`\lambda`$. Enlarge the first by a further entry $`r-\lambda`$ and arrange it in $`|c|`$ at height $`h`$ by the first projection above. On each record take a divisor $`W`$ of $`|c|`$ consisting of $`P_c`$ times just the primes from the first, unenlarged profile, so $`[W]=t`$.

After full restriction and regularization the settings $`(x,y,W)`$ have degree exponent $`r`$ by (9), since $`W`$ determines $`P_c`$ and $`c`$ has subpower many divisors. This gives a total of $`N^{2+h-r+o(1)}=N^{2+\theta+o(1)}`$ different settings.

Use the key

```math
\left(x,d,\frac{y}{W/d}\bmod x/d\right),\qquad
d=(W,x).
```

The denominator is invertible modulo $`x/d`$ and $`d`$ is subpower by (5). By [the key multiplicity calculation](../marked-rows/keys.md#3-the-projection), on a full restriction each key belongs to $`N^{r-h+t+o(1)}=N^{\lambda+o(1)}`$ settings. Here $`U=T=1`$, $`2h-t\le2-A<\mu-1`$ and $`r>h-t`$. Ordered pairs in the same key with different labels give $`N^{2+t+o(1)}`$ different equations (8).

We can simultaneously force the second profile into $`k`$ in (8). Use [the extra prime argument](../marked-rows/prime.md#1-retaining-both-divisors), taking products instead of individual primes as in [the minimum proof](minimum.md#4-the-minimum-among-all-primes). In detail first shrink the exponents to sum $`u<\lambda`$. For all but a vanishing proportion of the products $`D`$ we keep at least half the settings on imposing $`(D,xW)=1`$. For each such product, group within each key by $`y/W\bmod D`$. Cauchy–Schwarz gives at least $`N^{2+t-u-o(1)}`$ ordered pairs. Equal labels in one key cost only $`N^{2+\theta+o(1)}`$ by [the equal-label estimate](../marked-rows/keys.md#1-keys). For other pairs $`D\mid k`$ and each pair occurs at most subpower times. Sum over $`N^{u+o(1)}`$ products, letting $`u`$ tend to $`\lambda`$ slowly. The equations still attain the full count exponent, since the two settings are recovered directly.

## 3. Why the selected pairs keep the prescribed primes

We claim the content in (8) can be taken subpower on retaining the count exponent. In fact we may assume

```math
(W_1,W_2)=1. \tag{11}
```

Every prime of $`W`$ belongs to a fixed finite list of positive exponents. Thus $`d=1`$ eventually. A prime common to both $`W_i`$ divides $`k`$ as well. It cannot be one of the largest primes on a collection retaining exponent $`2+t`$, by [the content bound](minimum.md#1-a-prime-retained-on-division).

Suppose a prime of exponent $`f>0`$ in the first profile is common on such a collection. At each key choose a single prime $`p`$ of this type retaining the most pairs there. The resulting count exponent is still $`2+t`$. Indeed one may first choose one first setting at the key with the most such partners. This loses at most $`N^{\lambda+o(1)}`$ in the total count. A bounded list of primes of that setting then gives a choice of $`p`$ retaining $`N^{2+t-\lambda+o(1)}=N^{2+\theta+o(1)}`$ partner settings in aggregate. Every two of the retained partner settings at a key have this same prime factor. By Cauchy–Schwarz on the $`N^{2+\theta-\lambda+o(1)}`$ keys there are $`N^{2+t+o(1)}`$ pairs sharing the chosen prime, counting all pairs of settings there regardless of the extra profile condition on $`k`$.

Replace each of these settings by $`(x,y,W/p)`$. All settings at the old key give the same new key since $`y/(W/p)`$ is $`p`$ times the old residue modulo $`x`$. The replacement has subpower multiplicity. Indeed $`W/p`$ still gives $`P_c`$, so the new setting specifies $`c`$ by (9), hence $`W`$ up to subpower choices. The new settings therefore have key second moment at least $`N^{2+t-o(1)}`$. But [the upper bound by shorter equations](../raw-walks/prepare.md#2-counting-representations) gives at most $`N^{2+t-f+o(1)}`$, a contradiction. Its hypotheses hold here with $`U=1`$ and denominator $`W/p`$ of exponent $`t-f`$. This proves (11) by considering all entries of the profile.

Thus after (11) we have primitive records at the new height $`t`$ retaining both profiles. The first profile is carried on each of the two endpoint coefficients, with largest prime exponent $`\theta`$. The second profile belongs to the cofactor of the central coefficient, whose largest prime exponent is at least $`H_0`$ by Theorem 1, hence larger than every profile entry. This gives the upper bound $`t-\lambda=\theta`$ for the latter largest prime exponent.

At a row $`x,y_1,W_1`$ in the new equations, the opposite coefficient fixes the old setting and hence the old key. There are at most $`N^{\lambda+o(1)}`$ choices of $`y_2`$ there. Conversely the number of these rows is at most $`N^{2+\theta+o(1)}`$, so on regularization their degree exponent is exactly $`\lambda`$. The common row exponent is thus $`\lambda`$, proving (10).

## 4. The boundary

Let $`\lambda`$ tend to zero in (10). By compactness of the attainable pairs, height $`\theta`$ and row exponent zero are attained together. As in [the zero-degree case](minimum.md#2-a-cofactor-determined-by-two-labels-and-the-prime), each coefficient is then a prime times a subpower integer on a full restriction.

This proves Theorem 2 by taking $`\rho`$ equal to the greatest row exponent. For arbitrary $`\rho>0`$, we must have $`r=\rho`$ in §1. Otherwise taking $`\lambda=\rho`$ in (10) would contradict minimality of $`L(\rho)`$ since $`t<h`$. Thus at height $`L(\rho)`$ every regular row exponent at least $`\rho`$ equals $`\rho`$, and the exact profile assertion of Theorem 3 follows from §2.

For $`0\le\lambda\le \rho`$ we have proved

```math
L(\lambda)\le L(\rho)-\rho+\lambda.
```

This gives monotonicity as claimed. If $`\lambda`$ increases to $`\rho`$, by compactness the left limit of $`L`$ is attained at row exponent $`\rho`$ and so is at least $`L(\rho)`$. The reverse inequality holds by monotonicity. This proves left continuity and finishes Theorem 3.
