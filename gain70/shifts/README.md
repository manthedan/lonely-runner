# Weighted translations by prime-power fractions

[Statement and proof map](../README.md)

We prove (P1) of the [prime chapter](../caps.md) in the notation of Sections 2–5 and 9 of gain55.md. Work with $`\eta=.07`$, $`b=.084171`$, $`N>8`$ and $`\delta\le10^{-16}`$. For $`0\le\tau\le1`$ we bound $`q-\tau C`$, the weighted mass of the multiples of the next power $`Q`$ at prime $`p=2,3,5,7`$, with weights $`1-\tau N c_v`$.

## 1. Combining three traversals

For each prime in [the table](data.py), use three triples of profiles $`W_i,B_i,E_i`$, $`i=0,1,2`$. The first nine arrays in each entry give their ordinates in this order, by triples, followed by a shift density array as described below and the constants $`k,u,d',m,l`$ in (16). All units are millionths. Interpolate each profile array of length $`n+1`$ linearly at the knots $`2j/n`$ for $`0\le j\le n`$. A zero profile means omission of the test on those intervals. Write $`w_i,\beta_i,\epsilon_i`$ for the terminal masses. We have $`\sum_iw_i=1`$.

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

## 2. The additional shift

Fix $`Q=p^h`$ and its two classes of speeds $`\mathcal A,\mathcal W`$, multiples and nonmultiples, of masses $`q,a`$. Write $`D=D_{\mathcal A}`$, $`C=C_{\mathcal A}`$, $`v=\eta-J`$, $`C'=\min(C,\eta+v)`$. For a nonnegative decreasing step function $`f`$ on $`[0,1]`$ let

```math
M=\sup f,\qquad \rho=\int_0^1f(t)\,dt,\qquad
Y(t)=\sum_{w\in\mathcal W} f(2N\|wt\|)\mathbf1_{\{\|wt\|\le1/(2N)\}},
```

where $`f`$ is extended by zero outside its domain. Thus $`\int Y=\rho a`$.

Let $`I=\int_{B_{\mathcal A}}X_{\mathcal W}`$ and $`J_{\mathrm{out}}=\int_{B_{\mathcal A}^c}(X-2)_+`$. In the integral of $`Y`$ remove all points of $`B_{\mathcal A}`$. Outside it retain at most two contributions to $`Y`$ at each point, in any fixed order. The loss is at most $`M(I+J_{\mathrm{out}})`$. At every unit translate by denominator $`Q`$ of a point outside $`B_{\mathcal A}`$ there is a hit of $`\mathcal W`$ unless the translate is uncovered. The retained function is bounded by $`2M`$. Hence

```math
S_{Q,f}:=\langle Y,T_QX_{\mathcal W}\rangle
  \ge \rho a-M(I+J_{\mathrm{out}})-2M\delta.
```

Using $`T=C-D=|B_{\mathcal A}\cap\{X\ge2\}|`$ gives

```math
I+J_{\mathrm{out}}=J'+T-D=J'+C-2D.
```

Indeed on $`B_{\mathcal A}`$ a single hit contributes zero to both $`X_{\mathcal W}`$ and $`(X-2)_+`$, and otherwise their difference is $`2-X_{\mathcal A}`$. Since $`D\ge(C'-v)_+-\delta`$ and $`0\le C-C'\le2\delta`$, we obtain

```math
S_{Q,f}\ge \rho a-M\big(J+C'-2(C'-v)_+\big)-7M\delta. \tag{W1}
```


## 3. Pair kernels and exceptional pairs

Write $`f=\sum_{i=1}^s\lambda_i\mathbf1_{[0,i/s]}`$ up to endpoints, with $`\lambda_i\ge0`$. Then $`M=\sum_i\lambda_i`$ and $`\rho=\sum_i(i/s)\lambda_i`$. Use the original unweighted shift with multiplier $`k\ge0`$ as well. The symmetric centered kernel is

```math
Z(x,y)=kR_p^{\mathrm{sh}}(x,y)+\sum_{i=1}^s\frac{\lambda_i i}{2s}
  \left(R_p^{\mathrm{sh}}(ix/s,y)+R_p^{\mathrm{sh}}(x,iy/s)\right).
```

For each ordered pair in $`\mathcal W`$ put $`e=h-\max(\nu_p(w_1),\nu_p(w_2))`$. The combined centered shift

