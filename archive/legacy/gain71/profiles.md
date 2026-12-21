# Verification of the profile bounds

[Main results and proof index](README.md)

We prove (7) in the [main argument](README.md), uniformly on the positive quadrant with the primitive fractions in (2). The finite part uses [the profile table](fixed.txt) and [one C++17 program](check_profiles.cpp). It uses integer arithmetic, signed ceilings and assertions. For example the replay commands with GCC are

```sh
g++ -std=c++17 -O3 -ftrapv check_profiles.cpp -o profiles
./profiles < fixed.txt
```

The checker verifies the bin counts, all mass constraints, costs and the upper bound $`.24968`$ in (5). All values in the table after the first two lines have denominator $`B=10^7`$.

## 1. Variables

Take $`x\le y`$ by exchanging the two orientations if necessary, and put $`s=x/y`$, $`t=2/y`$. Use $`(p,q)=(s,1)`$ for the first orientation, $`(1,s)`$ for the reverse. For the displacement $`m\ge1`$ write $`v=mt`$. Define

```math
\begin{aligned}
  P_h(s,v)={}&
    \sum_{j=1}^2\left[
    q F_{h,j}\left(\frac{v+p}{q}\right)
    -q F_{h,j}\left(\frac{v-p}{q}\right)
    +\frac{b_j}{j}\min(0,v-p-q)\right]_+\\
  &+\sum_\lambda \frac{q}{\lambda}\left[
    \widetilde I_{h,\lambda}\left(\frac{v+\lambda p}{q}\right)
    -\widetilde I_{h,\lambda}\left(\frac{v-\lambda p}{q}\right)\right],
    \qquad \widetilde I(a)=I(a)-I(-a).
\end{aligned}
```

Thus $`K`$ is $`t/(4s)`$ times the sum over the two orientations and all $`m\ge1`$ of the selected $`P_h`$. For regular primaries take the weighted combination of the two possible rows, giving the odd row weight $`\chi_m`$. This follows directly from (1) and (4), using $`pq=s`$. The functions vanish for $`v\ge5`$ and extend continuously to zero at $`s=0`$. The only break lines needed to make each $`P_h`$ convex on every cell are $`v=p+q`$, the lines $`v\pm p=a q`$ for all endpoints $`a`$ of bins in the first sum, and $`v\pm\lambda p=\pm a q`$ for endpoints of nonzero bins in the second sum. Indeed the positive parts preserve convexity. The function `lines` includes these as $`240v=A+C s`$ with integer coefficients, discarding lines outside $`v>0`$, $`0\le s\le1`$.

The regular modes are as follows, with $`k`$ denoting the partner numerator.

* Mode zero uses rows $`0,1`$ when the primary numerator $`u`$ is odd. The factor at 2 in (2) is one.
* Mode one uses rows $`2,3`$ when $`\nu_2(u)>\nu_2(k)`$. The factor is $`\mathbf1_{2\nmid m}`$.
* Mode two uses rows $`2,3`$ when $`0<\nu_2(u)\le\nu_2(k)`$. The factor is $`1/2`$.

In each case the remaining multiplier in (2) is a constant $`\xi\in[0,1]`$ times the indicator that $`m`$ avoids all odd primes dividing $`u/g_0`$. For two regular primaries the sets to avoid are disjoint. When checking the base bounds take $`\xi=1`$ on each side. For unrestricted bounds we may maximize separately over $`\xi=0,1`$ on each side by linearity.

## 2. The compact check

Suppose $`t\ge1/2048`$. Only $`t\le5`$ and $`m\le10240`$ matter. For each orientation, mode and choice of avoided primes among 3 and 5, group the indices $`m`$ by their remaining part $`d`$ after all factors 2, 3 and 5 are removed. The other avoidance conditions hold for $`d=1`$. For each other $`d`$ maximize over keeping or rejecting the entire group for the primitive-row selection, with the stated conditions at 2, 3 and 5 still imposed. The resulting upper bound is an increasing function of each input $`P_h`$ since all selections are nonnegative linear combinations.

`Side::build` constructs these maxima, with a common factor of two to avoid half-integers. `Values::compute` takes the sum over orientations and the following six maxima, with the corresponding target bounds for $`K`$.

