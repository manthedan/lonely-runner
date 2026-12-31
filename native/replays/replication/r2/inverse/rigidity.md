# Equality near a progression, including arbitrary deletions

**Separate unaudited extension, 31 December 2026.** This is a candidate proof for hostile review. It uses the lift and residual idea of [A4–8](../../chair/farey/blueprint.md), with intervals where only one original speed fails. All prime estimates used here are proved in [review §1](blueprint.md). No claim of priority. The hypothesis on the number of deletions is essential to this argument.

## Statement

**1.** Let N be an integer tending to infinity and $`V`$ consist of $`N-1`$ distinct positive integer speeds. For an integer $`Q\ge1`$, let $`r=o(N)`$ be the number of labels $`Qs`$ absent from $`V`$, $`1\le s<N`$. They can be **anywhere**. A hole s has depth $`D=N-s`$. Write $`p=p_N(V)`$ for the length with all distances strictly above $`1/N`$. Uniformly along these sequences, for all sufficiently large N,

* If $`r\ge N^\delta`$, any fixed $`\delta>0`$, then $`p\gg r^2/N^2`$. The order of magnitude is sharp.
* If $`p=0`$, there is one integral replacement $`Qt_D(N-D)`$ per hole with $`t_D\ge2`$, $`t_DD=O(\log N)`$. Every changed s is even. The time $`1/(QN)`$ attains clearance $`1/N`$, so ordinary loneliness holds. The case $`r=0`$ follows directly from pigeonhole and this time. In fact $`r\le\log^* N+O(1)`$, sharp up to an additive constant on an infinite sequence. Here $`\log^*`$ counts iterations of natural log to reach at most one.

By contradiction with sequences $`r/N\to0`$, the second assertion holds for all $`r\le cN`$ at all large N, for **some absolute** $`c>0`$. No effective c is claimed. This argument gives no reduction of general lists to this neighborhood.

## Only one original order fails

**2.** Use $`x=Qt\bmod1`$, $`t=(\kappa+x)/Q`$, uniform lift index $`\kappa`$ modulo Q. The r replacements are $`Qa/b`$ reduced, $`b\mid Q`$. For each hole s take

```math
D\le u<N,\quad (u,s)=1,\quad 1\le h\le s,\ hu\equiv1\bmod s,\qquad
x=(h-\lambda/N)/s,\quad 1/2<\lambda<D/u.
```

Allow $`0<\lambda<D/u`$ if $`s>N/2`$. Integrate with $`dx=|d\lambda|/(Ns)`$. For $`s=1`$ take $`h=1`$. Of the original labels only s fails. Indeed a failing w gives an integer $`f=wh-sj`$ with $`|f-w\lambda/N|\le s/N`$, so $`f=0,1`$. Zero implies $`s\mid w`$, and $`w\ge2s`$ cannot fail in this range. One implies $`w\equiv u\bmod s`$, hence $`w\le u`$ and $`w\lambda<D`$, impossible. Different s therefore give disjoint sets, and the u for each s have distinct h.

**3.** A replacement hits if $`|f-a\lambda/N|\le sb/N`$, $`f=ah-sj`$, $`b\mid a\kappa+j`$ for some j. Over **any** of §2 restricted to $`\lambda\le\Lambda\le1`$, its total nonzero-f cost at one s is at most

```math
2(sb+a\Lambda)N^{-1}\min\{\Lambda/(Nsb),2/(Na)\}\le 6\Lambda/N^2.
```

Indeed with $`g=(a,s)`$ there are at most $`2(sb+a\Lambda)/(Ng)`$ nonzero f divisible by g. Each gives at most g possible u by $`fu\equiv a\bmod s,\ (f,s)=g`$ and the complete residue interval for u. For each such pair intersect its contact interval with the domain and pay $`1/b`$ for the lift. No height restriction appears.

**4.** Zero f requires $`a=t s`$, $`b\mid s\kappa+h`$, $`t\lambda\le b`$. In any collection of possible zero contacts at s, $`s\kappa+h`$ is uniform modulo the joint modulus since s is a unit there. If all $`b>1`$ and their reciprocal sum is B, avoidance has probability at least $`\prod(1-1/b)\ge e^{-2B}`$. The prime valuations truncated to this modulus are independent, and the avoidance indicators decrease in them. Two functions monotone in the same direction on one variable have nonnegative covariance by comparing two independent draws. Conditioning on one variable and inducting gives the same on the product and then for any number of indicators. Another lower bound with at most r tests is $`1/(r+1)`$, by avoiding one chosen prime per b, the j-th distinct prime being at least $`j+1`$.

