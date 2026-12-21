# Many rational directions in an almost cover

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

We consider at most $`N`$ distinct positive integer speeds, with no restriction on their sizes. For any sublist $`U`$ write

```math
p_N(U)=\Pr_t(\|vt\|>1/N\text{ for every }v\in U),
```

where $`t`$ is uniform on the time circle and $`\|\cdot\|`$ denotes distance to the nearest integer. An almost cover satisfies $`p_N(V)\to0`$. Keep the same $`N`$ for all sublists.

Suppose almost all speeds are assigned rational approximations to multiples of the same real number, with small denominators and error at most $`N^{-1+o(1)}`$. We show that if the speeds almost cover, then one group of speeds with the same rational direction must already almost cover. The number of directions can approach $`N`$ up to a subpower factor. There are also versions with two different real numbers and with just an arithmetic spacing assumption.

## 1. Main theorem

Let the almost cover $`V`$ partition, apart from $`o(N)`$ speeds, into $`K\le N^{1-\delta}`$ nonempty groups $`W_i`$ for fixed $`\delta>0`$. Write $`B_i=\max W_i`$ and assign a rational number $`r_i`$ of reduced denominator $`s_i`$ to each group. Put $`q_v=\operatorname{den}(v r_i)`$ for $`v\in W_i`$. Assume

```math
\sum_i\sum_{v\in W_i}\log q_v=o(N\log N). \tag{1}
```

In particular $`q_v\le N^{o(1)}`$ uniformly is enough. Use the spacing condition

```math
\operatorname{lcm}(s_i,s_j)\ge N^{1-o(1)}\min(B_i,B_j)
  \quad(i\ne j). \tag{2}
```

In the following table, a family satisfies the return condition if the $`r_i`$ in it are distinct and there is a common real $`\theta`$ such that

```math
B_i|\theta-r_i|\le N^{-1+o(1)}
```

for every group in the family. This implies (2) within that family by rational spacing.

**Theorem.** Under (1), (2) and any row of the table,

```math
\boxed{\displaystyle \min_i p_N(W_i)\longrightarrow0.}
```

| Return assumption | Quantity $`H`$ required to satisfy $`H\ll N^{1-\delta}`$ |
|---|---|
| All groups form one family satisfying the return condition | $`K`$ |
| Spacing alone | $`K^2`$ |
| Two families of sizes $`K_1,K_2`$, each satisfying the return condition | $`K+\max(K_1\sqrt{K_2},K_2\sqrt{K_1})`$ |

Thus the two-family case permits $`K\le N^{2/3-\eta}`$ for any fixed $`\eta>0`$ by taking $`\delta`$ small enough. In every case the selected group contains more than $`.51N`$ speeds for large $`N`$ by [the common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers). This identifies a unique large group for each such $`N`$.

For example in the first case, if $`\|v\theta\|\le1/N`$ on a row of the selected group, then $`v r_i=\operatorname{round}(v\theta)`$ provided $`q_v\le N^{o(1)}`$. Under (1) one may ensure this for all remaining rows by discarding $`o(N)`$ speeds. Their deletion preserves almost coverage.

## 2. A larger number of groups

First suppose the speeds are at most $`N^C`$ for fixed $`C\ge1`$. Let $`R=N/H`$ and

```math
D_N=(1+\log N)\max_{m\le N^{20(C+2)}}\tau(m),
```

where $`\tau`$ counts positive divisors. Replace the power savings on $`K,H`$ by $`R\ge D_N^{200}`$. Use $`o(N\log R)`$ in (1), $`N R^{-o(1)}`$ in place of $`N^{1-o(1)}`$ in (2), and $`R^{o(1)}/N`$ in the return condition. Then the same conclusion holds. The [explicit calculation](losses.md) verifies all losses. Since $`D_N=N^{o(1)}`$, the first row allows $`K`$ as large as $`\lfloor N/D_N^{200}\rfloor`$ under these assumptions.

There is a useful separate conclusion for one or two large groups even without a return condition. Under (1), (2), $`K\le N^{1-\delta}`$, some absolute $`\kappa>0`$ allows up to $`(1/2+\kappa)N`$ speeds outside a specified group or pair. The group or pair then almost covers, and in the pair case one of its groups does. The speed assignment to the other groups is needed here. For arbitrary exceptions we have the distinct conclusion below.