| Case | Bound |
| --- | ---: |
| Both odd, base | $`.8100`$ |
| Exactly one even, base | $`.8100`$ |
| Both even, base | $`.9003`$ |
| Two regular, unrestricted | $`1.0008`$ |
| One exceptional | $`.6981`$ |
| Both exceptional | $`.3493`$ |

For two regular primaries the six possible mode pairs are $`(0,0),(1,0),(0,1),(1,2),(2,1),(2,2)`$. In the three base cases the avoided subsets at 3 and 5 are required to be disjoint. Otherwise one may maximize each orientation independently, allowing any regular mode against an exceptional partner. The interpolated application is in the main argument.

The rectangle check `rec` bisects intervals adaptively. The initial boxes have $`0\le s\le1`$, and $`t`$ in $`[1,5]`$ then $`[2^{-j},2^{1-j}]`$ for $`1\le j\le11`$. Endpoint units are $`1/(40\cdot 2^{19})`$. On a box with $`s\in[r,R]`$, $`v\in[v_0,V]`$, the code uses the following upper bounds on $`P_h/s`$.

* For $`(p,q)=(s,1)`$, each cumulative difference divided by its radius $`a s`$ is at most twice the largest density met by the moving interval, where $`a=1`$ or $`\lambda`$. One may also enlarge the interval to $`[v_0-aR,V+aR]`$ and divide by $`a r`$ if $`r>0`$. Reflected negative bins lie within the positive range used for the maximum, since $`v_0\ge0`$. For the $`F`$ terms the interval never goes below $`-1`$, so the odd extension can also be used.
* For $`(p,q)=(1,s)`$, the factor $`q/s`$ cancels. Bound the upper cumulative at the largest possible argument and the lower at the smallest, using monotonicity. For $`F`$ the lower term is also nonnegative. At $`r=0`$ use the full mass to bound absolute values where an infinite argument can occur.
* In either orientation the signed correction before taking positive part is proportional to $`\min(0,(v-1-s)/s)`$. Maximize at $`v=V`$ and $`s=R`$ if $`V<1`$, otherwise at $`s=r`$ with upper bound zero if $`V\ge1+r`$.

`Row::cost` rounds upwards in units of $`1/B`$. Multiply the doubled maxima by the upper endpoint of $`t`$ divided by eight. If all six bounds follow the box is finished.

On small unresolved rectangles `poly` takes the full arrangement of the lines of §1 for the relevant $`m`$, with the box sides. Along each nonvertical line in the $`(t,s)`$ plane it sorts intersections by $`t`$, retaining those in the closed box. This suffices because for fixed $`t`$, the undoubled sum before the external factor $`t/(4s)`$ is convex on the segment between consecutive cuts in $`s`$. The desired inequality after clearing $`s`$ therefore follows from the endpoints on the nonvertical lines, including the horizontal box sides. At $`s=0`$ use the continuous extension.

On each resulting line segment in $`(t,s)`$ the doubled sum $`Z`$ before the factor $`t/(8s)`$ is convex. `Row::vertex` computes upper bounds for $`P_h`$ at rational points $`(t,s)=(t'/H,s'/H)`$ in units $`1/(BH)`$, by homogeneous evaluation of the linear pieces. Check $`t Z\le 8s b`$ for each target $`b`$ at the endpoints of every segment. The chord from their upper estimates $`Z_1,Z_2`$ suffices if

```math
t_1 Z_2+t_2 Z_1\le8b(s_1+s_2)
```

as seen by quadratic expansion. If this fails, subdivide by the interior point obtained by adding the two homogeneous coordinate vectors and recurse. All checks pass, with $`78132`$ rectangles requiring the arrangement, $`490368`$ point evaluations and $`268083`$ segment tests including subdivisions.

## 3. Continuous bounds for the tails

For $`y\ge4096`$ we will replace the sum by integrals at fixed $`s>0`$. All integrals are over $`v\ge0`$. For each orientation abbreviate

```math
U=P_0/s,\quad V=P_1/s,\quad U_e=P_2/s,\quad V_e=P_3/s,\quad I=P_4/s.
```

Write $`D^-(f)`$ for the total downward variation of $`f`$. The five functions have respective bounds

