# The shorter alternative at the square-root threshold

## 1. The lift estimate

Use

```math
H=N^{1/2+o(1)},\quad d=H N^{o(1)},\quad
M=H/P,\quad P=N^{p+o(1)},\quad 0<p<.01.
```

Let $`F`$ and $`G`$ be as in [Rational §1](rational.md#1-statement-and-scale), with the same unit and smoothness conditions. We show that (2) of [Transfer](transfer.md#1-statement) is impossible. Only the power gaps $`M^2/N,M/d,M d/N,d/M^2\le N^{-\xi}`$ for some $`\xi>0`$ are used in §§1–2.

Suppose $`\mathcal L_d G(x)\gtrsim1`$ on a set of measure $`\gtrsim M/N`$. Put

```math
Z=N M/d,\qquad K=M^2/d.
```

Select $`\gtrsim K`$ representative points $`x`$ in the set separated by $`\gtrsim 1/Z`$, using cells of size comparable to $`1/Z`$ on which the set has comparable measure. Take just these cells at a common dyadic density band, retaining total measure $`\gtrsim M/N`$. This costs subpowers by cutting off sufficiently small densities first, since the required total measure is bounded below by a reciprocal polynomial. Write $`K_X`$ for the number of retained points.

Each point sends the multipliers $`m\asymp M`$ in the sum to bins of size comparable to $`d/N=M/Z`$ according to $`m x\bmod1`$. On each bin use the supremum of the lift vector norm $`\|\mathbf F(y)\|`$ as in [Transfer §2](transfer.md#2-cells-and-vectors). The sum of the squared suprema is $`\lesssim1/d`$ by Parseval and the same first derivative argument, now with maximal derivative cost $`\lesssim N/d`$.

The sum of the bin suprema over the edges from each $`x`$ is $`\gtrsim1`$ since every multiplier is a unit modulo $`d`$. Thus by Cauchy the total number of paths from one point to another via a common bin is $`\gtrsim K_X^2 d`$. This remains true on taking any subset of starts at both ends with its own number of points.

Apply [the rank count](../grid-fibers/graph.md#1-a-graph-bound-at-one-step) as follows. At a fixed pair $`x,y`$ count paths by their distinct triples

```math
m,n\asymp M,\qquad |m x-n y-l|\lesssim M/Z.
```

Rank three gives $`\lesssim M^3/Z=M^2d/N`$, negligible compared with $`d`$ by a power. Rank one gives $`O(M)`$, also negligible. A pair with $`J\gtrsim d`$ paths thus has rank two and its projections on $`m,n`$ have rank two since $`M^2/Z=M d/N`$ tends to zero by a power here. The cited proof gives rational assignments with denominators $`q_x,q_y`$, and offsets $`U_x=\max(1,Z|x-r_x|)`$, $`U_y=\max(1,Z|y-r_y|)`$, satisfying

```math
J\lesssim\frac{M^2}{\max(U_x,U_y)
\operatorname{lcm}(q_x,q_y)}.
```

Consequently $`q_x U_x\lesssim K`$. This assignment is unique under that bound since $`K^2/Z=M^3/(d N)`$ tends to zero by a power.

The two half-sized subset arguments there now show that $`\gtrsim K_X`$ points admit assignments, and on common dyadic bands of denominators and offsets one can keep $`\gtrsim K_X`$ starts with $`\gtrsim K_X d`$ paths each to assigned terminals in the same bands. Indeed any half-sized subset failing either assertion contradicts the path lower bound on that subset. As in that proof the threshold for $`J`$ is chosen a sufficiently small subpower times $`d`$ and may be fixed before the subset choices. The sum over terminals and the divisor bound in the last paragraph there yield

```math
\sum_{q\ {\mathrm{distinct}}}q\max_{x:q_x=q}U_x
  \lesssim M^2/d=K. \tag{1}
```

To recall the calculation, a representative of each retained denominator satisfies
$`q_x U_x\lesssim (K/K_X)\sum_y (q_x,q_y)/q_y`$.
At a fixed $`q_y`$ the sum of $`(q,q_y)/q_y`$ over the same dyadic band of $`q`$ is subpower by summing multiples of divisors of $`q_y`$. The assigned cell portions still have measure $`\gtrsim M/N`$, and (1) persists on extending each assignment throughout its cell.

## 2. The rational bound here

Keep only lifts with removed factor $`g=(a+jq,d)\lesssim1`$ at each assigned fraction $`a/q`$, just as in [Transfer §5](transfer.md#5-rational-arcs), now using $`\int |G|^2\lesssim M/N`$ to bound the discarded magnitude. Fix $`g`$ at subpower cost. On reduced fractions of denominator $`s=(d/g)q`$ use the offset $`t=Nh M(\theta-c/s)`$ and the ranges in (1) enlarged by a common subpower. The integrated absolute value of $`G`$ over these arcs, summed over reduced numerators in $`dt`$, must be $`\gtrsim M^2`$. The total measure in these coordinates is $`\lesssim dK=M^2`$, so the total integral of $`|G|^2`$ must also be $`\gtrsim M^2`$.

On dyadic bands $`q\asymp Q`$, offset bounds $`\asymp U`$, put $`T=Q U`$. The number of $`q`$ is $`\lesssim\min(T,K/T)`$. At each $`s`$ the bound for the integral of $`|G|^2`$ summed over unit numerators is

```math
\lesssim M^2/s + M (d T)^{1/3}.
```

Indeed [Signed §§2–3](../grid-fibers/signed.md#2-the-operator) applies at multiplier length $`M`$ using just the individual estimate (5) there. The spacing needed in that estimate holds since $`s U\lesssim dK=M^2`$ is smaller than $`N`$ by a power. To be explicit, at each $`k=(u,s)`$ and $`e=(m,s/k)`$ form the angular sums in that proof on unit numerators modulo $`s/(k e)`$. The input squared norm including one real derivative, summed over all these numerators, is $`\lesssim k^{-2}`$ by Parseval on disjoint arcs of width $`O(U k/(Nh))`$. The nonprincipal multiplier gives squared cost $`\lesssim k M (sU/(k e))^{1/3} k^{-2}`$, and the Ramanujan mean gives $`\lesssim M^2/s`$. All divisibility restrictions cost subpowers.

The first term totals $`\lesssim M^2/d`$. The second totals

```math
\lesssim M d^{1/3} T^{1/3}\min(T,K/T)
  \le M d^{1/3} K^{2/3}
  = M^2 (M/d)^{1/3}.
```

Both save a power, which contradicts the required lower bound. This proves the lift estimate.

## 3. Consequence for prime sums

Suppose $`H=N^{1/2+o(1)}`$, $`d=H N^{o(1)}`$, $`P=N^{p+o(1)}`$ with $`0<p<10^{-7}`$ and $`\pi\in[P,2P]`$ primes coprime to $`d`$. Use $`F`$ as above but without any unit condition on $`u`$. For $`L=H N^{o(1)}`$ set

```math
B(\theta)=\sum_\pi a_\pi
\sum_{n\ge1}\psi(\pi n/L)\,F(\pi n\theta)
```

with arbitrary $`|a_\pi|\lesssim1`$. Then (1) of [Transfer](transfer.md#1-statement) is impossible. The same holds after reversing the sign in $`F`$. It is enough that every fixed derivative of the smooth compactly supported test in $`(0,\infty)`$ have subpower norm.

First separate the smooth weight into bounded prime weights and a smooth test in $`nP/L`$ by a Fourier series on a fixed rectangle in $`(\pi/P,nP/L)`$, using smooth cutoffs equal to one on the necessary ranges. Each resulting coefficient decays faster than every fixed power of the mode, uniformly after dividing out common subpower derivative bounds. Since each mode before the coefficient has lift-mean square integral $`\lesssim H/N`$ by the divisor bound, the total contribution of modes larger than any sufficiently slowly growing subpower has norm arbitrarily small in subpowers times $`\sqrt{H/N}`$. Thus in a hypothetical (1) one may select a mode with subpower frequency retaining (1). Here one integrates the lift means over the event in (1), uses Cauchy, and applies the square bound again to extract a subset with the same lower bounds up to subpowers.

Split by exact divisors $`g=(u,d)`$ and $`h'=(n,d)`$. These have subpower many choices. The integral of the squared sum in a piece is $`\lesssim H/(N g h')`$, by the divisor bound on products $`\pi n u`$ and the two counts of multiples. Selecting again by the lift means and Cauchy shows we may assume $`g h'\lesssim1`$.

Write $`u=g v`$, $`n=h'm`$, $`D=d/(d,g h')`$ and $`j_0=g h'/(d,g h')`$. Then $`v`$ is coprime to $`d/g`$ by the exact gcd and $`m`$ to $`d/h'`$, so $`v m`$ is coprime to $`D`$. On putting $`x=d\theta`$ the new angle $`g h'\theta`$ is a uniform lift of $`j_0 x\bmod1`$ under $`D`$ by coprimality of $`j_0,D`$. The image of the set of $`x`$ retains at least its original measure under this multiplication. Thus we have (1) of Transfer with $`d,H`$ there replaced by $`D,L/h'`$, at the same $`P`$ and with a subpower change to the band of the inner labels. The extra coprimality restrictions are allowed, and all smooth tests with subpower derivatives can be divided by a common subpower to lie in a bounded family. This follows by taking the maximum through a derivative order increasing sufficiently slowly. Apply that theorem, for example with $`\delta=.05`$. It would give (2) there, impossible by §§1–2. This proves the consequence.