## 3. Two directions and arbitrary exceptions

**Theorem.** Some absolute $`\xi>0`$ has the following property, independently of $`C`$. Let $`V`$ almost cover and $`X\to\infty`$ arbitrarily slowly. Suppose for real $`\theta`$ and two rationals $`r_1,r_2`$ all but at most $`(1/2+\xi)N`$ speeds satisfy

```math
|v(\theta-r_i)|\le1/(NX),\qquad vr_i\in\mathbb Z
  \quad\text{for some }i\in\{1,2\}.
```

The exceptions may have any return behavior. Then there is a sublist $`W`$ with $`p_N(W)\to0`$ and one index $`i`$ such that

```math
vr_i=\operatorname{round}(v\theta)
  \quad\text{for every } v\in W\text{ with }\|v\theta\|\le1/(NX).
```

This improves [the earlier two-direction result](../period-two/README.md#1-two-specified-directions), which allowed any fixed exception fraction below one half. Some retained rows can still fail the return tolerance.

## 4. Reduction to polynomial height

The proofs of §§1 and 3 may assume $`V\subset[1,N^C]`$ for a fixed $`C`$. Indeed the [fixed-height theorem](../fixed-height/README.md) gives an almost-covering sublist $`U`$ with $`\max U/\gcd U\le N^{C_*}`$ for an absolute $`C_*`$. Put $`g=\gcd U`$ and use the speeds $`v/g`$ for $`v\in U`$, replacing each $`r_i`$ by $`g r_i`$ and each $`\theta`$ by $`g\theta`$. Uniform time is preserved in distribution under multiplication by $`g`$, so every sublist keeps its miss probability. Also the products $`v r_i`$ and $`v\theta`$ are unchanged in these new variables. The maxima in the surviving groups are at most $`B_i/g`$, and for $`L=\operatorname{lcm}(s_i,s_j)`$ the new lcm is

```math
L/\gcd(L,g)\ge L/g.
```

Thus the logarithmic, spacing and return conditions persist. Drop empty groups, which only lowers the counts of groups. The chosen group in the reduced list lifts to an almost cover in the corresponding original group. In §3 the chosen sublist lifts as well. This proves the reductions.

For §2 the same argument works at arbitrary heights with $`C=C_*`$ in the definition of $`D_N`$. The new $`R`$ can only increase and all conditions using it become weaker. The existence of the fixed exponent is sufficient here.

## 5. Proofs

* [Individual denominators](individual.md) transfers simultaneous approximate divisibility using the average logarithmic loss on the original speeds. With a slightly smaller absolute allowance, the one-group case needs no restriction on the number of groups.
* [A dominant group or pair](pruning.md) uses frequency separation of a joint miss event from the shortened intervals covering two nearby times. A [uniform estimate for departures and arrivals](../uniform-turnover/README.md) rules out the remaining miss event.
* [A fixed number of groups](finite.md) proves a mixed moment identity and uses two cubic inequalities, one conditioned on a miss by the largest group.
* [Small groups](many.md) bounds the third moment across distinct directions by a determinant divisibility argument. A cubic polynomial would force the count to lie almost always in $`\{1,4\}`$, contradicting the existence of two consecutive counts with positive probabilities.
* [The general case](growing.md) controls the mixed moments of fixed groups and a tail of small groups and completes the proof.
* [An explicit allowance](losses.md) gives the extension in §2.
* [Two directions with arbitrary exceptions](pair.md) uses the cyclic and Fourier comparisons at two nearby times to exclude the remaining equality case.

The estimates do not settle arbitrary approximate returns with no bound on the number of rational directions and arbitrary unassigned speeds.

## 6. Finite checks

Run all three scripts in this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_finite.py
python3 -IB check_spacing.py
python3 -IB check_endpoint.py
```

The [cubic check](check_finite.py) covers 4,260 exact arithmetic cases. The [spacing check](check_spacing.py) covers 12,288 congruence tests, 4,096 common-grid products, 49,938 reciprocal determinant tests, 8,323 denominator recoveries and 17,450 comparisons of intervals covering two times. The [endpoint check](check_endpoint.py) covers 12,672 individual denominator estimates, 52,668 narrowed radius comparisons and 2,250 half endpoint inequalities.
