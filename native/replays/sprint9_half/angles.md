# 7. Changing the angle and crossing a cell boundary

1. Use [Tail](tail.md) throughout. For almost every label datum $`b,U,J`$ of positive density there is **no** $`r\ne0,\ (r,b)=1`$ such that

```math
(r\pm b/2)/U\in(1/2,1). \tag{19}
```

In the all-high case $`U\ge b`$ for the whole tail, we exclude even nonunits. We prove this by isolating each crossing in the angular equality of Tail §1, using its unit lift law in §6A and the unrestricted lift law in §6B.

2. Fix integer column data $`b_0,r_0,m_0`$ as in Rows with $`r_0\ne0`$, and a sign $`\sigma=\pm1`$. Take a compact $`y`$-interval in $`(1/2,1)`$ where $`U_0=r_0 y+m_0/2>0`$ and

```math
z_*(y)=(r_0+\sigma b_0/2)/U_0\in(1/2,1).
```

Integrate the equality in $`y,\alpha,\gamma,A`$ with the average over the $`\eta`$-interval immediately before $`z_*`$ minus that immediately after. Multiply by $`\sigma`$. For any fixed finite list the limiting contribution is nonnegative and includes the full integral of the specified column if listed. Indeed simultaneous crossings on positive measure require $`U=r y+m/2`$ proportional to $`U_0`$ with positive factor. Comparing the coefficient of $`y`$ in the equation of crossing forces the same sign. The value of the mark is independent of $`z`$. The equality holds for these moving averages by Fubini.

3. In case 6A all large columns can be dropped uniformly by (14). On a dyadic band $`T\asymp R`$ there are $`O(R^3)`$ possible triples $`b,r,m`$ since $`|r|,|m|\ll R`$. Change $`y`$ to $`U`$. $`1/|r|`$ cancels the upper bound $`|r|`$ on the density in $`J`$, so the box costs $`O_D(R^{4-D})`$.

4. In 6B write $`U\asymp R,\ b\le U`$. Here $`r\asymp R`$ since $`z_*`$ is bounded strictly above half, and $`|m|\ll R`$. A term contributing to either average has

```math
|z_* U-r|\le b/2+\eta U,\qquad
|k+\sigma b_0 U|\ll b+\eta U,\quad k=r_0 m-r m_0.
```

Indeed multiply the first difference by $`2U_0`$. Its weight including the lift probability is $`O(1/(b+\eta R))`$ by the angular length $`b/U`$ and the $`1/b`$ cost of $`AJ\equiv-r\bmod b`$. Put $`L=b+\eta R`$. After the change $`y\mapsto U`$ the remaining cost density per $`dU\,dJ`$ before multiplying by the profile is bounded by

```math
\frac{C}{RL}\sum_{r\asymp R}\sum_{|k+\sigma b_0 U|\le C L}
\rho_{r,m}(J),\qquad
\rho_{r,m}(J)=\frac{g}{\psi(r/g)}1_{\{(r,m)=g\}},\quad g=(r,J), \tag{20}
```

where $`m`$ is determined by $`r,k`$, nonintegral values skipped. This is the density in Anchors §7 by counting unit residues.

5. If $`b\le R^{1/3}`$, all the $`k`$'s are nonzero of size $`\asymp R`$ at large $`R`$ and sufficiently small $`\eta`$. At each $`k`$, $`g\mid k`$. For each such $`g`$, summing $`g`$ over $`r\asymp R`$ divisible by $`g`$ costs $`O(R)`$. Thus (20) is $`O_\epsilon(R^\epsilon)`$ by the elementary divisor and totient bounds. By (16) the integrated cost over this part of the band is $`O_\epsilon(R^{-2/3+2\epsilon})`$.

