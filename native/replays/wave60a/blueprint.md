# Wave 60A — exterior products and an exact dyadic obstruction

**Step 1** [setting]. Unaudited. Take $`2<C=2+b\le9/4`$, $`a=(1-b)/3`$. For actual limits assume positive integer
$`V_n\subset[1,Cn]`$, $`|V_n|\le n+o(n)`$, $`p_n\to0`$, weak profile $`0\le f\le1`$ on position times profinite Haar, extended by zero.
All assertions on variable positions and marks hold almost everywhere. Only the pressure and unit mean inputs require Case 1.
The sharp cutoff below concerns a relaxation. No unrestricted height improvement is claimed.

**Step 2** [THM_RIGHT_CONTACT Steps 2–7, THM_W54E_UNIFORM_CONTACT Steps 4–5]. Take exterior odd $`q=2n+D>Cn`$ close to the height.
On $`0<v<q/2`$ write $`z=[v]+[q-v]`$, $`B=[v][q-v]`$, $`N=(1-[v])(1-[q-v])`$ for membership brackets.
Put $`R(v)=B(v)-N(h)`$ with $`h=v/2`$ for even inputs, $`h=(q-v)/2`$ otherwise. Total signed sum is at most $`-D/2+o(n)`$.
Except for noncoprime inputs and shifted failures, negatives occur only at even $`v\le2D`$ or selected odd $`v\le D`$.
At the upper endpoint use the finite classification as in Wave 54E, allowing a vanishing strip as $`D/n\downarrow1/4`$.
Indeed with the actual height the third escape requires $`n-D\le h\le3n/4`$, and the strict size exclusions with bound
$`3n`$ in THM_RIGHT_CONTACT Steps 3–5 have slack at height $`9n/4`$ (or apply THM_W28B_NEXT_INTERVAL Phase 2 Step 3).
Expand $`B=z-1+N`$ through $`D`$ on evens. Even cancellations leave odd $`N`$ through $`D`$ which together with
odd negative costs use each odd label at most once, by absence versus presence. Thus for any $`W\subset(2D,q/2)`$

```math
\sum_{2\mid v,\ v\le D} z(v)+\sum_{2\mid v,\ D<v\le2D} B(v)+\sum_{v\in W} R(v)
  \le D/2+o(n)+O(J_q+q-\varphi(q)).
```

**Step 3** [2, OBJ_W60A_PRODUCTS]. For **every** profinite unit $`s`$ take $`Q=(C,s)`$, $`v=(x,t)`$ with $`0<x<C/2`$.
Use Step 2 formulas with $`q=Q`$ and brackets replaced individually by $`f`$. Write $`\int_E`$ for Lebesgue times Haar on the specified set.
Then $`R\ge0`$ except at even $`x\le2b`$ or odd $`x\le b`$ (parity always refers to the mark), with $`R\ge-f(v)`$ on the odd exception, and

```math
\int_{2\mid t,\ x\le b}z+\int_{2\mid t,\ b<x\le2b} B+\int_{2b<x<C/2}R_+\le b/2. \tag{A}
```

**Step 4** [2–3, transfer]. Average first over all denominators in a fixed exterior interval in the unit word of $`s`$ modulo $`k!`$.
Shifted failures average to $`o(n)`$ by the cited spacing bound. Mean nonunit fraction is $`O(\sum_{p>k}p^{-2})+o(1)`$
by counting multiples in the progression (reciprocal-weighted rounding costs $`O(\log n)`$ before normalization).
Test the sign inequalities on any position intervals and cylinders of $`v`$, and take finite unions of such cells for $`W`$, restricted to the tail.
Each product uses two **distinct** integer coordinates, either $`(v,q-v)`$ or $`(h,q-h)`$. In these coordinates the summation is product
measure restricted by linear inequalities and finite congruences. For the second pair use $`v=2h`$ or $`q-2h`$ with the indicated parity.
Thus weak product convergence replaces each bit by its profile, with the same Jacobians and congruence factors as for constant bits.
Real boundaries are null. No independence for three labels is assumed. Shrink the interval and let $`k\to\infty`$.
Translations converge in $`L^1`$ also after halving on either branch, since all unary images have uniformly bounded densities.
Cell approximation gives the sign inequalities and permits the positive set of the resulting kernel as $`W`$. This proves Step 3.

**Step 5** [3–4, THM_UNIT_MEAN, THM_UNIT_PRESSURE]. Rebuild the Wave 58A example. On $`(0,2)`$ use $`1/2`$ except for odd
marks above one, where use one on avoidance of odd primes through 23 and $`1/4`$ otherwise. Above two use only odd avoiders through
$`2+b/32`$. Write $`u=\prod(1-1/p)`$, $`t=\prod(1-2/p)`$ over those odd primes, $`m=(1+3u)/4`$.
Its mass is $`3/4+m/2+bu/64<1`$. Conditional unit mean $`1/4+9u/8>5/12`$ passes, as do sufficiently narrow rough collars.
But (5) of THM_UNIT_PRESSURE fails at $`1/5<2-y<1/4`$ on odd marks divisible by 23 avoiding all other primes through a large cutoff
and with sufficiently small remaining reciprocal loss. This set has positive measure by the tail estimate. Conditioning on avoiding 23 alone
gives $`Q(r)-1\le1/176`$ since the removed conditional mass is $`7/8`$. Further conditioning changes this arbitrarily little,
whereas the right side is at least $`(2/5)/32`$.