On $`\lambda>1/2`$ every zero contact has $`b>1`$ since $`Qs`$ is absent. For any set of l replacement rows, sum B over all holes, including all possible contacts in this range. The result is at most $`2l`$, since a fixed row has distinct integers $`t=a/s<2b`$.

**5.** Write $`Y_s=\varphi(s)/s`$, with $`\varphi`$ the totient and $`\tau`$ the divisor count. For any interval of L integers in $`[1,N]`$,

```math
\sum_s Y_s^{-2}\ll L+\log^2(2N).
```

Expand over squarefree divisors with multiplicative weights $`w(p)=(1-1/p)^{-2}-1=2/p+O(1/p^2)`$. The main term uses $`\prod(1+w(p)/p)<\infty`$, the rounding term $`\prod_{p\le N}(1+w(p))\ll\log^2(2N)`$. Consequently for any k distinct depths, $`k\gg N^\delta`$, fewer than $`k/4`$ have $`D Y_s<\eta k`$ for a small absolute $`\eta>0`$. Count $`D<\eta k`$ directly. On $`2^j\eta k\le D<2^{j+1}\eta k`$, $`j\ge0`$, use the displayed bound divided by $`4^j`$, then sum. Also $`Y_s\gg1/\log\log(10N)`$ and interval counts of units modulo s differ from density times length by $`O(\tau(s))=N^{o(1)}`$, by [review §§1,10](blueprint.md).

## Many holes, $`r\ge N^\delta`$

**6.** Choose a sufficiently large **fixed** integer W, set $`T=W^2`$, $`M=\lfloor N/(16T)\rfloor`$. Call $`D\le M`$ terminal. For each terminal hole with an integral replacement $`Qts,\ t\le T`$, select one such row. It has $`t\ge2`$. No row can serve two such s since $`0<t|s'-s|\le TM<N-M`$. Let n count nonterminal holes and k unselected terminal holes. There are $`l=n+k`$ remaining rows. Choose a sufficiently small fixed $`\rho>0`$ **after** W.

**7.** If $`n\ge\rho r/2`$, take $`D\le u<\min(4D/3,N)`$, $`1/2<\lambda<3/4`$. For every such nonterminal hole these units number $`\gg_T\varphi(s)`$. If $`s\le D/3`$ we have a complete residue interval, otherwise use §5 with $`D\gg_T N`$. By §4 applied to all r rows, all but at most $`n/4`$ holes have $`B\le8r/n`$ among the n. By §5 over all s, only $`O(N(r/N)^{3/2})=o(r)`$ have $`Y_s<(r/N)^{3/4}`$. Thus $`\gg n`$ holes each give length $`\gg_{T,\rho}(r/N)^{3/4}/N`$ after zero contacts. The loss to nonzero contacts is at most $`6r/N^2`$ per hole by §3. Summing gives the required bound.

**8.** Suppose $`n<\rho r/2,\ l\ge\rho r`$, so $`k>n,\ k>\rho r/2`$. On each unselected terminal hole take

```math
WD\le u<2WD,\qquad 1/(4W)<\lambda<1/(2W).
```

This lies in §2. No selected row has zero contact. Among the l others, an active zero requires $`t<4Wb`$, excluding $`b=1`$ by nonselection. For any one row the possible integers $`a/s`$ number at most $`1+aM/(N-M)^2\le1+b/W`$ if any are active, using $`a<4WbN`$. Thus $`\sum B\le2l\le4k`$. At least $`k/2`$ holes have both $`B\le16`$ and $`DY_s\ge\eta k`$ by §5. At each, at least $`WDY_s/2`$ units occur, so length after all zero contacts is $`\ge c_0 D Y_s/N^2`$ with absolute $`c_0>0`$. Nonzero contacts of the l remaining rows cost at most $`3l/(WN^2)`$.

**9.** For a selected row $`a=t s'`$ on such a hole, any nonzero hit forces

```math
f>0,\qquad fu=t(s'-s),\qquad 1\le c=s'-s<D.
```

Indeed $`f\ge0`$ by the strip, and the congruence is exact since $`fu\le u+tD`$ and $`u+2TM<s`$. Hence $`(c,s)\mid f\le1+W`$. There is at most one selected row per c. The number of possible c is at most

```math
\sum_{\substack{g\mid s\\g\le1+W}}
  \left(\frac Dg\frac{\varphi(s/g)}{s/g}+O(\tau(s))\right)
  \ll DY_s\log(2W)+W\tau(s).
```