```math
(9,9,8,11,1) \quad\text{on }D^-\text{ for }p=s,
  \qquad 5/4\quad\text{for each when }p=1.
```

To see this, adding a nondecreasing term and taking positive part cannot increase downward variation. For $`p=1`$ bound by total increases of the subtracted cumulatives, at most $`\sum_j F_{h,j}(3)+2\sum_\lambda I_{h,\lambda}(2)/\lambda`$. For $`p=s`$ each cumulative difference divided by its radius averages a step density over a sliding interval, with normalization by radius. Bound downward variation by twice the downward variation of that step density on the positive axis, including its drop to zero. This follows for ordinary densities by integration of translates. For reflected densities decompose on the positive axis into a nonnegative combination of interval indicators, with total weight the downward variation, by retaining the components of each superlevel set.

For one interval $`[a,b]`$ and its reflection the sliding average on $`v\ge0`$ is unimodal with maximum at most two. Indeed for radius $`R`$ its derivative has the sign of $`\mathbf1_{[a,b]}(v+R)-\mathbf1_{[a,b]}(|v-R|)`$. While $`v+R<a`$ both terms vanish. Then the sign is nonnegative until $`v+R>b`$, after which it is nonpositive. The program verifies the resulting sums in `variation`.

Write $`S_t f=t\sum_{m\ge1} f(mt)`$. For any nonnegative piecewise linear compactly supported $`f`$ the right sum is at most $`\int f+tD^-(f)`$ since positive variation is at most downward variation. Its restrictions to even and odd $`m`$ each have upper bound $`\frac12\int f+tD^-(f)`$, by the same argument for even $`m`$, and by the midpoint estimate for odd $`m`$. The latter has absolute error at most $`t\,\mathrm{TV}(f)/2`$ by integrating on both sides of the midpoints. In particular the exceptional cost before the common factor $`1/4`$ has continuous estimate $`\int I`$ with additive error $`tD^-(I)`$. Both even-primary modes have continuous estimate

```math
\frac12\int(U_e+\max(U_e,V_e))
```

with error at most $`t(2D^-(U_e)+D^-(V_e))`$. Indeed in mode one use $`U_e`$ on even indices and the maximum on odd indices. In mode two use the half-sum everywhere.

For odd primaries write $`M=\max(U,V)`$. Group indices into disjoint sets $`kA`$ with eligible bases $`k`$ of density $`\delta`$, using one of the following choices.

1. For $`y\ge4096`$, take $`A=\{1,2,4,8\}`$ and odd $`k`$, so $`\delta=1/2`$.
2. For $`y\ge10^{10}`$, take $`A=\{2^a3^b\le512:a,b\ge0\}`$ and $`(k,6)=1`$, so $`\delta=1/3`$.

Put $`W_a=V`$ unless 3 is to be avoided and $`3\mid a`$, in which case put $`W_a=U`$. Define

```math
L(v)=\max\left\{\sum_{a\in A}U(av),\sum_{a\in A} W_a(av)\right\},
  \qquad D(v)=\sum_{a\in A} M(av)-L(v).
```

On each set $`kA`$ the weighted selection is bounded above by $`L(kt)`$, since all other odd-prime tests are constant on the set and $`0\le\xi\le1`$ is fixed. The condition at 3 uses one fixed choice for the entire sum.

The odd-primary sum before the common factor $`1/4`$ is thus at most $`S_t M-t\sum_{k\text{ eligible}}D(kt)`$. Its continuous estimate is

```math
\left(1-\delta\sum_{a\in A}1/a\right)\int M+\delta\int L.
```

We have $`\mathrm{TV}(D)\le2|A|(D^-(U)+D^-(V))`$, since $`D`$ is the minimum of two sums of positive parts of signed differences and each derivative is bounded in absolute value by $`\sum_a a |(U-V)'(av)|`$. For the first choice use the midpoint bound for the subtracted sum. For the second use error at most $`2t\,\mathrm{TV}(D)`$ by taking two samples in each block of length $`6t`$. The total errors for one odd orientation are at most $`t(D^-(U)+D^-(V))`$ times $`1+|A|`$ or $`1+4|A|`$, respectively.

