# Applying the reflection rates to the ordered lower count

[Main results and proof index](README.md)

All 434 ordinary rows and 586 tagged rows in [the reflection calculation](../reflection/tail.md) are valid here, at the same occupancy thresholds. We give a separate integer verification for the [lower count](rows.md). It uses ordered successors and handles the high alternatives $`q+h`$ and $`2(q-h)`$. The [split supplement](split.md) uses further bounds on the same tables.

## 1. The input at one prime

Use the [ordinary](../reflection/ordinary.txt) and [tagged](../reflection/tag-rates.txt) tables and their base selection in the reflection calculation. For an active prime $`p\ge11`$, let $`P\le p`$ denote its base, $`h_0`$ the table resolution, $`n=Ph_0`$. The ordinary rows give $`k,t`$ directly. For tagged rows take $`k=h_0+j\,\mathrm{step}`$ at entry $`t=t_j`$, starting at $`j=1`$. At seven there are six additional ordinary tests, with $`P=p=7,\ h_0=49`$ and

```math
(k,t)=(82,49),(83,48),(89,46),(90,45),(95,43),(97,42).
```

These are available for the local lower tests. The [average over masks](averaging.md) uses only the rates from eleven up.

Fix the other denominator labels, with the denominator a unit at $`p`$. Let $`E`$ be the set of units at $`p`$ on which denominator density is below one, $`\mu`$ Haar probability on $`\mathbb Z_p`$, and $`\nu`$ Haar probability on its multiples of $`p`$. A row is allowed when

```math
n\kappa<k,\qquad \kappa=\mu(E^c).
```

As in the reflection calculation, if the mean density on the denominator class is less than $`u\le(k-h_0)/(n-h_0)`$, there exist such slices in every required full measure set. Indeed some slices have mean density below $`u`$ on the units, so

```math
\kappa<1/p+(1-1/p)u\le 1/P+(1-1/P)u\le k/n.
```

For ordinary rows use the speed law $`w=(1-\lambda)\mu+\lambda\nu`$ at $`p`$ with $`\lambda=t/(n+t)`$. For tagged rows use $`\lambda=t/10000`$ only on speeds divisible by a specified earlier prime $`11\le\ell<p`$ at which the denominator is a unit. Use $`\mu`$ on the others. Write $`w_v`$ for the resulting active law at position $`v`$ with its other labels fixed. In both cases the other labels have the usual law avoiding the inactive denominator divisors.

At a row with positions $`h,q-h`$ let $`A,B`$ be the sets of active coordinates where the respective hole probabilities exceed a common threshold. Define

```math
\begin{aligned}
  D_j&=\{y-(j-1)x:x\in A,\ y\in B,\ x+y\in E\},\qquad j=2,3,\\
  G&=\{y+2x:x\in A,\ y\in B,\ x+y\in E\},\\
  B^*&=\{y\in B:\mu(A\cap(E-y))>0\}.
\end{aligned}
```

All projections use positive-measure fibers. Write $`L=w_h(A)+w_{q-h}(B)-1`$. We give a potential $`V`$ with

```math
\begin{aligned}
  \max(0,L)&\le V\le\min(w_h(A),w_{q-h}(B),w_{q+h}(G),w_{q-h}(B^*)),\\
  V&\le V'-L'
\end{aligned} \tag{1}
```

for every ordered successor at $`2h,q-2h`$ whose holes avoid $`2A,D_2`$ respectively, up to null sets. Thus the usual complementary-threshold doubling step applies. The two terminal ceilings are for $`q+h`$ and $`2(q-h)`$ respectively, since multiplication by two carries $`w_{q-h}`$ to $`w_{2(q-h)}`$. In a direct row without compatible holes $`G`$ is null, so the potential vanishes. A direct target can therefore be ordered with $`2h`$ first even if it is the larger position. Once first-position occupancy has been increased in a changed source, apply (1) to the new hole sets throughout. Any previous avoidance requirement on its holes persists.

## 2. Projections

Set $`\alpha=\mu(A),\ \beta=\mu(B)`$, both positive here. Round

```math
a=\lfloor n\alpha+R\rfloor,\qquad b=\lfloor n\beta+1-R\rfloor,
  \qquad 0<R<1.
```

