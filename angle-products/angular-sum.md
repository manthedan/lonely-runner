# Summing the local comparisons

[Main results and proof index](README.md)

We use the setup and notation of [the inverse theorem](angular.md) and [local costs](angular-local.md). We prove the record comparison of the last section of the inverse theorem. The constants in the hypotheses are fixed in the following order. Take $`K`$ from the rectangle selection, put $`\varepsilon_0=10^{-10}`$, choose $`\theta>0`$ sufficiently small in terms of $`K,\varepsilon_0`$, and then take $`\xi`$ sufficiently small depending also on $`\theta`$. All estimates apply once $`N`$ is sufficiently large.

## 1. Level sizes

Fix $`p`$. Use three families of positive integer levels, those for $`t,e,d`$. Their respective sizes are

```math
s_n=\sum_i u_i(n),\qquad \eta_n=\sum_i v_i(n),\qquad
M_h=\sum_\ell\Big(\sum_i c_{i,\ell}(h)\Big)^2
  -\sum_L\Big(\sum_i\mu_i(L)\Big)^2.
```

Here $`L`$ ranges over exact lines through the origin. Thus $`M_h`$ is nine times the probability for two independent mixture draws to agree to depth at least $`h`$ while on distinct exact lines. Each family is nonincreasing with finite support. For a level $`n`$ classify it as follows, using $`n=h`$ for directions.

* Common if its size is at least $`\theta`$.
* Rare retained if smaller than $`\theta`$ but at least $`p^{-a n}`$, where $`a=.6`$ for scalar levels and $`a=.75`$ for directional levels.
* Omitted otherwise.

The recorded length $`t'_p`$ is the greatest common or rare retained level at most the actual $`t_p`$, or zero if there is no such level. Use the same prescription for $`e'_p`$ and $`d'_p`$. The retained rare levels need not be consecutive.

Let $`B_p`$ be the sum of the budgets $`T_n,E_n,A_h`$ over common levels only, and let $`R_p`$ be the sum of **sizes** over rare retained levels only. A common level has budget at least $`\theta/3`$, since $`M_h\le3 A_h`$. These sums have finite prime support. In particular we subtract exact lines before classifying directional levels.

## 2. Common levels