Use $`\varphi(s/g)/(s/g)\le Y_s g/\varphi(g)`$ and [review §13](blueprint.md). Since $`DY_s\gg k`$, the last error is negligible for fixed W. By §3 all selected rows together cost $`O(DY_s\log(2W)/(WN^2))`$. Choose W large enough to absorb both nonzero losses from §§8–9 into half the absolute lower bound of §8. This choice is independent of $`\rho`$. Summing gives $`\gg k^2/N^2`$.

**10.** Finally let $`l<\rho r`$. On the selected holes use §7's u and $`\lambda`$, additionally requiring u prime to all primes through T. The selected rows cannot hit. Zero is excluded by §4, and the equation in §9 would imply $`u\mid c<D`$. For $`DY_s\ge\eta r`$ the number of these units is $`\gg_T DY_s`$ by inclusion-exclusion, with error $`O_T(\tau(s))`$. For all but $`2l`$ holes the remaining rows have $`B\le1`$ by §4. At least $`r/2`$ selected holes satisfy both conditions for small $`\rho`$, giving $`\gg_T r/N^2`$ each before nonzero hits by those l rows. Their cost $`6l/N^2`$ is absorbed by choosing $`\rho`$ sufficiently small. This proves the quantitative assertion.

For sharpness double the last r labels of $`[1,N-1]`$, $`Q=1`$. In [A4](../../chair/farey/blueprint.md)'s negative wing the doubled s requires $`u<2D`$, while $`u\ge r+1-D`$. Reflect and sum to get $`p\ll N^{-2}\sum_{D\le r}D(1+\log(2r/(r+1-D)))\ll r^2/N^2`$.

## Few holes and zero strict length

**11.** Suppose $`p=0,\ r>0`$. Then $`r<N^{1/8}`$ eventually. Any hole with $`D\ge\sqrt N`$ supplies length $`\gg DY_s/N^2`$ before replacements using §7's intervals (unit count $`\gg\min(D,s)Y_s`$), with the same two cases $`s\le D/3`$ and $`s>D/3`$. Retain at least $`1/(r+1)`$ after zero contacts. This dominates $`6r/N^2`$, impossible. Thus all depths are below $`\sqrt N`$.

**12.** Repeat §6 with $`M=\lfloor\sqrt N\rfloor,\ W=\lfloor N^{1/8}\rfloor,\ T=W^2`$, so $`TM<N/16`$ eventually and $`l=k`$. If $`k>0`$, §8 gives at least one unselected hole with $`B\le 8,\ D\ge k/4`$ by counting smaller depths directly. The same unit count works because $`WDY_s\gg W/\log\log(10N)`$. The length after zero contacts is $`\gg DY_s/N^2`$. Now §9 gives at most D possible selected rows simply by $`0<c<D`$. Total nonzero cost is at most $`3(k+D)/(WN^2)`$, impossible. Thus every hole has its own $`t_D\le T`$, accounting for all replacements. As $`0<t_DD<N`$, all labels pass weakly at $`1/(QN)`$, and $`p=0`$ excludes strict points by openness.

## How many changes can equality support?

**13.** For a changed s and a unit $`D\le u<t_DD`$, take $`\lambda`$ just below $`D/u`$, above $`1/t_D`$. Its replacement passes since $`1<t_D\lambda\le T<N-1`$, and §2 clears every unchanged label. To prevent strict clearance another changed order $`s'=N-d`$ must hit. The §9 congruence still becomes equality since $`u+2TM<s`$, with $`c=D-d>0`$. Passing to the endpoint along a fixed row (f is fixed by u) forces

```math
u\mid t_d c,\qquad t_d d\le u,\qquad g=(u,c)\ge d,\qquad i=u/g>1,\ i\mid t_d.
```

Indeed $`|f-t_d s'\lambda/N|`$ there equals $`t_d s d/(uN)`$. Equality in $`t_d d\le u`$ is allowed. Depth one cannot change, by $`u=1`$.

**14.** Every prime power $`p_0^a\in[D,t_DD)`$ must have $`p_0\mid s`$. Induct on D. Otherwise §13 gives $`g\ge d\ge2`$ and $`i>1`$, so $`p_0\mid c,\ p_0\mid t_d`$. The first power of $`p_0`$ at least d is below $`p_0d\le t_d d`$, forcing $`p_0\mid s'`$ by induction, a contradiction. Thus every prime through $`t_D`$ divides s, including 2. All primes between $`\lfloor t_DD/2\rfloor`$ and twice that integer (open interval) divide s. The dyadic prime bound gives $`t_DD\ll\log N`$.

