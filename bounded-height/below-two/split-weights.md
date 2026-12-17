# The weighted payment for two possible successors

[Main results and proof index](README.md)

We verify [the split count](split.md) with every active weight of [the ordered lower tables](weights.md). Throughout, a target surplus means the sum of its occupied weights less one, plus any specified extra payment. A full set has Haar measure one. Fullness also gives full weight for the tilted law, which is absolutely continuous.

## 1. The threshold sets

Fix the real and inactive labels of a changed source with a tripled target. Use a common threshold $`0<\theta<1`$. At the first position $`h`$ with active coordinate $`u`$ write

```math
l(u)=1-F(h),\qquad l_0(u)=\Pr(h,2h\text{ both absent}).
```

The latter uses the actual joint limiting mark. At the second position $`q-h`$ with coordinate $`v`$ put $`m(v)=1-F(q-h)`$. Take

```math
A=\{l>\theta\},\quad B=\{m>\theta\},\quad
A_0=\{l_0>\theta\},\quad A_2=A\setminus A_0.
```

Write $`\mathcal E`$ for the available active unit sums, called $`E`$ in the table proof.

The pure triple gives $`F(2h)\ge l-l_0`$ and $`F(3h)\ge l_0`$. For occupancy at $`2h`$ use the interval $`l_0\le\theta<l`$, enlarged if necessary to have length exactly $`F(2h)`$. One may use an initial portion of the remaining intervals, so the choice is measurable. At $`3h`$ use $`F(3h)>\theta`$. These occupied sets include $`2A_2`$ and $`3A_0`$, respectively. The free choice of thresholds at $`2h`$ uses the fact that there are no other incoming or outgoing obligations at that target.

