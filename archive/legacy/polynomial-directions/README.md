# Directions in dense incidences on polynomial-size integer grids

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For $`n`$ integer points with coordinates of size at most $`n^C`$ and $`n`$ lines, a configuration with $`n^{4/3-o(1)}`$ incidences must have almost all its incidences in just $`n^{1/3+o(1)}`$ parallel classes. The exponent is sharp. This conclusion fails for rational points of polynomial height, and for integer points if the box is sufficiently large.

The proof extends [an argument about sparse pair counts](../slope-kakeya/README.md) using nested polynomial partitions and arithmetic on integer points. A sampling argument forces points with many different integer steps onto algebraic curves. The classification of curves with many triple lines then constrains those steps. We make no claim of priority for the incidence problem.

## 1. A concentration theorem

Let $`Y\to\infty`$. Write $`\lesssim`$ for an upper bound up to $`Y^{o(1)}`$ and $`\asymp`$ for this comparison in both directions. Fix $`0<\epsilon<1/4`$ and constants $`C\ge1`$ and $`C_0\ge 1`$. Suppose

```math
Y^\epsilon\le r\le Y^C,
  \qquad N_0=Y r^2,\qquad M_0=Y^2r.
```

Let $`\mathcal P`$ consist of $`\lesssim N_0`$ integer points in $`[-Y^{C_0},Y^{C_0}]^2`$, and let $`\mathcal L`$ consist of $`\lesssim M_0`$ distinct real lines. For a line $`\ell`$ denote by $`m(\ell)`$ the number of lines in $`\mathcal L`$ with the same direction, including $`\ell`$.

**Theorem.** For each fixed $`\tau>0`$, the incidences on lines with

```math
m(\ell)\le M_0/Y^{1+\tau}
```

number at most $`Y^2r^2 Y^{-c}`$, for some $`c=c(\epsilon,\tau,C,C_0)>0`$ and all sufficiently large $`Y`$. In particular if the incidence count is at least $`Y^{2-o(1)}r^2`$, all but a vanishing proportion of the incidences use at most $`Y^{1+o(1)}`$ directions.

