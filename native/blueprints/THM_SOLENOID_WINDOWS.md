# THM_SOLENOID_WINDOWS

[THM_SOLENOID_WINDOWS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_SOLENOID_WINDOW, THM_SOLENOID_REALIZATION].** A window consists of $`M\in\mathbb N`$ and finite unions $`I_i`$ of bounded intervals with rational endpoints in $`(0,\infty)`$, for $`i\bmod M`$, allowing left endpoint zero. Require a common $`(0,\delta)`$ with $`\delta>0`$ inside every $`I_i`$, and $`\sigma=M^{-1}\sum_i |I_i|\le1`$. On the ordinary frame retain the integral columns $`v`$ with $`X_v\in I_{J_v\bmod M}`$ and $`|Y_v|<r`$. As in [Realization](THM_SOLENOID_REALIZATION.md), set $`p(r)`$ equal to the miss probability, $`\kappa`$ to half the mean number of retained rational lines at $`r=1`$.
2. **Step 2 [uses 1]. Theorem.** Every table vector $`(\sigma,\kappa,p(\cdot))`$ in Realization Step 3 is approximable by these windows, in both numbers and locally uniformly in the positive radius. Every window itself gives a table vector. Thus the right side of Realization (3) is unchanged on replacing the table infimum by

```math
\inf_{\text{sequences of windows with }p(1)\to0}
  \liminf\big(\lambda\sigma+(1-\lambda)\kappa\big).\tag{1}
```

The forward approximation needs no bound on rational denominators or on speed heights. Windows use just intervals and a finite residue list. Steps 10–14 give a rational polygon test for them, without any nilmanifold data.
3. **Step 3 [uses 1,2].** First allow a Boolean function $`f`$ on the positive horizontal adèles, supported where $`b=\operatorname{den}(J)\le D`$ and $`bx\le D`$. Its table tests $`B_{l,b}`$ at $`(x,J,Z)`$ are $`f(lx/b,lJ/b)`$ if $`(lJ,b)=1`$, zero otherwise. There is no coefficient dependence. Allow mass above one temporarily. By Realization Step 2 its expectation of raw gate hits is $`2r\int f`$. For support on integral $`J`$ only, a rational column with $`J`$ and $`W`$ integral is integral by unimodularity. Thus windows already give tables, apart from the harmless freedom in endpoints.
4. **Step 4 [uses 3].** Fix a table and finitely many radii including one. Truncate to $`b\le D,\ lX_v\le D`$ as in Realization Step 5, paying its integrated tail. Truncate observations at $`l\le A`$ in both the model and the Boolean approximants below. Uniformly this costs $`O_{r,D}(1/A)`$ in mean raw hits, since primitive columns for each $`(l,b)`$ are integral columns in a rectangle of area $`2rbD/l^2`$, of expected count at most that area by the one-column formula. Write $`d(J)=\prod_{p\le A}p^{\nu_p(J)}`$ on $`K`$, possibly infinite. Omit primitive $`v`$ with $`d(J_v)>P`$. The expected count in the box $`0<X_v\le D,\ |Y_v|\le rD`$ is at most

```math
2r D^2\sum_{\substack{d>P\\p\mid d\Rightarrow p\le A}}1/d
```

by the same one-column formula with residues. It tends to zero at fixed $`A`$. After this omission restrict to finitely many compact frame charts losing arbitrarily little raw mean, by integrability of that box count. All surviving columns lie among finitely many integer vectors in each chart. Use the same charts for all radii, with boundary-null cuts. Every error measured by omitted raw mean also bounds errors in miss and expected line count.
5. **Step 5 [uses 4, INPUT_NIL_COEFFICIENTS].** For a finite coefficient stage as in Realization Step 6 define on real $`x>0`$

```math
Z_L(x)=\left[w\mapsto\exp\left(\sum_i\theta_i (Lxw)^{d_i}Y_i\right)\right].
```