```math
k(S_Q-a^2)+S_{Q,f}-\rho a^2
```

is exactly the normalized double sum of $`Z(p^{e-1}x,p^{e-1}y)`$, including the diagonal. Indeed a restriction to fraction $`r`$ of the primary radius replaces $`x`$ by $`rx`$ in the overlap length and contributes the factor $`r`$ to its normalized kernel. For $`t=p^{e-1}`$ the displacement grid of (8) has argument $`j/(tp)`$ for $`p\nmid j`$. Homogeneity gives

```math
H_{rx,y}(j/(tp))=t^{-1}H_{trx,ty}(j/p).
```

After normalization by $`t(p-1)xy`$ this is precisely the same formula as at $`e=1`$ with radii scaled by $`t`$. Subtraction of the mean and symmetrization give the assertion.

Use the pair bounds (16) summed over the three traversals, replacing the second bound by

```math
K_W(x,y)+Z(x,y)\le d'.
```

In particular $`Z\le d'`$ everywhere because $`K_W\ge0`$. When $`e>1`$ bound $`K_W(x,y)`$ by $`u`$ and the rescaled $`Z`$ by $`d'`$. Both speeds in such a pair fail the preceding prime power in $`G`$. The resulting extra cost is at most

```math
u\,b^2\sigma,\qquad \sigma=\min(1,z^2/b^2).
```

This uses the tests at the rescaled arguments for the shift alone. The traversal kernel remains at its original arguments.

## 4. Scalar inequality

The [table](data.py) has the nine profiles and their bounds in the order of Section 1, with an additional array of $`s`$ step heights for $`f`$ immediately before $`k`$. All entries in these arrays, as well as the five constants, are in millionths. The verified weighted slopes are at most $`31`$, $`M\le12`$, $`k\le15`$ and $`\max_i H_i\le12`$. Here $`H_i`$ denotes the excess multiplier of a traversal. The combined error fits in $`\Delta=0.000007`$ since $`2\mu+9\mu^2<3.6^2`$ and

```math
3\cdot31\cdot 3.6\sqrt\delta+
  (2+2\sum_iH_i+8k+7M)\delta<\Delta.
```

Use (W1), the unweighted shift lower bound from the prime chapter and the simultaneous traversal test, with $`B_*=\sum_i(\beta_i+\epsilon_i)`$. We get

```math
\begin{aligned}
  a+q B_*+(k+\rho)(a-a^2)
  &+ k\big(-\eta+\max(C'-v,2(v-C'))\big)\\
  &-M\big(J+C'-2(C'-v)_+\big)\\
  &-d'a^2-maq-lq^2-\sigma b^2u\\
  &\le \eta+w_0 v+H_0 C'+(H_1+H_2)\min(\eta,C')+\Delta.
\end{aligned} \tag{W2}
```

The difference is concave in $`q`$ since $`k+\rho+d'+l-m>0`$. At fixed $`q`$ the remaining dependence is affine between the successive values $`0,v,\eta,\eta+v`$ of $`C'`$. We will use the vertex argument below after giving a second bound for some profiles.

## 5. Counting distinct centers

Now use $`h`$ for a level, independent of the exponent in Section 2. Fix $`h\in[\rho,M)`$, set

```math
g=(f-h)_+,\qquad g_0=M-h>0,\qquad \gamma=\int_0^1g,\qquad
\nu=\eta-J.
```

For any integer $`1\le n_*\le80`$ we will replace the charge term

```math
M\big(J+C'-2(C'-\nu)_+\big)
```

in (W2) by

```math
h\big(\eta-(C'-\nu)_+\big)
  +\frac{n_*+1}{2}g_0\min(C',\nu)
. \tag{W3}
```

For this improvement we require an additional bound. Choose a radius fraction $`r`$ such that $`g`$ vanishes beyond $`r`$. Check

```math
K_W(x,y)+Z(x,y)\le d_1\quad (x+y\ge2/r),\qquad
d_1+\frac{\gamma^2}{2 n_* g_0}\le d'. \tag{W3a}
```

Use the original bound $`d'`$ everywhere else. The modified test has the same breakpoints and concavity in the vertex proof of Section 6.

### Keeping the widest hits

