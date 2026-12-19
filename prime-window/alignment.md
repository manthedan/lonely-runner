# Squares on short sectors

[Main results and proof index](README.md)

Keep the assumptions of [Mixed](mixed.md), in particular the original range of [Decomposition](decomposition.md). We use one more classification of the supports. It is made before assigning the windows. All exponents in this chapter are to base $`H`$. Fix

```math
\delta_0=10^{-3}.
```

A role of height $`h\le H^{1/4}`$ is called heavy. For a larger height choose a partition of the admissible labels into heavy and light as follows. For each integer $`Y`$ with

```math
H^{-\delta_0}\le Y/h\le H^{\delta_0}
```

and at least $`NH^{-\delta_0}`$ labels divisible by $`Y`$ in the input list at this height, include all its multiples in the heavy part. All other labels are light. Each role considered below is entirely heavy or entirely light. Restrictions by coprimality separation and any nonnegative weights do not alter this classification. In particular at larger height:
* a heavy role lies in the union of multiples of $`\lesssim H^{\delta_0}`$ possible $`Y`$;
* for a light role, every such size $`k`$ satisfies $`\mu_k< H^{-\delta_0}`$, where $`\mu_k`$ counts actual support multiples divided by $`N`$.

Use a tolerance $`s<\delta_0/100`$ for all heavy roles in Decomposition. Light roles may use any tolerance below $`\delta_0/100`$, including one much larger than $`s`$. All light roles have $`L_0=0`$ by (2) there. Smooth coefficients are uniformly subpower, with the usual fixed supports.

## 1. Setup

Take one designated heavy role of height $`h_0`$ and a positive integer $`K`$ satisfying

```math
H^{-14s}\le K/h_0\le H^{4s},\qquad \mu_{0,K}\ge H^{-4s}.
```

The sector $`E`$ is contained in the common arcs with

```math
K\mid q,\qquad H^{-30s}\le q/(Hh_0)\le H^{30s},\qquad
|u|\le (H/h_0)H^{8s}. \tag{1}
```

These contain the corresponding parts of $`L_0`$. There are $`\lesssim H^{4s}`$ choices of $`K`$. The designation costs an amplitude $`\lesssim H^{-1+4s}`$.

For another role write $`R`$ for its residual. Use the decomposition into projected components at exact $`k,d,r`$ and specified primes as in Decomposition. We will consider the ordinary test with exponent at most $`\beta_*`$, and also individual components where one **additional** prime $`\pi\mid q`$ is specified in the multiplier. In the latter case insert $`\pi`$ into $`D_0`$ in Decomposition, and require that it is outside any ordinary window used here. An ordinary test may be absent. We do not need a sign estimate in this chapter, since the additional primes considered all divide $`q`$. Any included set of components may be used, for instance only the components in $`L_0`$. Conditions may be imposed separately on each $`q`$, independently of its numerator.

The following estimates use sums of squared absolute values of components on $`E`$. We allow the choice of $`\pi\mid q`$ in such sums. The number of indices at each $`q`$ is subpower, so these bounds imply the same ones for squares of sums. We can split into dyadic bands for the offset $`U\asymp\max(1,|u'|)`$, $`u'=hu/(QH)`$, and into two cases:

* For $`r=1`$ on $`|u'|\le H^\eta`$ keep the whole component, called a constant here.
* Otherwise expand into summands with $`a'\mid d/D_0`$ in [the projector formula](../speed-energy/projection.md#2-a-projected-kernel). We call these the operator summands.

**Whole component bound.** Before expanding $`a'`$, the sum of squares integrated by $`\mathcal I`$ is

```math
\lesssim\mu H^{1+\eta}/Q. \tag{2}
```

Indeed at fixed $`q,u,k,D_0`$ sum over exact conductors by orthogonality on the reduced numerator. This costs the square of the unprojected sum for these $`k,D_0`$, even if only some conductors are used. The central subtraction deletes a whole $`k`$-group. For the resulting sum over $`q`$, use disjointness and Parseval as follows. Expand $`(v,q/D_0)=k`$ into conditions $`ke\mid v`$, $`ke\mid q/D_0`$ by Möbius inversion. Expand out exclusions of primes dividing $`q`$ in an ordinary window by subtracting the corresponding specified terms. All expansions at a point have subpower length. For each fixed $`ke`$ and choice of specified primes, the sum on all remaining angles is bounded by the integral over the full circle with these restrictions. The square integrated by $`\mathcal I`$ costs at most a subpower times $`\mu_{ke}H/(Q D_*)`$, where $`D_*`$ is the product of the one or two specified primes, or one when absent. This uses the product divisor bound as in [Decomposition (1)](decomposition.md#1-linear-decomposition). Summing gives (2). The same proof covers restrictions $`\pi\mid v`$ or $`\pi\nmid v`$ for a specified multiplier prime $`\pi`$, also when that prime is the only one specified.

We may also remove the condition on ordinary primes dividing $`q`$, by keeping the full ordinary window together in (2). In fact the same argument allows further individual label restrictions $`\pi\mid v`$ or $`\pi\nmid v`$ with $`\pi\mid q`$ even when no multiplier condition involving $`\pi`$ is imposed. Sum $`\mu_{\operatorname{lcm}(ke,\pi)}`$ by divisor counting in the restricted terms. For the unrestricted term use that only a subpower number of $`\pi`$ occur at a point.

## 2. The threshold conclusions

We state the calculation for parameters tending to zero, so that the separation needed between windows can be read directly. For each fixed set of parameters take a sequence $`H\to\infty`$ and dyadic selections, with brackets denoting limits of exponents along it. Pass next to an outer limit as

```math
s,\ \beta_*,\ \Delta,\ \epsilon,\ \eta\to0,
  \qquad \Delta,\epsilon,\eta\le s.
```

We say that a piece reaches threshold if its $`\mathcal I`$-square on $`E`$, relative to $`\mu`$, has limiting exponent at least $`1-100s`$ on the first sequence. In applying this criterion one can discard any pieces below threshold, with the other role controlled by (2). Indeed Cauchy then gives a power saving even after paying $`H^{4s}`$ choices of $`K`$ and the amplitude $`H^{-1+4s}`$. For an expansion in $`a'`$ we always discard the sum of the small pieces first, so the retained sum still obeys (2). All sums over dyadic ranges or divisor choices at a point are subpower.

Let $`\beta'`$ be the exponent of the ordinary window if remaining active at the index under consideration, and zero if absent or already specified. Put

```math
w=[K/(K,kr)],\qquad f=[a'],\qquad z=[Q],\qquad c=[d],
  \qquad C=[rU].
```

Use $`f=0`$ for constants.
For every other role in which the **whole** selection reaches threshold we claim the following.
1. We have $`[h]\ge[h_0]-O(s)`$. Every threshold piece then has

```math
w+|[kr]-[K]|+|c-1|+z+f=O(s+\beta'). \tag{3}
```

The constants are absolute, including for $`\kappa\to0`$.
2. A threshold piece in a light role must be an operator summand. It satisfies (3) with $`O(s)`$ alone, and $`\beta'=O(s)`$.
3. For a heavy role with $`h>H^{1/4}`$ there is a label $`v`$ in its support with

```math
[K/(K,v)]\le 10\delta_0,\qquad [h]\le[K]+10\delta_0. \tag{4}
```

We record two refinements. On operator summands satisfying (3), consider a distinguished prime $`\pi\mid q`$ with $`[\pi]=\gamma`$ and $`\pi\nmid K`$, where $`s+\beta'=o(\gamma)`$ in the outer limit. A restriction to labels $`\pi\mid v`$ prevents reaching threshold. For constants the same assertion holds. Also the operator upper bounds leading to (3) continue to hold, with the same $`\beta'`$, if on an individual summand the multiplier is further restricted to multiples of a prime $`\pi\mid q`$ coprime to $`r`$ and outside the ordinary window. For this last assertion one does **not** change $`k,d,r,a'`$ or $`D_0`$ after imposing the restriction. If it is not automatic, it simply restricts the new multiplier to multiples of $`\pi`$.

## 3. The height comparison

For a fixed offset $`u`$, the reduced fractions with $`K\mid q`$ retain spacing at least $`K/q_{\max}^2`$ after translation by this offset.
In the proof of (2) apply the additive large sieve in place of the circle integral. After integrating in $`du`$ the bound becomes

```math
\lesssim \frac{H^{1+8s}}{h_0}
  \left(NhH/Q+q_{\max}^2/K\right)\frac{\mu}{NHQ}.
```

The second term has exponent relative to $`\mu`$ at most $`2-3+O(s)`$ by (1). The first term therefore gives $`[h]\ge[h_0]-O(s)`$.

## 4. Operator summands

Take brackets at fixed parameters and write $`a=[h]`$, $`a_0=[h_0]`$, $`b=[k]`$, $`t=a-b`$, $`v_0=-[\mu_k]`$. In particular

```math
\begin{gathered}
t\ge -v_0,\quad v_0\ge0,\quad f\ge\max(0,c+z-1+\beta'),\\
[r]=1+a_0-b-c+O(s),\qquad
[U]\le\max(0,a-a_0)+O(s),\qquad C\le1+t-c+O(s).
\end{gathered}
```

The bound on $`f`$ uses that every contributing multiplier in the remaining ordinary test is at least of exponent $`\beta'`$ in the operator of length $`L=Ha'/(Qd)`$. It also holds for the absence of a test. Write $`W=K/(K,kr)`$. This divides $`d`$ and is a divisor of the fixed $`K`$, so we may take its exact value. At fixed $`k,r`$ there are at most $`H^{c-w+o(1)}`$ choices of $`d`$. At fixed $`k`$ the condition $`K/W\mid kr`$ gives a count of $`r`$ of exponent at most $`1-c+w+O(s)`$. In particular

```math
c\le1+w+O(s). \tag{5}
```

The squared norm sum of [Mixed (4)](mixed.md#3-the-other-projections) has spacing loss of exponent $`O(s)`$. Indeed

```math
b+2[r]+[U]-3-a\le a_0-1-b-2c+O(s).
```

The first norms satisfy $`\sum_{k,r}\sup m^2\lesssim \mu H^{1-c+w-v_0+O(s)}`$ by the count of $`r`$ and $`m\lesssim\mu_k`$. The suprema in these sums cover all the divisor restrictions. For a fixed extra label condition involving $`\pi`$ we may simply start with that restricted label list in these norm estimates. Even for varying $`\pi\mid q`$, the bound with no saving persists for the restriction $`\pi\mid v`$, by summing the bounds for fixed $`\pi`$ using $`\sum_\pi \mu_\pi\lesssim\mu`$. In the first norm sum this uses $`\sum_{k,\pi}\mu_{\operatorname{lcm}(k,\pi)}\lesssim\mu`$. Subtraction gives the same for the complementary label condition.

The lifting prefactor times $`T/L`$ is at most $`1/a'`$ up to subpower losses, for $`T=h/k`$. Use the character and coarse physical estimates of [Operator §1 and §3](operator.md), at cost $`H^{\beta'}`$. If an additional restriction $`\pi\mid n`$ is used on the operator multiplier $`n`$ with $`\pi\nmid r`$, the bounds still hold. In fact changing $`n`$ to $`\pi n'`$ divides the length by $`\pi`$ and costs an extra $`1/\pi`$ on the amplitude. The unit permutation preserves both norms. Hence these squared estimates even gain $`1/\pi`$ when the restriction on $`n`$ is required.
The character bound gives for a threshold piece

```math
1\le c-w-f+C/3+\beta'+O(s). \tag{6}
```

In the coarse physical bound, using Hölder with the two norm sums, one of the following bounds holds:

```math
\begin{aligned}
  1&\le c-w-f+\beta'+O(s),\\
  1&\le c-w-f+C/2-3t/4+3(1-c+w-v_0)/4+\beta'+O(s)\\
  &\le 5/4-(c+w+t)/4-f-3v_0/4+\beta'+O(s).
\end{aligned} \tag{7}
```

The first case gives (3) by (5), the lower bound on $`f`$ and $`[kr]-[K]=1-c+O(s)`$. In the second case combine (6) and (7) to obtain

```math
2c+t\ge 2+3(w+f)-O(s+\beta'),\qquad
c+w+t+4f+3v_0\le1+O(s+\beta').
```

Consequently $`t+6v_0+5w+11f\le O(s+\beta')`$. Using $`t\ge-v_0`$ gives (3) and

```math
|t|+v_0+[r]+|a-a_0|=O(s+\beta'). \tag{8}
```

Indeed $`[kr]=a_0+O(s+\beta')`$, $`[k]=a+O(s+\beta')`$ and $`a\ge a_0-O(s)`$.

To refine the first case in (7), apply the sharper physical estimate of Operator (1). Its middle term was already treated in the second case of (7). If instead the last term reaches threshold, then

```math
1\le c-w-f+C/2-t+1-c+w-v_0+\beta'+O(s)
  \le 1-t/2-v_0+O(s+\beta')
```

by (3). Hence (8) again holds. In every case except the remaining diagonal term we have proved (8), which is impossible for a light role by definition. The diagonal gives

```math
1\le c-w-f+O(s) \tag{9}
```

with no $`\beta'`$ loss. By (5) this implies $`f=O(s)`$, and then $`f\ge c+z-1+\beta'`$ implies $`w+z+\beta'+|c-1|=O(s)`$. This proves the light assertion for operators.

For a restriction $`\pi\mid v`$ at the distinguished prime of §2, (3) gives $`\pi\nmid kr`$, since $`\pi\nmid K`$ and $`[kr/(K,kr)]=O(s+\beta')`$. Thus $`\pi\mid d`$ and $`\pi\nmid W`$. For each fixed $`\pi`$ the count of $`d`$ gains $`1/\pi`$. We may sum over all such $`\pi`$ with no further loss by the restricted norm sums above. The first line of (7) now has an extra $`-\gamma`$, impossible by (5). In the second line use (3) and $`t\ge-v_0`$ to bound the right side by $`1+O(s+\beta')-\gamma`$, again impossible.

## 5. Constants

For the remaining constant terms use [Decomposition (5)](decomposition.md#2-a-local-test), with no active auxiliary test. Hence $`c+z\ge1-\beta'-2\eta`$. Multiplying the squared pointwise bound by the number $`kd`$ of numerators, the duration $`\ll H^{1+\eta}Q/h`$ and the count of $`d`$ gives

```math
1\le1-z-t-v_0-w+O(s),
```

using $`\sum_k\mu_k\lesssim\mu`$. Thus $`z+w=O(s)`$ and $`t+v_0=O(s)`$. Since $`[r]=0`$, (5) and the lower bound on $`c+z`$ give $`[k]=a_0+O(s+\beta')`$. Now $`a\ge a_0-O(s)`$ gives $`t\ge-O(s+\beta')`$, so both (3) and (8) hold. This excludes a light role. If the extra condition $`\pi\mid v`$ is present at a distinguished prime, the count of $`d`$ and sum over $`\pi`$ work as for operators and give an additional $`-\gamma`$ in the last display. This is impossible.

## 6. Heavy support

It remains to prove (4). Under (8), $`[K/(K,k)]\le w+[r]=O(s+\beta')`$, so any participating label works. In the diagonal case of (9) use the individual squared norm before summing it over $`k,r`$.
The width in the integer variable $`v/k`$ is $`\asymp NT/(UP^\epsilon)`$. Within a prescribed residue modulo $`r`$, a restriction $`Y\mid v`$ changes the spacing from $`r`$ to $`rY/(Y,kr)`$. Hence

```math
\mathcal P\lesssim
\mu_k H^{\delta_0}
  \left(\max_Y\frac{(Y,kr)}{Y}+
  \frac{rU P^\epsilon}{NT}\right). \tag{10}
```

Indeed combine the resulting supremum norm estimate with the first norm before projection, use orthogonality, and count the allowed $`Y`$. The maximum uses only $`Y`$ supporting at least one label in the role. This estimate is uniform in all additional label restrictions.

By (9), $`[rU]-[T]\le1-c+O(s)=O(s)`$ and there are at most $`H^{O(s)+o(1)}`$ choices of $`r`$ for each $`k`$. Since $`\sum_k\mu_k\lesssim\mu`$, (10) in the diagonal bound forces a $`Y`$ with

```math
[Y/(Y,kr)]\le\delta_0+O(s).
```

This uses $`c-w-f\le1+O(s)`$ and $`N\ge P^{3-\Delta}`$. Thus $`[Y/(Y,K)]\le\delta_0+O(s)`$ by (3) with $`O(s)`$ alone. Since $`[Y]\ge a-\delta_0`$ and $`a\ge a_0-O(s)`$, any supporting label for this $`Y`$ gives (4).

## 7. Three heavy roles

Consequently if all three roles are heavy,

```math
|\mathcal I(R_1R_2R_3)|\ll\mu H^{-c_*} \tag{11}
```

for some $`c_*>0`$. To see this, write the product as that of the good parts plus the inclusion-exclusion terms with one or more $`L_0`$ factors and $`R`$ in the other positions. The good product is handled by Hölder and Decomposition (4). If one of the other products fails to save a power, designate a position occupied by $`L_0`$ and fix $`K`$ at the cost above. Both remaining roles must reach threshold. The tallest height $`H`$ is either designated or satisfies (4). Hence $`[K]\ge1-10\delta_0`$. Every other height is then above $`H^{1/4}`$ by §3, and (4) applies. The designated label support has a multiple of $`K`$ and each other support has a label missing at most a factor of exponent $`10\delta_0`$ of $`K`$. These three labels have a common divisor of exponent at least $`1-30\delta_0`$, contradicting the prime separation. This proves (11).

All threshold assertions are uniform for sufficiently small parameters with the stated order. Otherwise take a sequence of violating choices tending to zero in the indicated ranges, and then take logarithmic limits on a failing sequence of instances for each choice. Every use of $`O(s+\beta')`$ and $`O(s)`$ above has absolute constants, so the assertions follow along that sequence, a contradiction.