In an ordinary frame write $`R`$ for its real horizontal row. As integers $`L\to\infty`$ the two-variable coefficient point defined by the same formula replacing $`xw`$ by $`R u`$, $`u\in\mathbb R^2`$, converges jointly with the ordinary data to independent coefficient Haar on each compact chart. This holds at every fixed lattice level. Indeed at fixed $`L`$ approximate any continuous compact chart test of the joint data by using instead the finite integer grid of Realization Step 6 with $`N`$ sufficiently large, by ordinary unmarked convergence and continuity in the chart. Take $`N=N(L)`$ so large the error tends to zero and $`L/N\to0`$. Now use that step's coefficient law with scalar polynomials $`\theta_i(L/N)^{d_i}j^{d_i}`$. Each nonzero fixed integral combination in degree $`h`$ has coefficient $`c(L/N)^h`$ with $`c\ne0`$. Its distance from the integers times $`N^h`$ tends to infinity, as required.
6. **Step 6 [uses 5].** Add one real scalar direction in a separate additive group of degree $`h`$ at least the maximum number of retained primitive columns in a chart, choosing its coefficient $`\theta`$ to preserve rational independence with the old list and one. Take levels sufficiently divisible that evaluation at $`v/d`$ for each $`1\le d\le P`$ is well-defined to the original one-variable level, clearing powers of denominators. The extra coordinate is read modulo one. In the limit, for any fixed list of retained columns and any such $`d_v`$, the extra values at $`v/d_v`$ are independent uniform circles, also independent of the old data. Indeed, the degree-$`h`$ homogeneous evaluation rows at these distinct projective points have full row rank. To separate one point take a product of linear forms vanishing at the others and nonzero there, extending the degree by any form nonzero there. Thus evaluation maps the coefficient torus onto the product torus. The asserted law holds also conditional on all ordinary data since the choice of rows then is fixed.
7. **Step 7 [uses 4–6].** Approximate the original table on $`l\le AP,\ b\le D,\ x\le D`$ by a continuous finite-stage probability vector $`Q`$ to integrated error $`\eta`$ as in Realization Step 8. In Steps 5–6 use this stage. For the Boolean approximant, given $`(x,J)`$ on the support box of Step 3, set $`u=bx,\ I=bJ,\ e=d(I)`$. If $`e>AP`$ return zero. Otherwise choose an array with probabilities

```math
Q_{(u/e,I/e,Z_L(u/e))}
```

by cutting $`[0,1)`$ in a fixed order into intervals of these lengths, using the deterministic seed $`\{\theta(Lu/e)^h\}`$. Return its bit $`(e,b)`$. This is a Borel function. At a retained primitive $`v`$, every test $`(l,b)`$ uses $`e=l d_v`$ with $`d_v=d(J_v)`$, since $`b\mid W_v`$, $`(l,b)=1`$ and $`l\le A`$. Thus all bits on this line use the same array, evaluated at the same rough index $`(X_v/d_v,J_v/d_v)`$.
8. **Step 8 [uses 6,7].** In the limit of those tests the arrays are independent given the frame and old refined coefficient point, by Step 6. Threshold equalities have zero probability and all divisibility cutoffs are clopen, so weak convergence applies to the bounded finite tests. Replace each projected law by $`Q`$ at the original $`(X_v,J_v,R_v z)`$ reading bits $`(l,b)`$, where $`z`$ denotes projection to the old level. This costs $`O_{r,D,A}(P\eta)`$ in expected objectives. Indeed for fixed $`d_v=d`$ the rough coefficient at $`v/d`$ has one-variable Haar law, since multiplication by $`d`$ projects it to $`R_v z`$ and restriction at $`v/d`$ is a surjective map of the refined quotient onto the old one by polynomial substitution. For each column use the discrepancy of Realization Step 9 integrated against that Haar law. Sum over integral columns with $`d(J_v)=d`$ by the one-column formula and change $`(X_v,J_v)`$ to its rough pair, of modulus one on the image. Each $`d`$ then costs at most $`2\eta`$ before the bounded vertical and bit-count factors. Finally replace $`Q`$ by the true table as in Realization Step 11. This proves approximation of raw means, hence of mass, as well as miss and effective counts.
9. **Step 9 [uses 3,8].** Approximate each resulting Borel predicate in horizontal Haar $`L^1`$ by a finite union of rational interval and residue boxes on the same support. The raw mean error is at most $`2r`$ times this distance. Multiply both horizontal coordinates by $`G=\operatorname{lcm}(1,\ldots,D)`$ to put the support in integral residues. All objectives are unchanged: at finite $`N`$ the list selecting $`m`$ at $`(m/(NG),m/G)`$ before rescaling equals that selecting at $`(m/N,m)`$ after it. Their limits agree by ordinary frame convergence with fixed levels, box boundary nullity and the integrability bound of Realization Step 10, with no size hypothesis needed for these bounded boxes. Add a tiny rational common initial interval and if necessary trim mass above one from outside that interval by cutting at rational endpoints. This changes the raw mean arbitrarily little. The finite-radius approximation gives local uniformity by the $`2`$-Lipschitz bounds. Formula (1) follows by diagonalizing, using the converse of Realization for each window to bound (1) from below by the unrestricted infimum.
10. **Step 10 [uses 1]. Polygon formula.** Fix a window and rational $`r>0`$. Choose rational $`C`$ bounding its support, $`L>4(C+1/r)`$ and a common initial interval $`(0,\delta)`$ with rational $`0<\delta<\min(C,1/(3r))`$. Draw $`(X,Y)`$ on