Adding the two orientations, including any mixed cases, and dividing by four, the combined errors are at most

```math
103/8192\quad\text{for choice one},\qquad
3400/(2\cdot 10^{10})\quad\text{for choice two}.
```

These use $`t/4=1/(2y)`$, $`(9+9+5/4+5/4)5<103`$ and $`|A|\le40`$ in the second case. Each even or exceptional error bound has no larger coefficient.

## 4. Continuum calculation

Use $`G=640`$ and $`s_i=i^2/G^2`$, $`0\le i\le G`$. For each positive mesh point compute the integrals in §3, with factor $`1/4`$, by upper trapezoids. The list of knots in $`v`$ includes 0 and 5, multiples of $`1/8`$ and all positive breakpoints in §1 below 5. They are integral in units of $`1/(240G^2)`$. Each row and each maximum is convex between these knots, hence bounded above by the chord of the endpoint estimates. For $`\int L`$, refine the list by taking all knots divided by each $`a\in A`$. At those new cuts, bound the individual terms using chords of the original estimates. Take the maximum of the two sums and integrate by upper trapezoids in the refined list. Terms beyond the support are zero. Use the larger of the integral estimates from the two possible choices of the prime 3 condition. Both coefficients in the continuous estimate are nonnegative.

The functions `Frame::single` and `Frame::grouped` do this, rounding upper estimates of $`P_h/(4s)`$, chords and areas upwards in units of $`10^{-10}`$. For the grouped calculation all $`a`$ divide $`512\cdot243`$. The mesh maxima for both orientations combined, in these units, are

| Primary types | First choice | Second choice |
| --- | ---: | ---: |
| Odd, odd | 7951098366 | 7779965738 |
| Odd, even | 7784547599 | 7705512216 |
| Even, even | 7604283646 | 7604283646 |
| Regular, exceptional | 5438336655 | |
| Both exceptional | 2372518528 | |

To extend between mesh points, first multiply the continuous objectives by $`4s`$ to recover the scaling of the raw functions $`P_h`$. On the first interval the endpoint at $`s=0`$ then contributes zero. Each raw term before positive part is affine plus a finite sum of signed hinges

```math
c (v-A-C s)_+.
```

This follows by expressing the cumulative functions in terms of their slope changes. For $`s=(1-u)s_i+u s_{i+1}`$, positive hinges are bounded by interpolation. For a negative hinge the excess over interpolation is nonnegative and has integral over $`v\ge0`$ at most

```math
\frac{|c| C^2}{2}(s_{i+1}-s_i)^2 u(1-u)
```

by the triangular area on the whole line. Adding these errors gives an upper bound through positive parts and maxima by convexity and monotonicity. For the grouped objectives the bound is unchanged because the errors at $`av`$ integrate with the factor $`1/a`$, and the two weighted terms have total coefficient $`1-\delta\sum_a1/a+\delta\sum_a1/a=1`$.

We may bound the aggregate $`\sum_{c<0}|c| C^2`$ over all rows and both orientations by 700. Indeed each density jump in an $`F`$ term occurs with opposite signs at the two shifts, with absolute slope $`|C|=1`$ or $`a`$ for endpoint $`a`$. The combined cost is at most $`1+3^2=10`$ times the jump magnitude. In an $`I`$ term both reflections occur and the divided factor $`1/\lambda`$ applies, so the cost per positive-axis jump magnitude is at most $`2(\lambda+4/\lambda)\le17`$. The total absolute jumps of the positive-axis densities equal twice their downward variation, bounded by $`9+9+8+11+1=38`$ in total by `variation`. The corrections $`\min(0,v-p-q)`$ cost at most ten more.

Finally divide by $`4s`$ and use

```math
(s_{i+1}-s_i)^2u(1-u)/s
  \le(\sqrt{s_{i+1}}-\sqrt{s_i})^2=1/G^2,
```

which follows by expanding a square. Thus after restoring the scale, the mesh maxima need only the extra allowance $`700/(8G^2)`$. The program adds this and the errors from §3, rounding all upwards. For example, the far odd-odd bound in the stated units is

```math
7779965738+2136231+1700=7782103669 < 7785000000.
```

The comparisons in `tail` give all the remaining bounds in (7).