6. If $`b>R^{1/3}`$, for each $`r`$ the possible $`m`$'s are in an interval of length $`O(L)`$. By inclusion-exclusion their summed density is at most $`O(L)+O_\epsilon(g R^\epsilon)`$. In fact count $`m/g`$ prime to $`r/g`$, with rounding cost $`\tau(r/g)`$. Summing $`g`$ over $`r\asymp R`$ costs $`O(RD(J))`$, $`D(J)=\#\{d\le C'R:d\mid J\}`$. Thus (20) is bounded absolutely unless $`D(J)>R^{1/8}`$, by taking $`\epsilon<1/8`$. The exceptional $`J`$ have measure $`O_D(R^{-D})`$ for any fixed exponent by Rows §9 and even the trivial (20) bound grows at most polynomially. The ordinary portion costs a constant times the tail mass. Summing §5 and this estimate gives uniform negligibility as the cutoff grows. This split avoids summing (16) without a denominator restriction.

7. Thus the specified crossing contributes zero. Exhaust the open ranges of $`y`$ and sum over $`m_0`$, using Rows (6), which also holds restricted to a fixed $`r_0`$ and any profile subset. Each nonzero $`r_0`$ prime to $`b_0`$ has positive lift probability for each $`J`$ prime to $`b_0`$, and in 6B every $`r_0`$ does. This proves (19). In particular in 6B for $`b\ge2,\ U>b`$ the interval $`(U/2+b/2,U+b/2)`$ contains an integer, contrary to the strengthened (19). At $`b=1`$ the only surviving tail would lie in $`1<U<3/2`$ since the intervals $`(r+1/2,2r+1)`$ for $`r\ge1`$ cover $`(3/2,\infty)`$. But at $`x=1/2+\epsilon,\ z=3/4`$ such labels have just one possible $`r=1`$, no central terms are possible and no prefix label can contribute for small $`\epsilon>0`$. The total cost would be $`1/2<x`$. This disposes of case 6B.

## 8. Only one new source when the order increases

8. Remain in 6A with unit lifts. At order $`x=1/2`$ the sets of eligible nonzero $`r`$ are the same for almost every tail datum and every $`1/2<z\le1`$ by (19) and the null endpoint equalities. Thus (10) has the same slope $`\lambda`$ at every such angle. At $`x=1/2+t,\ z\in(1/2,1)`$ fixed, for small positive $`t`$ any **new** $`r`$ (compared at the same $`U,J,b,A`$) satisfies

```math
b/2\le |zU-r|< b/2+b t,\qquad U\le b t/\min(z-1/2,1-z).
```

Otherwise the boundary would have been crossed in the open angular interval. Therefore either $`b\gg_z1/t`$, costing $`o(t)`$ by (14) and Rows (6), or $`r=\pm b/2`$ since the error from the half-integer is $`O_z(bt)`$. Primitivity leaves $`b=2`$, and positivity of $`U`$ gives $`r=-1,\ 0<U<2t/z`$. The prefix and all central labels are absent on this approaching side by Tail §1. The argument applies on every bounded $`y`$-interval by bounded repetition.

9. Here are details allowing the slope comparison of Anchors §6 without bounded $`b`$. At the critical order, (14) and (6) imply

```math
\mathbb E\int_{0}^{1/2}|\lambda|^k\,dy<\infty
```

for every fixed positive integer $`k`$, since $`|m/r|\ll 1+U`$ in this cell. Locally the same follows from (11). For a test supported on $`[-C,C]`$, after the translation $`y\mapsto y\pm l t`$ the substituted sum of indicators $`1_{E_l}(y)`$ can be integrated on the whole line. Its difference quotient against the test $`\phi`$ is dominated in expectation by an integrable function. At each $`y`$ only $`l=\lambda(y)`$ occurs, the quotient is at most $`\|\phi'\|_\infty |l|`$, and for $`|y|>2C+2`$ it vanishes unless $`|l|\ge |y|/(2t)`$. On each distant half-cell $`\lambda`$ differs in law from a variable with uniformly bounded fourth moment by an integer of magnitude at most $`2|y|+1`$, by (11). For $`t<1/16`$ the resulting integrals are summable, for example $`O((1+|y|)^{-3})`$ per distant cell. This justifies dominated convergence also against arbitrary bounded measurable weights of $`\alpha,\gamma,A`$. In particular the monotonicity from below holds for almost every choice of these inputs (use a countable dense family of tests).