Apply the deterministic allocation of [local costs §2](angular-local.md#2-a-deterministic-allocation) on actual triples, counting for now only charges to common levels. Under the product of the three marginals, each one-level majorant there still has expectation at most $`.991/3`$ times the corresponding budget. We detail why the $`o(1)`$ errors in the caps are harmless.

The function $`\psi(s)=.68-.30s`$ continues to be used up to $`1+o(1)`$. In (3) of that chapter, $`s\le1+o(1)`$ and $`2-s`$ in the factor after $`1-\psi`$ is enlarged by $`o(1)`$. On common levels $`s\ge\theta`$, so the conclusion with the relaxed constant follows by compactness and continuity. In (4) the first-digit multiplier on the two fractions becomes $`1+o(1)`$ with $`s\le 2+o(1)`$, and the elementary small-$`s`$ argument is unchanged. In (5) the bound on $`u`$ becomes $`\min(1+o(1),2-a-b-c+o(1))`$, since the cell is inside one first digit. For $`a+b+c`$ bounded below use continuity per cell with the same relaxed constant. As $`a+b+c\to0`$ the left side is at most $`(.53+o(1))ab`$, at most $`(.265+o(1))(a^2+b^2+c^2)`$.

All the one-level majorants used here transfer from product measure to $`\pi`$ at additive cost $`O(\xi)`$ per level by (3) of the inverse theorem. This includes equalities of cell indices, with no factor for the number of cells. Represent equality of two indices by the expected product of common independent random signs attached to each index. A three-way equality uses two such comparisons with independent sign families. A pair equality with the third index outside is a difference of two tests. All remaining factors, including $`\psi(s_{t_k})1_{\{t_k>0\}}`$, are bounded one-coordinate functions. The $`O(\xi)`$ loss can be absorbed by the common budget lower bound, giving an upper bound $`.992 B_p/3`$ on the expected common charges.

## 3. Small levels

For noncommon levels we use the domination in (3) of the inverse theorem.

* The base $`t`$ charge needs at least two entries at level $`n`$, costing $`O_K(s_n^2)`$ in expectation. The base $`e`$ charge and every second-type match at level $`n`$ cost $`O_K(\eta_n^2)`$ together for the same reason.
* The base directional charge at depth $`h`$ costs $`O_K(M_h^{3/2})`$. Indeed the three actual lines are distinct and must agree pairwise at this depth. Dominate by the product of three copies of the mixture. The triangle density for the symmetric indicator kernel of this agreement on distinct exact lines is bounded by its squared integral to the power $`3/2`$, by the trace inequality for the cube of the associated weighted matrix.
* For first-type matches involving at least one noncommon level, bound even the whole match. For each retained $`t`$ level $`n`$ (common or rare) matched to a noncommon direction depth we need $`t_k\ge n`$ and the opposite two directions agreeing at the first noncommon depth. This costs $`O_K(s_n\theta)`$.

  Similarly for each retained directional level $`h`$ matched to any noncommon scalar level, use the first noncommon scalar level, at cost $`O_K(M_h\theta)`$. The injection in the matching is used here. When both levels are omitted sum $`O_K(s_n M_h)`$ over omitted pairs of levels.

For noncommon retained levels the first two estimates thus cost $`O_K(\sqrt\theta R_p)`$ in total. Summing the corresponding omitted powers and the last omitted product gives $`O_K(p^{-1.125})`$ by geometric series. The remaining two estimates cost $`O_K(\theta(B_p+R_p))`$. Any double counting only enlarges the resulting upper bound. Therefore

```math
3\mathbb E_\pi D_p\le .993 B_p+\varepsilon_0 R_p+O_K(p^{-1.125}). \tag{1}
```

If all three scalar pairs $`t_i,e_i`$ vanish and the directions are distinct modulo $`p`$, every cross product is a unit. Hence $`\Pr_\pi(p\mid G)\ll_K s_1+\eta_1+M_1`$. The terms at omitted first levels give summable errors against $`p^{-1/2}`$. On retained first levels, using that there are only finitely many small primes and the first-level sizes are uniformly bounded, we get

```math
3C\mathbb E_\pi\log W(G)\le
  \varepsilon_0\sum_p (B_p+R_p)\log p+O_{K,C}(1). \tag{2}
```

## 4. Cost of the record

For each of $`t,e,d`$ write $`K_{p,j}`$ for the gross expected saving summed over the roles, namely the sum of expectations of

```math
t'_p+\min(t'_p,t_{Y,p}),\qquad e'_p,\qquad d'_p
```

respectively. Let $`B_{p,j}, R_{p,j}`$ be the contributions to $`B_p,R_p`$ from the same family. We claim

```math
K_{p,j}\ \ge\ .999 B_{p,j}+\frac{\zeta}6 R_{p,j}. \tag{3}
```

A recorded length pays one unit at every common or rare retained level reached by the actual length, and can pay extra on skipped levels. The two scalar lengths thus pay the full sums of corresponding sizes. At a common $`t`$ level the additional minimum pays at least

```math
\frac{1-\zeta}{1+\zeta}\sum_i u_i(n)^2-o(1)
```

by [the triangular witness](angular.md#4-witnesses). Similarly the directional length pays at least $`(1-\zeta)A_h/(1+\zeta)-o(1)`$ at each common depth by summing the triangular estimate over disjoint cells. Since the errors are uniform and every common budget is at least $`\theta/3`$, the factor $`.999`$ suffices. At a rare retained directional depth use the independent witness branch. Summing over roles gives three times the independent mixture test, and the constraint $`R_Y\le R_X`$ retains at least half of the off-line coincidences by symmetry. This proves (3).

The cost in mean code length of one family at one prime is $`3\mathcal H(k')`$, where $`k'`$ is its recorded length under the equal role mixture and $`\mathcal H`$ denotes entropy with natural logs. For any $`\epsilon>0`$ the geometric distribution on the nonnegative integers proportional to $`p^{-\epsilon k}`$ gives

```math
3\mathcal H(k')\le\epsilon K_{p,j}\log p+O_\epsilon(1).
```

This suffices when there is a common level. Indeed take $`\epsilon=10^{-4}`$, absorb the extra constant using (3) and $`\theta`$ at sufficiently large primes, and keep only an overall $`O(1)`$ for the remaining primes. Thus the entropy is at most $`.001 K_{p,j}\log p`$ apart from summable errors in this case.

When there is no common level, ignore families with no retained levels. Let $`m'`$ be the least retained level and $`b=\Pr(k'>0)`$. The first rare retained level considered separately as in (3) gives $`b\ge(\zeta/18)p^{-a m'}`$. Encode this event first and, on occurrence, use the same geometric bound for the length. Thus

```math
3\mathcal H(k')\le 3b(a m'\log p+O_\zeta(1))
  +\epsilon K_{p,j}\log p+O_\epsilon(b).
```

As $`3bm'\le K_{p,j}`$, this is at most $`.8 K_{p,j}\log p`$ apart from summable errors.

In both cases the gross saving less mean code length leaves at least

```math
\left(.994 B_{p,j}+3\varepsilon_0 R_{p,j}+10^{-4} K_{p,j}\right)\log p
```

apart from the summable errors, by (3) and $`\zeta=10^{-5}`$. Summing and applying (1)–(2) proves the required comparison with $`c=10^{-4}`$.