At every rational center of $`\mathcal W`$ keep only the widest interval. Its speed is the slowest of those with this center. Denote the count after retention by $`X_*`$, with $`Y_*`$ and $`G_*`$ the same sum weighted by $`f`$ and $`g`$ respectively. Write $`L=\int(X_{\mathcal W}-X_*)`$, $`I_*=\int_{B_{\mathcal A}}X_*`$. Dropped intervals cost $`\rho L`$ in $`Y`$, by integration over each full interval. Also

```math
L+I_*\le \eta+\delta-D.
```

Indeed on $`B_{\mathcal A}`$ the two terms together count $`X_{\mathcal W}`$, and elsewhere their contribution is at most $`(X_{\mathcal W}-1)_+`$. On $`B_{\mathcal A}`$ we have $`Y_*\le hX_*+G_*`$. Outside it every translated point has a hit of $`\mathcal W`$ except for a set of measure $`\delta`$ per translate. Therefore

```math
S_{Q,f}\ge
  \rho a-h(\eta+\delta-D)-\int_{B_{\mathcal A}}G_*
  - M\sqrt{\delta(a+a^2)}. \tag{W4}
```

For the final term use Cauchy–Schwarz and $`\int X_*^2\le a+a^2`$, proved next.

### Two different centers

For any nonnegative decreasing step function $`g`$ as above the weighted retained hits $`g_i`$ satisfy

```math
\int\sum_{i\ne j} g_i g_j\le\gamma^2 a^2, \tag{W5}
```

where $`i,j`$ range over different centers. Indeed write $`g`$ as a nonnegative sum of restrictions to radius fractions. For one pair of fractions $`r,s`$ and two speeds, count all distinct centers, dropping retention. In the notation of section 2 of gain55.md the normalized overlap has the even decreasing kernel $`H_{rx,sy}`$ at the nonzero integers. Its sum on those integers is at most its real integral $`rsxy`$. After normalization this costs at most $`rs/N^2`$ per speed pair. Summation gives (W5). The case $`g=1`$ gives the claimed second moment of $`X_*`$ on adding its diagonal.

At each point thin the hits independently with probabilities $`g_i/g_0`$ and let $`K`$ be the resulting count. Taking the expectation of $`(K-n_*)(K-n_*-1)\ge0`$ gives

```math
G_*\le\frac{n_*+1}{2}g_0+
  \frac{\sum_{i\ne j}g_i g_j}{2n_*g_0}.
```

Integrate on $`B_{\mathcal A}\cap B_{\mathcal W}`$, of measure at most $`\min(C',\nu)+2\delta`$. Use (W4) and $`D\ge(C'-\nu)_+-\delta`$. This gives the contribution (W3) apart from the distinct-center pair term and additional errors at most

```math
(2h+(n_*+1)g_0)\delta+M\sqrt{\delta(a+a^2)}.
```

Since $`M\le12`$, $`a\le1.08`$, $`\delta\le10^{-16}`$, these still fit with all the other errors in the allowance $`0.000007`$ of (W2).

The pair term can be bounded by integrating over the entire circle. In the proof of (W5) every pair of speeds has normalized cost at most $`\gamma^2`$, and the cost is zero when $`r(x+y)\le2`$ since the centers are distinct and the sum of the two reduced radii is at most the least positive displacement. Including the denominator $`2n_*g_0`$, (W3a) pays the entire extra cost on every pair with $`x+y\ge2/r`$. Indeed, for an ordinary pair add it directly to $`K_W+Z`$. For an exceptional pair the shift has both coordinates scaled upward by a common factor. The enlarged coordinates still have sum at least $`2/r`$, so $`Z`$ there is at most $`d_1`$ by nonnegativity of the traversal kernel. We pay $`u`$ for the original traversal exactly as in (W2). This proves the claimed replacement.

## 6. Scalar calculation

The left side minus the right side of (W2), with or without (W3), is a concave quadratic in $`q`$ with leading coefficient $`-(k+\rho+d'+l-m)<0`$. Use the widening $`w_p^{\mathrm{loss}}`$ of (P1) in the prime chapter for $`p=2,3,5,7`$. On a strip $`J_0\le J\le J_1`$ it suffices to check strict positivity at the vertices

```math
J\in\{J_0,J_1\},\quad C'\in\{0,v,\eta,\eta+v\},\quad
\sigma\in\{0,1\},\quad
q\in\{\eta+b+1/p,\alpha_p+\tau C'+w_p^{\mathrm{loss}}\sigma\}.
```