10. For variation from above, for an old column the slope substitution is $`y\mapsto y+l t`$. New occurrences with $`b=2,r=-1`$ require

```math
0<-y+m(1/2+t)<2t/z,\qquad -\alpha+m\gamma\text{ odd}.
```

At $`y`$ near 1 the only such $`m`$ is 2, so these are allowed only for **odd** $`\alpha`$. Away from the half-integers no new terms occur on a fixed compact set except the $`o(t)`$ error of §8. Thus for any smooth nonnegative $`\phi`$ supported in $`(1/2,3/2)`$, after integrating the covering inequality and subtracting the equality as in §9 we get almost surely

```math
-\int\lambda\phi'\ \ge\ - (2/z)\,\phi(1)1_{\{\alpha\ {\mathrm{odd}}\}}. \tag{21}
```

Indeed the old terms are bounded above by $`\sum_l 1_{E_l}(y+l t)`$. The new term has value at most one on an interval of length $`2t/z`$ tending to 1 in location. The arbitrary nonnegative bounded input weights justify the almost sure statement. Take $`z\uparrow1`$ along a sequence.

11. By monotonicity and (21), $`\lambda`$ is constant in $`1/2<y<1`$ almost everywhere, say $`L(\alpha,\gamma,A)`$. By (11) its drop at 1 equals

```math
L(\alpha,\gamma,A)-L(\alpha-\gamma,\gamma,A)+1.
```

This is nonnegative and at most $`2\,1_{\{\alpha\ {\mathrm{odd}}\}}`$. Its mean is one by integrability and translation invariance. Consequently it equals the upper bound almost surely. In particular there must be positive mass of $`f_2`$ below $`U=1`$, since otherwise the new term in §10 vanishes and the drop is zero. Hence $`2\mid G`$ eventually. Applying (8) at $`B=2`$ gives $`f_2(y,\alpha)=1`$ near half from above for good $`\alpha`$. Here and in (8) goodness has positive additive measure and demands $`\alpha`$ odd. The column $`r=1,m=0`$ qualifies at every unit lift, giving $`L=0`$ on that set.

12. Apply the drop equality twice. For almost every $`\gamma,A`$, $`L(\alpha)=L(\alpha-2\gamma)`$ almost everywhere. Multiples of $`2\gamma`$ are dense in $`2Z`$, since $`\gamma`$ is a unit. Translation is continuous on $`L^1`$, so $`L`$ is constant on each parity class up to null sets. Thus $`L=0`$ on odd $`\alpha`$ and $`-1`$ on even $`\alpha`$, by §11.

13. At every nonzero eligible representative $`r`$ with $`(r,b)=1,\ |U-r|<b/2`$, almost every contributing datum now requires $`r>U,\ r\mid J,\ J/r`$ odd. Indeed by Rows (6) this representative occurs with positive integrated weight in $`1/2<y<1`$, and $`m=0`$ on odd $`\alpha`$, $`m=-r`$ on even $`\alpha`$. In either case $`0<U/r<1`$. By (19) the same $`r`$ also satisfies $`r\le (U+b)/2`$, so $`U<b`$. Such a nonzero representative always exists for a tail label, as every label pays full cost in (10). This excludes $`b=1`$. For $`b\ge2`$, $`U>1+b/2`$ would make $`b+1`$ eligible, impossible since $`U<b`$ and $`b+1>(U+b)/2`$. Otherwise $`r=1`$ is eligible, giving $`U<1`$. At $`b\ge4`$ now $`r=-1`$ qualifies, impossible. At $`b=3`$ it qualifies below $`1/2`$, and above $`1/2`$ both 1 and 2 qualify, with incompatible odd quotients. All cut points are null. Only $`b=2,\ U<1,\ J`$ odd remains. Its available mass is exactly $`1/2`$, so it is filled. Together with the prefix this gives the ladder at $`G/2`$, up to $`o(n)`$ omissions.