**Step 6** [3–5, verify.py products]. In (A) the first two terms are $`b/4+bu/64+bm/4`$. In the tail on even inputs the remainder is
$`(F+G-1)/2`$ where $`F=f(Q-v)`$ and $`G=f(Q-v/2)`$. On odd inputs it is the same with $`F=f(v)`$, $`G=f((Q+v)/2)`$.
Each variable odd upper label has avoidance probability $`u`$, two together $`t`$ by distinct roots $`s,2s`$ or $`0,-s`$ at each prime.
The second label is odd on half of each parity by the mod-four lift. The first uses the upper odd rule on all evens and on odds above one.
Thus the tail is $`(1-2b)(3u+t)/16+(b/2)(2u+t)/8`$. The total left side is

```math
711747/10816624+(197882/676039)b,
```

forcing $`b\ge2349/7400>1/4`$. Even the local sign fails where $`t_v=2\bmod4`$ and $`3\mid s-t_v`$ on $`2b<x<1`$,
writing $`t_v`$ for the input mark. This calculation couples both reflections before any chain truncation.

**Step 7** [THM_ALL_RAYS, THM_FOUR_RAYS, THM_TERNARY_CARRY]. At zero shear take denominator $`2-b/2`$ and input $`b`$,
perturbing in the strict cell. The four hits are the denominator, input and denominator plus or minus input.
Fix odd denominator and even input both zero modulo three. Means over primes at least five are $`1/4,1/2,1/4,0`$,
violating $`S+\max\ge2`$. Averaging three back gives $`S=2m+1/2>4/3`$, passing the ternary numerical alternative here.
More generally at height two a double gives capped activation one, otherwise at least three directions occur by BARRIER_W34B_PARITY
Step 3. Each singleton below two has odd-place mean at least $`m`$. Thus the ternary sum test passes for applicable four-ray lists
with capped activations (no determinant three), including longer individual hit lists. This does not specify actual fused laws.

**Step 8** [THM_ALL_RAYS, THM_W34B_MOD6_PRESSURE Step 12]. A position-independent half base is unnecessary.
If $`f\le1/2`$ below one, the strict three-hit cell $`x,y,x+y`$ near $`x=y=z/2`$ for $`2C/3<z<2`$
forces $`f(z)=1`$ on all marks. Indeed take shear zero and denominator $`z`$, then apply the full-or-sum-two alternative.
Almost every output has a positive measure of primitive completions by positivity of its totient product.
Thus every such piecewise window with positive upper deficit there fails even at $`9/4`$, regardless of prime rules or right padding.

## Sharp barrier for the exterior method

**Step 9** [3, THM_UNIT_PRESSURE, THM_UNIT_MEAN, OBJ_W60A_WINDOWS]. Consider the following relaxation. Set
$`0<e\le\min(b,1/100)`$, $`A=a+e`$, $`L=A+b`$. Above one take precisely the odd marks prime to three on $`(2-A,2+e)`$
and odd multiples of three on an arbitrary measurable subset of $`(2-A,2)`$. Below one allow arbitrary profiles.
Require mass at most one, the exterior signs and (A) for every unit, pure doubling $`f(v)+f(2v)\ge1`$ for $`0<x<(3-C)/2`$,
the unit mean and THM_UNIT_PRESSURE (1) for some positive constant and (5) for the whole left strip.
Feasibility for some $`e`$ holds **exactly when** $`b>11/95`$. The right collar constant may depend on the witness.
We include no interior omitted-denominator signed tests or general frame disjunctions.

**Step 10** [3,9]. For necessity suppose $`b\le11/95`$, so $`L<1/2`$, $`a>2L/3`$.
Use reflected coordinates $`v=C-z`$ for the extra multiples of three, writing $`P,D`$ for lengths in $`(L/2,L),(b,L/2)`$.
Write $`M_0,M_1`$ for missing mass below one on multiples of three and their complement respectively. Thus

```math
M_0+M_1\ge (A+e)/3+(P+D)/6.
```

Odd inputs through $`b`$ are full by the odd sign bound since both midpoint labels are in the empty region just above one.
For any low deficit at $`h>b`$ we must have $`f(Q-h)=1`$ or both $`f(2h),f(Q-2h)>0`$ by the sign at the folded double
(the index $`2h`$ is even before folding, and if reflected odd it exceeds $`b`$ since $`h<1`$).
Consequently no deficit occurs above $`L`$ since then $`Q-h`$ is empty and either $`2h>1`$ or $`Q-2h`$ is empty.
Odd deficits require $`h\le L/2`$ because $`Q-h`$ is even. Even deficits above $`L/2`$ on marks prime to three require
the extra upper window at reflected position $`h`$ by choosing $`s\equiv h\pmod3`$. Odd deficits prime to three similarly
require it at $`2h`$ by choosing $`s\equiv2h\pmod3`$. Two fixed unit choices suffice.