```math
0<X,Y\le L,\qquad X+Y>L,\qquad \frac{dX\,dY}{\zeta(2)XY}.
```

Independently take $`(i,j)`$ uniform modulo $`M`$ with $`(i,j,M)=1`$. For each $`(m,n)\in\mathbb Z^2`$ with $`x=mX+nY\in I_{mi+nj\bmod M}`$ mark the following interval in $`u`$, clipped to $`[0,1]`$:

```math
\left(\frac{nY-rXY}{x},\frac{nY+rXY}{x}\right).\tag{2}
```

Then $`p(r)`$ is the mean length left over in $`[0,1]`$. The expected line count is the mean of the sum of union lengths taken separately for each positive projective direction $`(m:n)`$, so the latter at $`r=1`$ gives $`2\kappa`$.
11. **Step 11 [uses 10].** On the finite grid of Step 9 partition time by consecutive Farey fractions $`a/q<a'/q'`$ of order $`\lfloor LN\rfloor`$. They satisfy $`qa'-q'a=1`$ and their denominator pairs run once through coprime pairs in the scaled triangle. Indeed a coprime pair has a unique such pair of fractions in $`[0,1]`$ and any fraction between requires denominator at least $`q+q'`$. Conversely the largest allowed $`q'`$ with $`a q'\equiv-1\bmod q`$ gives this next fraction. Time in a gap is $`a/q+u/(qq')`$ for uniform $`u`$. The two basis vectors have scaled positions $`(X,u/Y)`$ and $`(Y,-(1-u)/X)`$ for $`X=q/N,Y=q'/N`$. Hence $`(m,n)`$ gives exactly (2). Weight by $`1/(qq')`$ and record the denominators modulo $`M`$. On compact subsets the joint limiting law is that of Step 10 by Riemann sums with primitivity at fixed primes and the tail bound of Solenoid Sections Step 10. The full triangle has probability one by $`\int_0^1-\log(1-t)\,dt/t=\zeta(2)`$.
12. **Step 12 [uses 10,11].** Put $`y=mu/Y-n(1-u)/X`$. For hits one has

```math
m=x(1-u)/X+Yy,\qquad n=xu/Y-Xy,\qquad |y|<r.
```

When $`X<\delta`$, $`|n|\le C/Y+rX<1`$, hence $`n=0`$ and $`m=1`$ already hits for all $`u`$. Likewise for $`Y<\delta`$. The same argument allows any $`L>C`$ with $`0<\delta<L/2`$, $`C/(L-\delta)+r\delta<1`$ and $`r(L-\delta)>1`$. Thus on the cusp the miss is zero and the line count one even on the finite grid. Elsewhere $`|m|,|n|\le C/\delta+rL`$. These bounds justify passage of the finite tests to the limiting law since all membership and gate boundaries are null, with bounded line count after grouping.
13. **Step 13 [uses 10,12].** On the remaining compact region cut by the interval endpoints for each $`x`$, including zero. Compare endpoints of signs $`e,e'\in\{-1,1\}`$ of two active candidates by the sign of

```math
nm'-n'm+r(e x'-e'x),
```

obtained after clearing positive denominators and dividing by $`XY`$. Comparisons with zero and one use $`n+erX`$ and $`erY-m`$. Thus finitely many rational lines suffice to fix all orders, with identities allowed. Each open polygon of the arrangement has a fixed expression for the lengths by endpoint differences. In particular $`p(r)=0`$ is decidable **exactly** by testing for a positive uncovered gap at one rational interior point of every two-dimensional cell.
14. **Step 14 [uses 13].** The means themselves admit certified rational bounds of arbitrary precision. For the line count integrate its difference from one to remove the cusp. On compact polygons the densities before the $`\zeta(2)`$ normalization are bounded in absolute value by $`(1+\#\text{candidates})/\delta^2`$. Cut away $`0<x<\epsilon`$ at each active candidate with this explicit error times the exact discarded area, tending to zero. On each remaining polygon all affine denominators are bounded below. For $`0<a\le u\le b`$ with rational bounds use

```math
\frac1u=\frac1b\sum_{j=0}^{k-1}(1-u/b)^j+E,\qquad
0\le E\le (1-a/b)^k/a
```

for the reciprocal factors. Integrate the resulting polynomials exactly by rational triangulation and simplex monomial moments $`i!j!/(i+j+2)!`$ on the unit triangle. The errors vanish uniformly and $`\zeta(2)`$ has the usual rational sum and integral tail bounds. No unmeasured part of a cell is counted at a sample value.