For $`q-2h`$ take the occupied set where $`F(q-2h)>\theta`$. It contains $`D_2(A,B)`$ by the forced-position implication. At $`q-3h`$ take the occupied set $`X`$ where $`F(q-3h)>\theta`$. On $`I_s`$ it contains $`D_3(A_0,B)`$. Indeed condition on absence of $`q`$. The grouped absence at $`h,2h`$ is independent of absence at $`q-h`$ and separately of occupancy at $`q-3h`$. Given the grouped absence, absence at $`q-h`$ forces $`q-3h`$ by [test (3)](split.md#2-the-two-successors). Thus $`F(q-3h)\ge m`$ whenever $`l_0>0`$, for almost every compatible pair.

In a tripled target outside $`I_s`$ write $`Y`$ for the set on the coordinate $`v-u`$ where $`F(2q-4h)>1-\theta`$. Its actual coordinate is $`2(v-u)`$, with the same weight by doubling invariance. For almost every $`u\in A_0,v\in B`$ with $`u+v\in\mathcal E`$ we have

```math
F(q-3h)+F(2q-4h)\ge1.
```

Here condition only on absence at $`2h,q-h`$. Their simultaneous absence has positive probability by independence in two directions. Each remaining mark retains its marginal by the three-form calculation. The mixed test uses no mark at $`q`$ and proves the inequality. Consequently $`X,Y`$ cover $`v-2u,v-u`$ in the sense of [the two-projection lemma](polynomial.md). These statements hold up to null sets by Fubini, including the null exceptional thresholds. On $`I_s`$ take $`Y`$ empty.

## 2. Surplus in an individual target

The doubled row is direct. The tripled row may have an extra when its smaller label $`q-3h`$ is at most $`c+s`$ in real position. If the extra is $`6h`$, group it with $`3h`$ by using the probability of the union of their marks in the first occupancy indicator. This still covers $`3A_0`$, and the total actual charge dominates the resulting weight. This row too is direct after grouping, by conditional independence of the grouped mark from the other ordinary mark given absence of $`q`$.

In any direct target the two threshold hole sets $`U,V`$ have no compatible pair up to null sets. In fact at each compatible pair of coordinates one of the two original densities is one, almost everywhere, by the ordinary row test and conditional independence. Thus if both hole sets have positive measure then

```math
\mu(U)+\mu(V)\le\kappa+1/p,\qquad
\kappa=1-\mu(\mathcal E),
```

by the proper sumset bound of [the projection proof](weights.md#2-projections). It follows that the Haar surplus, multiplied by $`n`$, is at least $`H_0=n-k-h_0`$.

In a tripled row retaining $`2q-3h`$ use threshold $`1-\theta`$ for occupancy at that extra. If $`U,V`$ are the holes in order $`q-3h,3h`$, the occupied set at the extra contains

```math
\Gamma=\{2r+z:r\in U,\ z\in V,\ r+z\in\mathcal E\},
```

using positive-measure fibers. Indeed both hole probabilities exceed $`1-\theta`$ up to a null set of thresholds, so the ordinary terminal implication applies. In particular the row has nonnegative surplus at this threshold by [the ordered potential](weights.md#1-the-input-at-one-prime), applied with $`q-3h`$ first and the mode for this row. Direct rows also have nonnegative surplus by the same argument with an empty terminal projection. For the doubled row this uses its actual threshold hole sets, already known to have no compatible pair.

If both ordinary hole sets in the terminal row have positive measure and $`\Gamma`$ is non-full, its Haar surplus including the extra, multiplied by $`n`$, is at least

```math
L_0=\max\left(n-k-2h_0,\
  \min_{\substack{0\le i,j\le n\\g(i,j)<n}}
(n-i-j+g(i,j)-1)\right). \tag{1}
```

Here $`g(i,j)`$ is the table's ordinary lower bound for $`\Gamma`$ in grid units. The first bound follows from $`\mu(\Gamma)\ge\mu(U)+\mu(V)-\kappa-2/p`$. For the second, round the two hole masses complementarily as in the table proof, giving $`n(\mu(U)+\mu(V))<i+j+1`$. Since $`g(i,j)\le n\mu(\Gamma)<n`$, the minimum applies. We will use $`0<L_0\le H_0`$ as checked in every table.

## 3. Additional table bounds

Use $`n,k,h_0,t`$ as in [the integer tables](weights.md#3-integer-tables-and-averaging), with $`t`$ the integer tilt parameter. In a rounded state with active hole masses $`a,b`$ set

```math
\delta=\max(0,a+b-n-k-1),\qquad
D_*=\max(0,a-k-1,b-k-1,a+b-k-3h_0-1,2\delta).
```

When $`X,Y`$ above are both non-full, [the two-projection bound](polynomial.md) gives

```math
n\mu(X),n\mu(Y)\ge\delta,\qquad
n(\mu(X)+\mu(Y))\ge D_*
```

at the rounded inputs for $`A_0,B`$, when these inputs have positive measure before rounding. This uses the error of less than one in the sum of the rounded masses. With $`Y`$ empty one may also use the single projection $`D_3`$.

Write $`P`$ for the table entry **in integer units**. The [checker](check_tables.cpp) verifies the following additional conditions. In a single projection to $`q-jh`$, $`j=2,3`$, the potential is at most the corresponding lower bound $`d_j`$ times the unit price of ordinary measure at the output, or the full total when $`d_j=n`$. The unit price is one for ordinary rates. For tagged rates it is $`S=10000`$ off a tag and $`S-t`$ on a possible tag. Decreasing $`a`$ by one lowers $`P`$ by at most the corresponding unit price at the first input. Dropping the first flag lowers it by at most $`t`$ for ordinary rates and $`tn`$ for a tagged first input.

**Ordinary rates.** The total is $`n+t`$. The additional bounds are

```math
P\le\min(D_*,L_0-t+\delta),\qquad
P\le H_0-t \quad\text{if }a+b\le n+k. \tag{2}
```

Here $`L_0\ge t`$. The Haar surplus in §2 can lose at most $`t`$ in these units, by allowing the two extra-law hole masses to be one.

**Tagged rates.** The total is $`Sn`$. In mode A write $`f`$ for the flag of the first input. Put $`I=1`$ in modes $`C_1`$ and F and zero otherwise. The labels $`q-2h,q-3h,2q-3h`$ can be tagged only at $`h/q=1/2,1/3,2/3\bmod\ell`$, respectively. The first case is necessarily in F, the other two require $`I=1`$. These possibilities are mutually exclusive, and the tags of $`2(q-2h)`$ and $`q-2h`$ agree. Only A tags $`h`$ and its multiples. The checker uses precisely these possible output tags for the single projections. With $`SL_0\ge tn`$, it also verifies

```math
\begin{aligned}
  P&\le(S-tI)D_*+tI\delta,\\
  P&\le S(L_0+\delta)-tn(I+\mathbf1_{\mathrm A}(1-f)),\\
  P&\le SH_0-tn(I+\mathbf1_{\mathrm A}(1-f))
  &&\text{if }a+b\le n+k,\\
  P&\le SH_0-tn+\min\big(tn,\ S(b-k-1)_+,\ SL_0\big)
  &&\text{in A with }f=1,\ a+b\le n+k.
\end{aligned} \tag{3}
```

Terms involving $`f`$ outside A are interpreted as zero.

Round $`A_0\subseteq A`$ with a common additive offset for the ordinary masses and a common uniform flag threshold when there is a first flag. Keep the second input and its rounding unchanged. Write $`P_0`$ for the table entry with $`A_0`$ replacing $`A`$. On averaging, the deletion bounds give

```math
\mathbb E(P-P_0)\le \text{total}\cdot w_h(A_2).
\tag{4}
```

In A let $`f_0\le f`$ be the nested first flag. Then $`\mathbb E f_0=\nu(A_0)`$ and $`\mathbb E(f-f_0)=\nu(A_2)`$.

## 4. The tripled target

In integer units the tripled target, including its extra if used and the payment for $`Y`$ when present, has surplus at least $`\mathbb E P_0`$. In A the same surplus is also at least

```math
\mathbb E\big[f_0\min(tn,\ S(b-k-1)_+,\ SL_0)\big]. \tag{5}
```

These are alternative bounds. To prove them, null $`A_0`$ or $`B`$ is immediate. Otherwise use $`a`$ for the rounded count of $`A_0`$ in this section and take the following cases in order.

* If $`X`$ or the terminal extra is full, the first occupancy pays. It includes $`3A_0`$ so its weight bounds the required expectation by the individual ceiling in the table and doubling or tripling invariance. It also bounds $`tn\,\mathbb E f_0`$ in A. A full $`Y`$ suffices by itself since the underlying row has nonnegative surplus at this threshold.
* If the first occupancy is full, the payments at $`X,Y`$ suffice. On $`I_s`$ use the third projection. Outside $`I_s`$ the payment in ordinary units is at least $`D_*`$. In tagged units it is at least $`(S-tI)D_*+tI\delta`$, since the two sets together have at least $`D_*`$ grid units, each has at least $`\delta`$, and at most one can be tagged. Apply (2) or (3). In A neither is tagged, so either projection argument also gives (5) from the bound $`(b-k-1)_+`$.
* Otherwise both ordinary holes have positive measure. In Haar units their row, including the terminal extra when used, has surplus at least $`L_0`$ by (1) and $`H_0\ge L_0`$. The fourth position $`Y`$ adds at least $`\delta`$. On $`I_s`$ the missing fourth position costs nothing in this bound, since non-fullness of $`X`$ and the third projection imply $`\delta=0`$.

In the last case ordinary surplus is at least $`L_0-t+\delta`$. For tagged rows with $`I=1`$ allow the loss $`tn`$ on a single charged position. In A only $`3h`$ or the grouping $`3h,6h`$ can be tagged, so the loss is at most $`tn(1-\nu(A_0))`$. In the other modes there is no loss. Now (2) and the second bound of (3) give the first claim. Also $`SL_0\ge tn`$ gives (5).

## 5. The doubled target and the sum

Return to the rounded count $`a`$ of $`A`$. If the second position of the doubled target is full, the surplus pays the weight of $`A_2`$ by invariance under doubling. Thus (4) and the first bound in §4 give the required $`\mathbb E P`$. If the first position is full, the difference projection pays $`\mathbb E P`$ directly.

Assume both are deficient. Then $`D_2`$ is non-full, hence $`a+b\le n+k`$. In ordinary rates $`H_0-t`$ pays by (2), and in tagged rates outside A use $`SH_0-tnI`$ and (3). In A the surplus is at least

```math
SH_0-tn+tn\,\mathbb E(f-f_0)
```

since the first occupancy includes $`2A_2`$. At every rounded state with $`f_0=0`$ the summand pays $`P`$ by the third bound in (3). At $`f_0=1`$ use the last bound in (3), with the missing amount supplied by (5). Averaging proves the payment of $`\mathbb E P`$.

For $`x>Q/4`$ in the [second extra range](split.md#3-the-two-extra-ranges) there is no tripled target. The pure pair $`2h,4h`$ has the same speed law under doubling, so their integrated occupancy already pays one. The difference projection to $`q-2h`$ pays the source potential on integration.

Divide by the total and integrate the thresholds. Every changed source has its potential paid by its own targets. Apply the ordered successor inequalities to telescope the preceding doublings as in the [basic count](rows.md). This completes the weighted proof of both split bounds.