**15.** A unit $`u=p_0^a q^b\in[D,2D)`$ with primes $`p_0<q<2p_0,\ a,b\ge2`$, is also impossible. In §13, g divides c and is prime to s, hence to $`s'=s+c`$. All primes of g therefore exceed $`t_d`$ by §14, whereas all primes of i are $`\le t_d`$. Both factors exceed one, forcing $`i=p_0^a\le t_d<q`$, impossible.

**16.** Take two changed depths $`D<E`$, D large. Set $`Y=\lfloor\exp((\log D)^{1/5})\rfloor,\ \xi=(\log Y)^{-2}`$. For either $`F=D,E`$, all primes in $`(Y,2Y)`$ missing from $`N-F`$ lie in an interval of length $`2\xi Y`$. Otherwise choose two $`p_0<q`$ among them with $`q/p_0\ge1+\xi`$. Put $`n=\lfloor\log(F/4)/\log p_0\rfloor`$. Then $`p_0^{n-2}q^2<F`$ while $`p_0^2 q^{n-2}>F`$, since $`p_0^n>F/(4p_0)`$ and $`(n-2)\log(1+\xi)\gg(\log Y)^2`$. Successive terms $`p_0^{n-j}q^j`$ for $`2\le j\le n-2`$ have ratio below two, violating §15.

The omitted primes thus have total log weight $`O((1+\xi Y)\log Y)=o(Y)`$ for either depth. By the dyadic prime bound the common prime divisors force $`\log(E-D)\gg Y`$. Consequently $`B(F)=(\log F)^{1/5}/6`$ satisfies $`B(E)\ge\exp B(D)`$ for large D. Iteration gives $`r\le\log^* N+O(1)`$, absorbing the bounded initial depths.

**17. Sharp examples.** Set $`D_1=2,\ P_i=\prod_{p_0\le2D_i}p_0,\ D_{i+1}=D_i+P_i`$, and $`N=D_{j+1}`$. Double exactly $`s_i=N-D_i,\ i\le j`$, leaving all other labels unchanged, $`Q=1`$. These are distinct primitive races with $`P_i\mid s_i`$ and largest depth $`O(\log N)`$. If strict, some original $`s=s_i`$ fails by pigeonhole on $`0,x,\ldots,(N-1)x`$. Reflect so $`x=(h-\lambda/N)/s,\ 0\le\lambda\le1`$. Then $`(h,s)=1`$, since otherwise $`s/(h,s)\le s/2`$ is unchanged and fails. The doubled label needs $`\lambda>1/2`$. The unit $`u\in[D_i,N)`$ inverse to h is odd and unchanged, so $`u\lambda<D_i`$ by its residue 1. This contradicts $`P_i\mid s`$, since no integer in $`[D_i,2D_i)`$ is prime to s. Thus $`p=0`$. Since $`D_{i+1}\le\exp(CD_i)`$, enlarging C gives $`C D_{i+1}\le\exp(CD_i)`$, hence $`\log^* N\le j+O(1)`$. This is sharpness along a sequence, without a claim at every N.

**18. Finite criterion and boundary.** When only the last m labels may change, all by multipliers $`t_D`$ (one for unchanged), $`3m\max t_D<N-m`$, [A4](../../chair/farey/blueprint.md) gives an exact test. In its negative wing write $`x=(h-\lambda/N)/s`$. Own clearance requires $`u<t_DD,\ \lambda>1/t_D`$. For each $`m+1-D\le u<t_DD,\ (u,s)=1`$, take $`0<z=(D-u\lambda)/s<(D-u/t_D)/s`$. Remove $`|(N-d)z-d|\le u/t_d`$ for every $`d<D`$ with $`u\mid t_d(D-d)`$. This follows by substituting §9's equation, valid since $`u+2m\max t_D<s`$. Sum remaining lengths times $`2/(Nu)`$ by reflection. This also handles $`u<D`$, omitted in the lower bounds.

For a **single** change $`s>N/2`$ to $`ts`$, any integer $`t\ge2`$, strict clearance is equivalent to some unit $`u\in[D,N)`$ with $`u<tD`$. Necessity follows as in §17 since all other labels remain, and sufficiency by taking $`1/t<\lambda<\min(D/u,(N-1)/t)`$ in §2. A prime-power test alone misses composite units, as [the checks](results.txt) illustrate.
