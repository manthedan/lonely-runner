# Combining three tests before the pair estimates

[Statement and proof map](../README.md)

This supplement proves extra prime-power bounds in the notation of gain55.md and [the prime chapter](../caps.md). It applies on $`0.06\le\eta\le0.068`$ for $`b\le0.082`$ with $`b-2b^2>\eta+10^{-6}`$ and $`0.0146\le0.21b`$. Take $`N>8`$ and uncovered measure $`\delta\le10^{-16}`$, as is eventually the case on any almost-cover sequence. There is no restriction on the maximum speed. The global contradiction requires additional estimates. For $`0\le\tau\le1`$ we bound $`q-\tau C`$, the weighted mass of the multiples with weights $`1-\tau N c_v`$.

For each prime in [the table](data.py), use three triples of profiles $`W_i,B_i,E_i`$, $`i=0,1,2`$. The first nine arrays in each entry give their ordinates in this order, by triples, followed by the constants $`k,u,d',m,l`$ in (16). All units are millionths. Interpolate each array of length $`n+1`$ linearly at the knots $`2j/n`$ for $`0\le j\le n`$. A zero profile means omission of the test on those intervals. Write $`w_i,\beta_i,\epsilon_i`$ for the terminal masses. We have $`\sum_iw_i=1`$.

On $`\mathcal W`$ use $`W_i`$. On $`\mathcal A`$ use $`pB_i`$ at centers with numerator divisible by $`p`$ and $`p E_i/(p-1)`$ at the other centers, as in (15). Use the first line of (4) with $`r=1,2`$ respectively for $`i=0,1`$ and the second line for $`i=2`$. Thus at $`0<x\le y`$ test 2 uses the ordinary term on the row $`(x,y)`$ and the plus term on the reverse row $`(y,x)`$. Equal coordinates occur only on the diagonal of the speed matrix, where both choices vanish.

Add the three tests before bounding the pair kernels. Every $`R_W,R_o,R_z,K_W`$ in (16) now denotes a sum over the three tests with the prescribed orientation. The center rule giving $`R_o,R_z`$ is the same for all three. Indeed if the primary valuation is larger then $`p`$ divides the center numerator exactly when it divides the displacement index, in both directions. Otherwise exactly $`g/p`$ of the $`g`$ representations have primary numerator divisible by $`p`$. Each shift term occurs just once. The mixed bound and the two unequal internal bounds in (16) are checked in both orders.

Put $`v=\eta-J`$, $`C'=\min(C,\eta+v)`$, $`a=1+\eta-q`$, $`\sigma=\min(1,z^2/b^2)`$ and

```math
H_i=\max(0,p\beta_i-w_i,p\epsilon_i/(p-1)-w_i),\qquad
B_*=\sum_i(\beta_i+\epsilon_i).
```

The total charge is at most

```math
\eta+w_0v+H_0C'+(H_1+H_2)\min(\eta,C')+
  \left(2+2\sum_iH_i\right)\delta.
```

Indeed the baseline for each test is $`w_i`$ times its full charge in (1). The excess is supported on $`\mathcal A`$ with coefficient at most $`H_i`$. Both the rightward and the slower-partner charges on this set are at most $`\min(\eta+\delta,C)`$, and $`0\le C-C'\le2\delta`$.

Apply (4a) separately to each test. The weighted slopes are at most 31, and $`2\mu+9\mu^2<3.6^2`$. Hence the transport costs at most $`3\cdot31\cdot3.6\cdot10^{-8}`$. Since $`H_i\le12`$ and $`0<k\le15`$, this and the charge and shift errors of at most $`(2+2\sum_i H_i+8k)\delta`$ fit in the allowance $`\Delta_3=0.000007`$.

Using the shift lower bound of Section 2 of the prime chapter gives the following version of (17).

```math
\begin{aligned}
  a+qB_*+k\big(a-\eta-a^2+\max(C'-v,2(v-C'))\big)
  &-d'a^2-maq-lq^2\\
  &-\sigma b^2\left((u-d')_++k/(p-1)\right)\\
  &\le \eta+w_0v+H_0C'+(H_1+H_2)\min(\eta,C')+\Delta_3.
\end{aligned}
```

The difference of the two sides is a concave quadratic in $`q`$ with leading coefficient $`-(k+d'+l-m)<0`$. Use the widening $`w_p^{\mathrm{loss}}`$ of (P1) in the prime chapter for $`p=2,3,5,7`$ and zero for all other primes. On a strip $`J_0\le J\le J_1`$ it suffices to check strict positivity at the vertices

```math
J\in\{J_0,J_1\},\quad C'\in\{0,v,\eta,\eta+v\},\quad
\sigma\in\{0,1\},\quad
q\in\{\eta+b+1/p,\alpha_p+\tau C'+w_p^{\mathrm{loss}}\sigma\}.
```

Indeed the maximum and minimum are affine between the indicated breakpoints of $`C'`$. Substituting either endpoint of $`q`$ gives a concave function on each strip times the interval of $`\sigma`$. Check both even where their order is reversed. Interpolation in $`q`$ where the interval is nonempty now yields $`q-\tau C\le\alpha_p+w_p^{\mathrm{loss}}\sigma`$. One can instead set $`\sigma=1`$ in the exceptional-pair cost throughout and use no widening.

[The exact scalar implementation](lifts.py) tries both choices and takes the least successful cap, also allowing the trivial endpoint. Use the function *triple* with arguments $`p,J_0,J_1,\eta,b,\tau`$ as integers or rational numbers. Its result can be minimized with any other valid intercept at the same prime. For example at $`\eta=.068`$, $`b=.081183`$, $`J_0=J_1=.035`$, $`\tau=.95`$, the respective intercepts for $`p=2,3,5,7,11,13,17`$ are

```math
.285700,\quad .217214,\quad .188850,\quad .164531,\quad .148351,\quad
.142492,\quad .136468.
```


## Checking the pair bounds

[The analytic tails](profiles.py) add the rows in Section 9 of gain55.md with their respective traversal parameters. Test 2 uses the plus integral and quadrature bound on the reverse row. The grid count and error bounds add separately for each of the three tests. [The bounded calculation](profiles.cpp) adds the same terms before symmetrization. The grid of profile knots is common to each entry. The sum of positive parts on an arrangement cell is still convex along any segment before subtraction of the bilinear term. Thus the line and rising-edge tests of Section 9 apply unchanged.

The [launcher](../verify.sh) runs these checks for all twenty entries and recomputes the displayed example. See the [expected output](../replay.out).