**Step 11** [10, dyadic matching]. Root even chains at $`L/2<v<L`$ and halve while even, keeping only even nodes.
At valuation $`j\ge1`$ this gives $`j`$ nodes. Doubling preserves real times Haar measure onto its image.
Adjacent deficits sum to at most one by the pure test. At $`j=1`$ include also the odd predecessor when above $`b`$,
sharing the same one unit and the same top permission by Step 10. Thus at most $`\lceil j/2\rceil`$ is missing,
or $`\lfloor j/2\rfloor`$ if the top is forbidden. Conditional on even marks these average to $`4/3,2/3`$ by geometric weights.
Uncounted odd deficits below $`L/4`$ cost at most $`(L/4-b)_+/6`$ on multiples of three, and $`D/6`$ otherwise by the reflected double.
Multiplying by top densities $`1/6,1/3`$ gives

```math
M_0\le L/9+(L/4-b)_+/6,\qquad M_1\le L/9+2P/9+D/6.
```

**Step 12** [10–11]. As $`P\le L/2`$, substitution first gives $`b>L/4`$ (below that split the demand grows twice as fast as the allowance).
Now the $`D/6`$ allowance vanishes since there are no uncounted odd deficits, so $`P\ge2L-6b+6e+3D`$.
In particular $`D<L/2-b`$ since $`b<L/3`$, and some inner omissions remain. Let $`d_0`$ be the essential supremum of distances in $`(0,a)`$ missing the extra class, zero for an empty set.
Then $`d_0\ge a-P-D`$. For positive $`d_0`$ take omissions approaching it with marks divisible by three avoiding all further primes
to growing precision with remaining reciprocal loss tending to zero, as in Step 5. In (5) conditioning thus tends to avoiding three.
Only odd units at three contribute on the right after conditioning. Hence

```math
(A+e)/2-3M_1/2\ge\min(2d_0,A)/8.
```

Combining with mass gives $`P+D+\min(d_0,A/2)\le2L/3`$. Since $`a>2L/3`$, the minimum must be $`A/2`$.
Thus $`2L-6b+6e\le2L/3-A/2`$, forcing $`39b\ge11L+36e`$ and contradicting $`b\le11/95`$.

**Step 13** [9–12, EX_W60A_PATHS]. Conversely take $`b>11/95`$. Use $`l=a+b\le1/2`$ and define
$`p=\max(0,2l-6b)`$, $`g=\min(l/2,9a/8-l/2)-p>0`$ by piecewise linearity and the endpoint checks in verify.py.
Set $`e=g/100`$, $`P=p+g/2`$. Fill the extra class at reflected positions $`(l/2,l/2+P)`$.
Below one start full. On even chains of Step 11 rooted instead in $`(l/2,l)`$ omit alternating even nodes,
starting with the top on multiples of three and on the extra positions, starting with the second node otherwise.
All odds stay full. This gives pure doubling throughout $`(0,1)`$, and
$`M_0=l/9`$, $`M_1=l/9+2P/9`$. The mass is strictly below one by $`P>2l-6b+12e`$, so no tiling is possible.
The unit and rough tests hold by the collars. In (5) every omitted odd mark shares three. Avoiding further divisors leaves
the same conditional mass since the construction elsewhere uses only binary marks. Thus $`Q(r)-1=(a+2e)/2-3M_1/2>A/8`$
dominates every row by the choice of $`P`$. At $`9/4`$ the parameters $`(e,P,M)`$ are $`(1/3200,1/64,3109/3200)`$.

**Step 14** [2,13]. For any unit, a missing low $`h>b`$ is even. Above $`l/2`$ its reflection is present by the top rule.
Below, at least one of the two reflections is a ternary unit and both positions lie in the left strip. The double is present.
Thus a zero slot here has a double with both bits present. Missing low inputs through $`b`$ can give only allowed even negatives.
Middle zero slots above one double into the selected odd prefix. This proves the signs and the Step 2 cancellation proves (A)
directly by integration, since folded doubling permutes slots preserving measure and total signed integral is mass minus $`C/2`$.

**Step 15** [9–14, THM_W34B_MOD6_PRESSURE Step 12]. The mixed frame kills the entire Step 9 family.
For $`0<x<L`$ take $`y`$ near $`7/6`$. Then $`y>C/2`$, $`x+2y<3`$, $`1<y<x+y<2-A`$.
Only $`x,y,x+y`$ occur. Thus $`x`$ must be full on all marks up to null sets. Above $`L`$ the Step 10 sign argument still applies
even if $`L>1/2`$. This contradicts mass. The obstruction at $`11/95`$ is sharp only for Step 9, without this mixed test.
