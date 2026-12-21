# Mixed triples after deleting two sevenths of the labels

[Main results and proof index](README.md)

The proof uses the analytic estimates of [filtered transfer](filter-transfer.md), the growing-coefficient bound in [the path argument](freeze-short.md), and the displacement pair estimate in [Short relations](../short-relations/moments.md#1-two-nearby-times). The integer inequality here uses two colors at one displacement. Its exact finite verification is [check_turnover.py](check_turnover.py).

## 1. Result

Use the notation for $`p_N`$, reduced maximum, additive energy and centered rank-two progressions of [the bounded-equation theorem](README.md#1-statement).

**Theorem.** Given $`0<\kappa<.01`$, there are $`\xi,\eta>0`$ and $`N_0`$ such that every set $`V`$ of at most $`N`$ distinct positive integers with $`N\ge N_0`$, reduced maximum at most $`N^{4/3+\xi}`$ and $`p_N(V)<\eta`$ satisfies at least one of the following.

1. A centered symmetric integer progression of rank at most two and volume at most $`N^{1+\kappa}`$ contains at least $`N^{1-\kappa}`$ labels.
2. For every $`W\subset V`$ with $`|V\setminus W|\le (2/7+\eta)N`$ one has $`E(W)\ge\eta N^3`$.

In particular in case 2 a bounded number of generalized arithmetic progressions of bounded rank and volume $`O_\eta(N)`$ each cover more than $`2N/7`$ labels. Indeed as long as at most $`2N/7`$ have been covered the remainder has a positive fraction of $`N`$ in one more such progression, by the [energy criterion](../progressions/README.md#1-separating-the-speeds). The bounds on the progressions and fraction may depend on $`\eta`$.

Suppose the theorem fails. Taking $`\xi,\eta\downarrow0`$, $`N_0\to\infty`$ and dividing by the common factor gives a sequence

```math
V\subset[1,N^{4/3+o(1)}],\qquad p_N(V)\to0,\qquad E(W)=o(N^3),
  \qquad |V\setminus W|\le(2/7+o(1))N \tag{1}
```

with the progression exclusion of case 1. The division has the same justification as in [the bounded-equation theorem §2](README.md#2-from-the-filtered-estimate-to-normalized-weights). Discard all labels at most $`N`$ in both lists, at cost $`o(1)`$ in avoidance by the progression exclusion. Continue to use $`V,W`$ for the remaining sets. Elect the least speed in $`V`$ as winner at each rational center. Denote its winning fraction over all numerators for $`v`$ by $`\alpha_v`$.

## 2. Mixed cubic upper bounds

We first record a consequence of [filtered transfer](filter-transfer.md) along the sequence (1). At one uniform time, in each of three roles take arbitrary sublists $`V_i\subset V`$ and arbitrary intervals $`I_{i,v}\subset[-1,1]`$, including empty intervals. One of the roles must be contained in $`W`$. A qualifying hit has winning numerator $`n_v`$ for the full list and scaled error $`N(vt-n_v)`$ in the indicated interval. Put

```math
\mu_i=\frac1N\sum_{v\in V_i}\alpha_v |I_{i,v}|.
```

Give each ordered triple of different qualifying winners a nonnegative measurable score at most one, requiring that at any time the score sum over completions of a fixed pair of labels in any two roles be at most a fixed $`K`$. Then

```math
\mathbb E\sum\text{scores}
  \le\mu_1\mu_2\mu_3+o(1). \tag{2}
```

The error is uniform for fixed $`K`$ along this sequence, allowing arbitrary choices of the intervals and scores. We do not need a bound on *uncapped* third moments.

Here are the details of the transfer. Keep the same $`P`$ as in [Filter §2](filter-transfer.md#2-the-cap-and-the-weights) for an arbitrary fixed sufficiently small $`\Delta`$. The upper height condition holds eventually by (1). For any fixed positive error tolerance first choose the three prime windows to have sufficiently large fixed reciprocal mass, and choose $`\Delta`$ small enough after these windows. This order is allowed because $`\log_N\max V\le4/3+o(1)`$. The progression exclusion, bounds on numbers of small pairs, and admissibility (3) there concern $`V`$ itself. At any pair of different winners the expected cost per pair lost to a deletion is at most $`4K/N^2`$. The prime deficit at the three roles is at most $`\sum_i 8K/\sqrt{L_i}+o(1)`$ by that same proof, so it can be made smaller than the tolerance. These charges are taken before subdividing the intervals.

On admissible triples with the filter $`\mathcal U=1`$ use the majorant by the product of the three qualifying hit indicators times the nonnegative prime weight $`\Omega`$. The [argument of Filter §§3–8](filter-transfer.md#3-winner-expansions-and-exact-changes-of-the-filter) gives the upper bound $`\mu_1\mu_2\mu_3+o(1)`$ for this majorant at each fixed cutoff exponent $`\tau`$. Indeed sublists are individual label tests. Enlarge the intervals to a fixed fine mesh, group each role by its enlarged interval, and use a separate smooth majorant in each role in the argument there. Each disjoint group inherits the progression exclusion and the original winning masks. In the final real plane integral the factor $`(\int\chi)^3`$ from that proof becomes the product of the three majorant integrals. After the mask coefficients are summed, discard admissibility using nonnegativity of the true means exactly as there. For a fixed mesh there are only boundedly many choices of smooth tests, and the errors are uniform for the sublists. The majorant integrals may then decrease to the respective interval lengths, and the mesh can be refined since the total increase in the mean per role is at most twice the mesh size.

The part with $`\mathcal U=0`$ tends to zero when $`N\to\infty`$ and then $`\tau\downarrow0`$. Otherwise take a diagonal subsequence of positive expected score on such triples, with a primitive central equation of height $`h\le 2P^\tau=N^{o(1)}`$ by Filter (4). The pairs have the same lower height bound as in Filter (1), and the equation is unique up to sign by the cross-product argument. After division of the scores by $`8\max(1,K)`$, the pointwise caps and [primitive congruences](../xi/test.md#2-a-fixed-slope-and-the-vector-bound) give the normalized bounds of [the bounded-equation theorem §2](README.md#2-from-the-filtered-estimate-to-normalized-weights). Scores given on one period can be extended periodically. The central equation then holds for every lift. Thus its §3 excludes every subfamily with minimum $`h\to\infty`$, using [the small central estimate](../rescaled-triples/README.md#1-statement) and [the growing-height theorem](freeze-short.md#1-weighted-statement). Every fixed equation has $`o(N^2)`$ solutions here. In fact for nonzero coefficients, Cauchy on the sum of two scaled lists, one sparse, then on its pairing with the third list, gives at most

```math
N^{1/2}(E(W)N^3)^{1/4}=o(N^2).
```

Each triple costs $`O_K(N^{-2})`$ by the pair bound. A diagonal selection of a slowly increasing cutoff on $`h`$ now gives a contradiction. This proves (2) after taking the tolerance to zero. In particular each fixed cap is admissible without uniformity as it tends to infinity.

## 3. A two-color displacement

Let $`M`$ be the full winning mean, $`t`$ the mean on the complementary color $`V\setminus W`$. Write $`m=M-t`$ for the mean on the sparse color. By (1),

```math
1-o(1)\le M\le2,\qquad 0\le t\le4/7+o(1).
```

Put $`s=8/25`$. At displacement $`u>0`$ a winning interval is called common if it covers both times, departing if it covers only the first, and arriving if it covers only the second. These categories refer to a particular interval, so different intervals of a speed may be used at the two times. Write

```math
\begin{array}{c|ccc}
  &\text{common}&\text{departing}&\text{arriving}\\\hline
  W & a&b&c\\
  V\setminus W & d&e&f
\end{array}
```

for the counts. The two winning totals are $`Z_0=a+b+d+e`$ and $`Z_1=a+c+d+f`$.

As in [Short relations §1](../short-relations/moments.md#1-two-nearby-times), choose $`h>0`$ with

```math
\sum_{v\in V}v\alpha_v\min(h,2/(Nv))=s.
```

Write $`p,q`$ for the two contributions from $`W`$ and $`V\setminus W`$, so $`p+q=s`$. Use a displacement uniform on $`[h,(1+\theta)h]`$, independent of the initial time, with $`\theta>0`$ fixed and small. The conditional means of $`(a,b,c,d,e,f)`$ given the displacement differ from

```math
(m-p,p,p,t-q,q,q) \tag{3}
```

by $`O(\theta)`$.

All falling factorial moments of degree at most two are the products from (3) up to $`O(\theta)+o_\theta(1)`$. The cited displacement pair calculation separates each ordered pair of labels and therefore allows separate color restrictions. Its pair-height hypothesis and prime-tail estimate follow as in [Filter §2](filter-transfer.md#2-the-cap-and-the-weights). In particular $`\mathbb E[(b+e)(c+f)]=s^2+O(\theta)+o_\theta(1)`$.

At the first time consider only the four variables $`a,b,d,e`$. A word of length three in these letters denotes the product of their falling factorials of the indicated multiplicities, so $`aab=(a)_2 b`$, for example. Multiply that product by

```math
\lambda(Z_0)=
\begin{cases}
  1,&Z_0\le K+2,\\
  K/(Z_0-2),& Z_0>K+2,
\end{cases}
\qquad K=2000.
```

For every word containing $`a`$ or $`b`$, the expectation of this capped product is at most the ordinary product of the three corresponding means in (3), up to $`O(\theta)+o_\theta(1)`$. To see this, fix $`u`$ first. Membership in a common or departing part of an interval at the first time is an interval restriction on the scaled error at that time. The length and position can depend on $`u`$ and the label, as allowed in (2). The falling factorial product counts ordered triples of different active winners, since a label cannot give two active hits at a single time. Each pair has at most $`(Z_0-2)_+`$ completions. The resulting score with the factor $`\lambda`$ thus satisfies the cap in (2). Now average in $`u`$ using uniformity there. The same argument holds at the other time with $`b,e`$ replaced by $`c,f`$ and $`Z_0`$ by $`Z_1`$, since the second time is also uniform given $`u`$. In particular there are no mixed cubic estimates involving both a departing and an arriving variable.

## 4. The integer inequality

In the falling factorial convention above put

```math
\begin{aligned}
  P_1&=1536-1536(a+d)-1236(b+e),\\
  P_2&=540aa+1218ab+1240ad+1236ae+177bb+1236bd+330be,\\
  P_3&=78aaa+303aab+320aad+312aae\\
  &\quad+159abb+763abd+312abe+38add+176ade+100aee\\
  &\quad+9bbb+177bbd+18bbe+33bdd+bde+3bee.
\end{aligned}
```

Thus the cubic coefficients sum to $`2802`$ and each cubic uses the sparse color. Write

```math
P=P_1+P_2-P_3,\qquad
P_K=P_1+P_2-\lambda(a+b+d+e)P_3.
```

For all nonnegative integers $`a,b,c,d,e,f`$ with $`Z_0,Z_1`$ positive,

```math
P_K(a,b,d,e)+P_K(a,c,d,f)\le600(b+e)(c+f). \tag{4}
```

If either total vanishes the same holds with an additive error of $`5052`$.

Here are details of the finite verification, given exactly in [check_turnover.py](check_turnover.py).

* For the uncapped $`P`$ it suffices to take

```math
a\le8,\quad b,c\le14,\quad d\le19,\quad e,f\le55.
```

Indeed the first forward difference in each coordinate of $`P(a,b,d,e)`$ is nonpositive when that coordinate is at or above its cutoff, with all others arbitrary nonnegative integers. To verify this, express the difference in falling factorials of the remaining coordinates. Its coefficients are quadratic or lower in the given coordinate $`n`$, using $`(n+1)_j-(n)_j=j(n)_{j-1}`$. Each coefficient at its cutoff is nonpositive and has nonpositive first and second differences there. Thus decreasing any coordinate to its cutoff can only increase the left side and decrease the right side, and preserves positivity of both totals.
* At each $`a,d`$ and each $`u=b+e`$ in the box keep the maximum of $`P(a,b,d,e)`$ with positive total. Comparing the two maxima for all $`u\le v`$ against $`600uv`$ gives the uncapped inequality. The check has $`151200`$ states and $`447230`$ comparisons. The maximum of $`P`$ including zero total is $`2526`$.
* For the cap, the polynomial $`(Z_0-2)P_2`$ is a sum of falling factorial words of degree three. Extend each quadratic word by each of the four possible letters, since after two choices $`Z_0-2`$ items remain. For every resulting word its coefficient is at most $`1566`$ times the corresponding coefficient of $`P_3`$. Therefore for $`Z_0>K+2`$ one has $`P_K\le P_1\le1536-1236 Z_0<-2526`$. This proves (4) also when either cap is active. The uniform upper bound $`2526`$ on $`P_K`$ gives the claimed extension at zero totals.

## 5. The remaining parameters

Let $`P^{\mathrm{ord}}`$ be the expression for $`P`$ with ordinary powers in place of falling factorials. Average (4), whose error at a zero total costs $`o(1)`$ by (1) and stationarity. Use (3) and the capped cubic upper bounds of §3. Since the cubic coefficients enter negatively this gives

```math
P^{\mathrm{ord}}(m-p,p,t-q,q)\le300s^2+O(\theta)+o_\theta(1).
```

First pass to a subsequence on which $`M,t,q`$ converge and then let $`\theta`$ decrease to zero. Thus the inequality without errors must hold somewhere in

```math
1\le M\le2,\quad 0\le t\le4/7,\quad 0\le q\le\min(s,t),
  \quad p=s-q,\quad m=M-t.
```

For the contradiction use

```math
F(M,t,q)=P^{\mathrm{ord}}(M-t-s+q,s-q,t-q,q)-300s^2+(s-q)(t-q)q.
```

The last term here removes just the negative word $`bde`$. Its value is at most $`s^2(4/7)/4`$. We show $`F>.14`$ throughout. Direct differentiation gives

```math
\begin{aligned}
  \partial_M F={}&-234M^2+(154q-172t+25896/25)M\\
  &-184 q^2-131qt-3478q/25+368t^2+824t/5-918768/625.
\end{aligned}
```

This is negative. Indeed $`-234M^2+25896M/25`$ is increasing on this interval, $`(-172M+824/5)t\le0`$, and even the upper bound

```math
-234\cdot4+2\cdot25896/25-918768/625+308s+368(4/7)^2
```

is negative. Next

```math
\partial_t F(2,t,q)=q(284q+98t-236)-612t^2+2744t/25-34008/625<0
```

since the first term is nonpositive and the remaining quadratic is strictly negative. Finally at $`u=q-1/8`$,

```math
F(2,4/7,q)
  =-135u^3+\frac{323037}{1400}u^2+
  \frac{244877}{280000}u+\frac{15976231}{109760000}.
```

The combined coefficient of $`u^2`$ from the first two terms exceeds $`200`$ on $`u\le 8/25-1/8`$. Completing the square now gives the claimed strict lower bound. In fact the final margin after restoring $`bde`$ still exceeds $`.12`$, including if each of the sixteen cubic estimates had additive error at most $`10^{-6}`$. This contradiction proves the theorem.

The coefficient identities, monotonicity comparisons, and final numerical margins are verified with exact rational arithmetic by running the following command in this directory.

~~~sh
python3 -IB check_turnover.py
~~~