Each error has absolute value less than one, as does their sum. Lower bounds in grid units on each projection $`Z=D_2,D_3,G`$ start with

```math
n\mu(Z)\ge\max(0,a-k-1,b-k-1,a+b-k-2h_0-1).
```

If $`a+b>n+k`$ use $`n`$. For $`P=p<67`$ and $`a,b>0`$ also use, for $`D_2`$,

```math
n\mu(D_2)\ge h_0\left(\left\lfloor\frac{a-1}{h_0}\right\rfloor+
  \left\lfloor\frac{b-1}{h_0}\right\rfloor\right)-k.
```

The first two single-input terms follow by fixing a generic translate. Full measure when $`\alpha+\beta>1+\kappa`$ follows by inclusion-exclusion on each fiber since the slope $`\sigma\in\{-1,-2,2\}`$ and $`1-\sigma`$ are units.

Here is a proof of the remaining bounds, using [the prime-power argument](../large-primes/README.md#2-counting-projections-on-a-prime-power) for all three slopes. In a cyclic group of order $`m=p^e`$ put $`H=m/p`$, $`f=|E^c|`$, and

```math
R_1=\lfloor(|A|-1)/H\rfloor,\qquad
R_2=\lfloor(|B|-1)/H\rfloor.
```

Then $`|Z|\ge\min(m,(R_1+R_2)H-f)`$. Indeed for any $`d\ge|Z|`$ and $`k'\ge f`$ we have over $`\mathbb F_p`$

```math
(v+\sigma u)^d(v+u)^{k'}\in(u^{|A|},v^{|B|}).
\tag{2}
```

Take a primitive $`m`$th root $`\omega`$ and form the product of $`Y-\omega^z X`$ for $`D_2`$, $`Y-\omega^z X^2`$ for $`D_3`$ or $`X^2Y-\omega^z`$ for $`G`$, over $`z\in Z`$, and $`XY-\omega^z`$ over forbidden sums. Pad to the stated numbers of factors using arbitrary values. It vanishes on $`\omega^A\times\omega^B`$. Division by the monic root polynomials in the two variables has zero remainder by interpolation, with integral cyclotomic coefficients. Reduce $`\omega\mapsto1`$ modulo $`p`$, put $`X=1+u,Y=1+v`$ and take the lowest homogeneous part to obtain (2).

If the asserted size bound fails, use $`d=(R_1+R_2)H-f-1\ge0`$ and $`k'=f=KH+t_0`$, $`0\le t_0<H`$. If $`d\ge m`$, inclusion-exclusion gives full projection. Otherwise write $`d=JH+H-1-t_0`$ with $`0\le J,K<p`$. The coefficient polynomial of (2) is

```math
(1+\sigma T^H)^J(1+T^H)^K(1+\sigma T)^{H-1-t_0}(1+T)^{t_0}.
```

The polynomial $`(1+\sigma T)^J(1+T)^K`$ of degree $`M=J+K=R_1+R_2-1`$ has a nonzero coefficient at $`R_1-1`$ or $`R_1`$. Indeed its endpoints are nonzero, and two successive internal zeros are impossible. For the latter assertion its coefficients obey

```math
(i+1)q_{i+1}=(\sigma J+K-(\sigma+1)i)q_i+\sigma(M+1-i)q_{i-1}.
```

If $`M<p`$, propagate zeros forward to the leading term. Otherwise reverse the polynomial if necessary, replacing $`\sigma`$ by $`1/\sigma`$ and rescaling, to put the first zero at index at most $`p-2`$. Propagation forward and backward gives zeros from $`M-p+1`$ through $`p-1`$, or already contradicts the constant term. Thus the polynomial is $`V_0+T^p W_0`$ with both degrees at most $`M-p<\min(J,K)`$. At either root $`\rho`$, $`V_0+\rho W_0`$ has at least the required multiplicity since $`T^p-\rho=(T-\rho)^p`$. Thus both linear combinations vanish identically, impossible for two distinct roots. Multiplying the nonzero coefficient by the appropriate endpoint of the lower factor of degree $`H-1`$ now gives a nonzero term at exponents $`(R_1H-1,R_2H)`$ or $`(R_1H,R_2H-1)`$, contradicting (2).

When $`P=p<67`$ use the following further tests for all three projections. Put $`q_0=p^2`$ for $`p\le17`$ and $`q_0=p`$ otherwise, $`K=\lceil kq_0/h_0\rceil`$. At $`1\le d\le pq_0`$, if

```math
i+j=d-1+K,\quad [T^i]\,(1+\sigma T)^{d-1}(1+T)^K\ne0\pmod p,
```

use $`n\mu(Z)\ge\lfloor dh_0/q_0\rfloor`$ when either of the following lines holds.

```math
\begin{aligned}
  a&\ge1+\lceil(i+1)h_0/q_0\rceil,& b&\ge2+\lfloor jh_0/q_0\rfloor,\\
  a&\ge2+\lfloor ih_0/q_0\rfloor,& b&\ge1+\lceil(j+1)h_0/q_0\rceil.
\end{aligned}
```

$`n\mu(A)>a-1`$ and $`n\mu(B)>b-1`$ explain the shift by one in these tests. At order $`pq_0 M'`$ for $`M'`$ a power of $`p`$, pad (2) to projection exponent $`dM'-1`$ and forbidden exponent $`KM'`$ if the projection has size below $`dM'`$. Frobenius and the two nonzero endpoints of $`(v+\sigma u)^{M'-1}`$ give terms at $`((i+1)M'-1,jM')`$ and $`(iM',(j+1)M'-1)`$. Under the respective strict input size bounds these contradict (2).

All these finite arguments pass to Haar probability. Take residues with conditional density above $`3/4`$ separately for $`A,B,E`$ at increasing powers of $`p`$. Their masses converge to the actual ones by differentiation on cylinders. Each output residue witnessed by these three sets lifts to a whole cylinder of the positive-fiber projection, since along a prescribed output the three inputs are individually uniform in their indicated cylinders. Their failures have total probability below one. The comparisons $`n\alpha>a-1`$, $`n\beta>b-1`$, $`n\kappa<k`$ are strict, so the required sizes persist. In particular the finite bound yields $`\mu(Z)\ge\min(1,\alpha+\beta-\kappa-2/p)`$ and the stated improved difference bound.

For the alternative terminal use $`B^*=B`$ when $`a>k`$. Otherwise use

```math
n\mu(B^*)\ge\max(0,b-k-1,a+b-k-h_0-1).
```

If $`B^*=B`$ up to null sets this follows from $`a\le k`$. Otherwise $`J_0=B\setminus B^*`$ has positive measure and its positive-fiber sumset with $`A`$ has measure at most $`\kappa`$. Its measure is at least $`\max(\mu(J_0),\alpha+\mu(J_0)-1/p)`$. To see the latter term, use the same cylinder approximation and a proper finite sumset $`F=A+J_0`$. Properness follows at fine levels because the lifted finite sumset lies in the positive-fiber sumset, whose measure is at most $`\kappa<1`$. The sum of input sizes is at most $`m`$. The exponents $`i=|A|-1`$ and $`j=H\lfloor(|J_0|-1)/H\rfloor`$ add without carry in base $`p`$. Thus $`[T^i]\,(1+T)^{i+j}\ne0`$ by Frobenius, and the same monic division for sums gives $`|F|\ge i+j+1\ge|A|+|J_0|-H`$.

## 3. Integer tables and averaging

The [checker](check_tables.cpp) takes maxima of the projection bounds, using the extra coefficient test only at jumps of its output floor. It expands the polynomials by base-$`p`$ digits. In the product $`L(T)U(T^p)`$, where $`L`$ comes from the lowest digits and has degree at most $`2p-2`$, the coefficient at $`pj+r`$, $`0\le r<p`$, is $`L_r U_j+L_{r+p}U_{j-1}`$ with missing terms zero. Denote the computed bounds for $`D_2,D_3,G`$ by $`d_2,d_3,g`$, and write $`d=d_2`$ in the successor calculation.

For ordinary rows use two flags $`f_1,f_2`$ of means $`\nu(A),\nu(B)`$. Prices are $`a+tf_1,b+tf_2`$, total $`n+t`$. For tagged rows let $`S=10000`$. An untagged first input costs $`Sa`$ and a tagged input costs $`(S-t)a+tnf_1`$, with the corresponding rule for the second input and total $`Sn`$. Only a tagged input needs a flag. At the earlier prime put $`r=h/q\bmod\ell`$. Use precisely these modes for tagged rows.

| Mode | Condition | Ordered child |
|---|---|---|
| A | $`r=0`$ | A |
| B | $`r=1`$ | $`C_2`$ |
| $`C_2`$ | $`r=2`$ | $`C_1`$ |
| $`C_1`$ | $`r=4`$ | F |
| F | other | F or B |

These follow from $`r\mapsto 2r`$ and $`\ell\ge11`$. Only A tags the first position, only B the second. The high extra $`q+h`$ can be tagged only in F.

In grid units the loss is the sum of the input prices less the total. Check a potential at least zero and at least the loss, at most either individual price, and subject to both terminal bounds below.

* For $`G`$, use the total if $`g=n`$. Otherwise use $`g`$ in ordinary rows and $`Sg`$ in tagged rows except for $`(S-t)g`$ in F.
* For $`B^*`$, when $`a\le k`$ multiply its lower bound in Section 2 by one in ordinary rows and by $`S`$ in tagged rows except for $`S-t`$ in B. When $`a>k`$ the individual price suffices.

The ordered child must have counts at most $`n-a,n-d`$. The ordinary child flags are bounded by $`1-f_1,\mathbf1_{d<n}`$ respectively. The persisting flag in A is bounded by $`1-f_1`$ and the new flag on F to B by $`\mathbf1_{d<n}`$. For every indicated child mode check that the parent potential is at most the child potential less child loss everywhere in that lower box. The program constructs candidates by decreasing the upper bounds, and verifies all the inequalities on the final values. Prefix minima along both count coordinates and then the flags give the required minima over full boxes.

Average with uniform $`R`$ and independent uniform flag thresholds, dividing by the total. If an input is null the individual bound forces zero potential, and the child inequality follows from nonnegative child slack. Otherwise the projection bounds apply, including when a rounded count is zero. For each edge, complement $`R`$ for the successor first input and keep its second offset opposite. Avoidance of $`2A`$ gives the first count bound almost surely, and avoidance of $`D_2`$ gives the second. For a persisting first flag complement its independent threshold since doubling preserves $`\nu`$. A fresh second flag can use a new threshold since $`d=n`$ forces a null second hole set. These couplings preserve the prescribed state law on both sides. The terminal bounds are valid on averaging because a full projection has full measure also for $`\nu`$, and otherwise only Haar mass was used, except when the entire second input is eligible. This proves (1).

## 4. Primitive partners

The [disjoint coupling of speed and partner](partners.md) at primes from five up also works at these rates. Fill the active prime last. In an ordinary row $`2t\le n`$, so each marginal probability of divisibility at $`p`$ is at most $`(1/p+1/2)/(1+1/2)<1/2`$. For a tagged row the two masks are already disjoint at $`\ell`$. At most one receives the tilt, so the sum of the two divisibility probabilities is at most

```math
\lambda+(2-\lambda)/p
  \le 3/4+5/(4\cdot13)<1.
```

The two disjoint flags with these marginals exist, and sampling conditional digits gives the required laws. This also shows why the tagged version needs no bound of $`1/2`$ on either marginal alone.

## 5. Reproduction

From this directory run

```sh
work=$(mktemp -d)
g++ -std=c++17 -O3 -Wall -Wextra -pedantic check_tables.cpp -o "$work/rates"
"$work/rates" ../reflection/ordinary.txt ../reflection/tag-rates.txt
```

The output is

```
Seven rates 6
Ordinary rates 434
Tagged rates 586
Total states 336244642
```

The table entries and all displayed bounds use signed integers. The grid has $`n\le510`$, $`h_0\le49`$, the largest total is $`5{,}100{,}000`$, and the largest base used in the polynomial products is 61. All integer products in the projection calculation fit in a signed 32-bit integer. The largest polynomial modulus used is $`17^3`$, and the binomial products are bounded by $`61^3`$. The initial potential values lie between zero and the total. After at most 200 decreasing passes, even an unsuccessful candidate and the final slack are bounded in absolute value by 201 times the largest total, which fits in a signed 32-bit integer. The extra bounds in the [split verification](split-weights.md) use only sums of at most a few table units on this scale. The state total is accumulated in 64 bits.