The scale $`Y^2 r^2=(N_0 M_0)^{2/3}`$ is the nonlinear term of the [point-line bound](../slope-shift/higher.md#5-reduction-to-lines-in-a-plane). Both linear terms have fixed power savings here. We give three consequences.

* For equally many points and lines, write $`Y=r=n^{1/3}`$. In any square of side at most $`n^{O(1)}`$, after an integer translation if necessary, $`n^{4/3-o(1)}`$ incidences require concentration on at most $`n^{1/3+o(1)}`$ directions.
* Suppose the lines have primitive integer directions of lengths $`\asymp J`$ and at most $`\lesssim M_0/J^2`$ lines per direction. Then $`Y^{2-o(1)}r^2`$ incidences require $`J=Y^{1/2+o(1)}`$. The theorem gives the upper exponent. The lower one follows from counting all $`O(J^2Y^{o(1)})`$ possible primitive directions at each point.
* Both exponents are attained if the box accommodates the following example. Use integer points in a square of side $`10r\sqrt Y`$ and directions $`(a,b)`$ with $`1\le a,b\le\sqrt Y`$, $`(a,b)=1`$ and $`\max(a,b)\ge\sqrt Y/4`$. There are $`\gg Y`$ directions, since even the union bound on common divisors removes at most $`Y\sum_{d\ge2}d^{-2}\le 3Y/4`$ before the size cut. For each direction take every line through the grid. The intercept $`\det((a,b),p)`$ has $`O(Yr)`$ possibilities, and every point contributes once for each direction.

For the role of the coordinate bound see [the larger-grid examples](examples.md).

## 2. Proof

If the power bound failed, we could take a sequence with at least $`\gtrsim Y^2r^2`$ marked incidences and with the line cap of the theorem. Indeed to obtain a uniform exponent from the absence of such sequences, let the error in the exponent and all subpower allowances tend to zero together. We may decrease $`\tau`$ to have $`0<\tau<\epsilon`$.

Discard lines with fewer than a sufficiently small subpower fraction of $`r`$ marked points. On each remaining line choose one of the two signs for its primitive integer direction $`j`$, consistently across parallel lines. Group by dyadic length and retain one band $`|j|\asymp J`$ with $`\gtrsim Y^2 r^2`$ marked incidences. The points on a line have spacing at least $`|j|`$, and the direction count at a point is at most $`O(J^2Y^{o(1)})`$. Thus

```math
Y^{1/2}\lesssim J\lesssim Y^{C_0}/r.
```

In fact the direction cap and the point-line bound force $`J^2\gtrsim Y^{1+\tau}`$. We use only the first displayed inequalities.

The [polynomial partition and linking argument](angular.md), using [interpolation](interpolate.md), [integer steps](steps.md) and [scalar recovery](meso.md), supplies $`\asymp r^2`$ disjoint sets of first points $`A_i`$, together with sets of second points $`B_i`$ and one fixed positive step $`t`$. Each satisfies

```math
|A_i|,|B_i|\asymp Y,\qquad
|A_i-A_i|,\ |B_i-B_i|,\ |A_i-B_i|\lesssim Y.
```

At each index we retain $`\gtrsim Y^2`$ marked incidences at points $`x\in A_i`$, with $`x+tj\in B_i`$ in their primitive directions. Every retained incidence has $`\gtrsim r`$ partners on its line at other indices $`i'`$ satisfying $`|A_i-A_{i'}|\lesssim Y`$. Each retained line has $`\lesssim r`$ retained incidences.

Now use the [global argument](../slope-kakeya/global.md) with $`X^2=Y`$. We record the changes to its numerical comparisons. Joining the indicated indices and starting from one index, let $`m_a`$ be the number reachable in at most $`a`$ steps. The reached incidences use $`\gtrsim Y^2m_a/r`$ lines, each with $`\gtrsim r`$ incidences among the next $`m_{a+1}`$ indices. The point-line bound gives

```math
m_{a+1}\gtrsim\min(Y m_a, r\sqrt{m_a}).
```

Writing $`F_a=r^2/m_a`$ gives $`F_{a+1}\lesssim\max(F_a/Y,\sqrt{F_a})`$. Since $`F_0\le Y^{2C}`$, the upper exponent of $`F_a`$ decreases by at least one each step while it exceeds two, then halves at each step. Thus for some fixed $`a`$ we reach at least $`\gtrsim Y^2 r^2 Y^{-\eta}`$ incidences, with $`\eta=\min(\tau/4,\epsilon/2)`$.

Using only a fixed number of steps, [the partition by translates](../slope-kakeya/global.md#3-a-common-partition-of-directions) still applies. It partitions the reached directions into cells of $`\lesssim Y`$ directions each, with each reached index using $`\lesssim1`$ cells. For each cell take the lines of those directions and the first points of all its participating indices. Their counts $`l_c,n_c`$ satisfy

```math
\max_c l_c\lesssim M_0 Y^{-\tau},\qquad
\sum_c l_c\lesssim M_0,\qquad \sum_c n_c\lesssim N_0.
```

Sum the point-line bound in these cells. The nonlinear terms total at most

```math
O\left(\left(\sum_c n_c\right)^{2/3}
  \left(\sum_c l_c^2\right)^{1/3}\right)
  \lesssim Y^2 r^2 Y^{-\tau/3}.
```

The linear terms are $`\lesssim Y^2r^2 Y^{-\epsilon}`$. This contradiction proves the theorem. For the concentration assertion take $`\tau\downarrow0`$ sufficiently slowly. There are at most $`\lesssim Y^{1+\tau}`$ directions above the corresponding line threshold.

## 3. Integer slopes and intercepts

Suppose in addition that the lines have equations $`y=ax+b`$ with $`a,b`$ integers of size $`Y^{O(1)}`$. If there are at least $`Y^{2-o(1)}r^2`$ incidences, then all but a vanishing fraction of them lie in a union of $`Y^{o(1)}`$ complete incidence constructions. Each construction has its own integer change of coordinates. In its coordinates the points are

```math
(u,z)\in X\times(Q+Q)
```

and the lines are $`z=v u+w`$ with $`(v,w)\in A\times Q`$. Here $`X,A,Q`$ are sets of integers of respective sizes $`\asymp r,\asymp Y,\asymp Yr`$ and have doubling constants $`Y^{o(1)}`$. They satisfy $`XA\subseteq Q`$, so every line meets the point set at every abscissa in $`X`$. The constructions can include additional points and lines. The [proof](grid.md) applies the direction theorem also to the dual configuration, uses the divisor bound to control the differences of the factors, then recovers the whole product set from walks of length three.

## 4. Finite checks

Run with assertions enabled on Python 3.9 or later.

```sh
python3 -IB check_steps.py
python3 -IB check_meso.py
python3 -IB check_grid.py
```

* [Sampling and links](check_steps.py) checks 24,552 divisibilities on quadratic interpolation examples, including 2,206 forced zeros. It also checks 544,644 tests of the nonparallel-line identity, 15,455 projected interval links, 235,200 pairs of triangle determinants and 60,709 incidences in each of two projective examples.
* [Additional points](check_meso.py) checks 13,750 ordered pairs on nonlinear curves, 201,552 edges from lines, 384 bounds for rare labels, 72,000 exponent tests and 1,008 injective rational dilations.
* [Product completion](check_grid.py) checks 63,896 choices of marked witnesses and 57,078 walks in 1,604 graphs, including recovery of products for 5,112 missing edges.

These illustrate finite steps. The asymptotic argument and its use of the cited incidence theorems are separate.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