Indeed the maximum and minimum are affine between the indicated breakpoints of $`C'`$. Substituting either endpoint of $`q`$ gives a concave function on each strip times the interval of $`\sigma`$. Check both even where their order is reversed. Interpolation in $`q`$ where the interval is nonempty now yields $`q-\tau C\le\alpha_p+w_p^{\mathrm{loss}}\sigma`$. One can instead set $`\sigma=1`$ in the exceptional-pair cost throughout and use no widening.

[The exact scalar implementation](lifts.py) tries both choices and takes the least successful cap, also allowing the trivial endpoint. Use the function *profiled* with arguments $`p,J_0,J_1,\eta,b,\tau`$ as integers or rational numbers. Its result can be minimized with any other valid intercept at the same prime. Integer square roots suggest the upper bounds, and the program verifies the strict comparisons directly.

## 7. Pair verification

The three traversal tests are added before symmetrization. On the reverse row the third test uses the plus integral and quadrature bound of Section 9 of gain55.md. The errors in the grid counts and quadratures add. On the bounded arrangement each traversal contributes a sum of positive parts of affine functions after multiplication by $`xy`$, hence the combined contribution is convex along every segment in the cell. This preserves the line and rising-edge tests of Section 9.

For $`x\le y`$ every symmetrized term with radius fraction $`r`$ satisfies

```math
\frac r2\left(R_p^{\mathrm{sh}}(r x,y)+R_p^{\mathrm{sh}}(x,r y)\right)
  \le\min\left(\frac{2}{p y},\frac{1}{4(p-1)xy}\right)
```

by (38), using $`\max(x,r y)\ge r y`$ in the second orientation. The [tail checks](profiles.py) therefore use the shift allowance with multiplier $`k+M`$.

For the [bounded checks](profiles.cpp) use the arrangement of Section 9 of gain55.md and include the additional lines

```math
p(s y\pm i x)=2s j,\qquad p(s x\pm i y)=2s j
```

for every $`i`$ of positive weight, including $`i=s`$ for $`k`$, and every integer $`j`$ with line meeting the domain. Either sign of a difference can occur. The program includes the zero lines and both orders of subtraction. On each cell, (9) expresses the term $`xy Z(x,y)`$ as an affine function minus $`(k+\rho)xy`$. Indeed the quadratic coefficient of $`d_p(t)`$ on its pieces is $`p^2-p`$. The rising-edge bound of section 9 thus holds with $`d'+k+\rho`$ as the bilinear coefficient for that test.

At a vertex $`(x,y)=(X/L,Y/L)`$ the shift calculation uses

```math
D(w)=4s^2L^2d_p(|w|/(2sL)).
```

The extra denominator relative to the traversal-only symmetric test is $`2s^2p(p-1)`$. In the same units the numerator contributed by $`\lambda_i`$ in millionths is that integer times

```math
D(sY-iX)-D(sY+iX)+D(sX-iY)-D(sX+iY).
```

Add $`k`$ to $`\lambda_s`$ for this calculation. The other six inequalities use their original normalizations. The implementation uses a continued fraction comparison to avoid forming large squares in the rising-edge test.

In the DISTINCT part of [the table](data.py) the four extra entries at the end of a profile are $`d_1`$, the numerator of $`r`$ over the length of the density array, $`h`$, and $`n_*`$. Use millionths for $`d_1`$ and $`h`$. The [tail tests](profiles.py) check the stronger bound $`d_1`$ everywhere outside the finite box. The [bounded test](profiles.cpp) adds the arrangement line $`x+y=2/r`$ and checks the extra bound everywhere on its closed upper side, using the coefficient $`d_1+k+\rho`$ for that bound. The [scalar calculation](lifts.py) checks the support of $`g`$ and the second inequality of (W3a) with rational arithmetic.

The PROFILED part uses (W2) alone. For this part the verifier sets $`d_1=d'`$, $`r=1`$ and uses $`n_*=0`$ as an indicator to omit (W3).

In the output, the zero after *weighted distinct* records the program mode. The terminal values of the $`s`$ equal bins determine $`f`$ up to endpoints. The [launcher](../verify.sh) runs the complete tests. It also checks the direct count for $`p=2`$, used in [the even-pair calculation](../even.md).
