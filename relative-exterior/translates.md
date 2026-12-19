# Two translates and one grid

[Main statements](README.md)

We complete the [trilinear proposition](trilinear.md#1-setup) in configuration 4. All estimates in this chapter concern that setting, in particular $`H=\max h_i`$, $`x_i`$ is in the band of ordinary role $`i=1,2`$, and the two largest values of $`h_i/Q_i`$ are comparable. Write $`a`$ for the common step and $`s=a\theta`$ on the circle. We estimate the absolute value of the signed integral

```math
\mathcal I(\mathcal T(R_1,R_2,B_3)).
\tag{1}
```

The proof uses [single-grid translates](../single-grid/translates.md) after a direct estimate for large ordinary values. The averaging over lifts of $`s`$ is essential.

## 1. A grid center at large ordinary values

Fix $`0<\alpha_0<.001`$ and take $`0<\tau<\alpha_0/10`$ in trilinear (1). We claim that for some fixed $`c>0`$,

```math
\mathcal I\left(\mathbf1_{\mathcal D}|\mathcal T(R_1,R_2,Z_3)|\right)\ll H^{-c},
  \qquad
\mathcal D=\{\max(r_1,r_2)>H^{-1+\alpha_0}\}.
\tag{2}
```

As throughout we take $`\eta>0`$ sufficiently small after the other choices. Also if $`Q_3\ge H^\sigma`$ for any fixed $`\sigma>0`$, the same bound holds on the whole circle for sufficiently small $`\eta`$, directly by Cauchy and the equality conditions of [trilinear §3](trilinear.md#3-one-center-and-an-ordinary-square).
By the ordinary cubics, $`\mathcal I(\mathbf1_{\mathcal D})\lesssim H^{3-3\alpha_0}`$, hence
$`\mathcal I(\mathbf1_{\mathcal D} r_1r_2)\lesssim H^{1-\alpha_0}`$. Every term with $`D\ge\beta J`$ in the filter has central index $`D_3\ge H^{1-2\tau}`$ and therefore central entry $`\lesssim H^{-1+2\tau}`$ by counting multipliers. Cauchy in $`D`$ and this integral estimate give the desired saving. We need only $`R_{1,1}R_{2,1} Z_{3,1}`$.

Suppose this last estimate fails in the successive limits $`H\to\infty`$ and $`\eta\downarrow0`$, using the subpower notation in these limits. Then the same trilinear square estimates imply $`Q_i\lesssim1`$, $`h_i\gtrsim h_3`$ and both ordinary supports have size $`\gtrsim N`$. On a common arc let

```math
\theta=c'/q+\omega,\qquad d=q/(q,a),\qquad (c',q)=1.
```

On the support of the grid center we have $`|Z_{3,1}|\lesssim1/d`$ and $`|\omega|\lesssim1/(NaH)`$ by trilinear (6) and its strip definition. By the integral estimate on $`\mathcal D`$ an unsaved contribution requires a dyadic range $`d=H^{v+o(1)}`$ with $`0\le v\le1-\alpha_0`$.

For each ordinary role consider only its labels $`w=x_i+a n`$ retained in $`R_{i,1}`$. We may keep only those satisfying

```math
\|w\theta\|\le Q_i H^{\eta/2}/H \tag{3}
```

since by Poisson summation the other multipliers summed against the smooth test give arbitrary power decay at each fixed $`\eta`$. The arcs have polynomial normalized measure. In particular any omitted errors are harmless before taking $`\eta`$ to zero.
Since $`a c'/q`$ has reduced denominator $`d`$, $`|na\omega|\lesssim H^{-1}`$ and $`d\le H^{1-\alpha_0+o(1)}`$, at most one class $`n\bmod d`$ can occur per role. Thus $`|R_{i,1}|\lesssim1/d`$. It follows that on a set of normalized measure $`\gtrsim H^{3v}`$ both roles have at least one retained label satisfying (3).

On this set each occupied box with steps $`(x_i,a)`$ and lengths $`(1,\lceil NH^{o(1)}\rceil)`$, using the given translate bounds, has an angular witness at multiplier $`d`$ and length $`L=H^{1-v}`$. Indeed $`\|d a\theta\|\lesssim d/(NH)`$ and $`\|d x_i\theta\|\lesssim d/H`$. To see that the determinant is nonzero suppose otherwise. With $`g_i=(x_i,a)`$, the two nearest integers are then $`j(x_i,a)/g_i`$ for some integer $`j`$ where $`(x_i,a)`$ in this vector means the two steps. Hence from $`x_i>Nh_i/2`$,

```math
|d\theta-j/g_i|\lesssim d/(N h_i H).
```

But $`dc'/q`$ has denominator dividing $`a`$, with $`a\le H^{1+o(1)}`$, and $`N`$ exceeds every fixed power of $`H`$. It follows that $`dc'/q=j/g_i`$ exactly. Substitution gives $`|\omega|\lesssim 1/(N h_i H)`$, hence $`|w\omega|\lesssim H^{-1}`$ and $`w c'/q`$ is a multiple of $`1/d`$, so (3) forces $`q\mid w`$. On the central strip this label was removed. Outside that strip $`|w\omega|> Q_i H^\eta/(2H)`$, again contradicting (3). For this last comparison keep $`\eta`$ fixed before taking its limit.
The ordinary measure just obtained is $`\gtrsim B/(NL^2)`$ with $`B=H^v`$. Thus [rows §3](rows.md#3-simultaneous-witnesses) gives compatibility at subpower distortion. This contradicts (2) of the main statements. In fact the short column of the change of coordinates gives $`x_2=u x_1+w a`$ with subpower common denominator and $`|u|\lesssim1,\ |w|\lesssim N`$. The coefficient $`u`$ cannot vanish since the long column's short output coordinate has size $`\lesssim1/N`$ and hence vanishes. Clearing denominators gives the contradiction. This proves (2).

## 2. Keeping a collection of scalar intervals

Put $`\lambda=\rho/20`$ and let $`\delta_*`$ be the gain in [peaks §1](peaks.md#1-the-scale) with exponent $`\lambda/2`$, bound $`\lceil C_1 H\rceil`$ on multipliers and range exponent 3, enlarging the fixed support bound $`C_1`$ as needed. Choose

```math
0<\chi<\min(\lambda,\kappa,\delta_*)/10^4,\qquad
\nu=\chi/10^5,\qquad \alpha_0=\nu_0=\nu/100.
```

Use (2) with this $`\alpha_0`$. If the desired bound on (1) fails, we take first the limit in $`H`$ and then let $`\eta`$ tend to zero as before. Every fixed saving below is uniform for sufficiently small $`\eta`$. Both ordinary supports have size $`\gtrsim N`$. Indeed this follows as in §1 for a contribution of the grid center. For a contribution of the grid residual use

```math
|\mathcal T(R_1,R_2,R_3)|\lesssim H^{-1}r_1r_2,\qquad
\mathcal I(r_i^2)\lesssim H |V_i|/N
```

in these limits by local (3), (5). In particular $`h_i\gtrsim a`$ for $`i=1,2`$ by counting possible indices in each band.
We spell out the selections of [single-grid translates §3](../single-grid/translates.md#3-selecting-scalar-intervals) in this scale. Partition unity in $`s`$ with smooth nonnegative weights $`\varphi_I`$ on a regular mesh, with supports $`I`$ of length $`O(1/(NH))`$ within that distance of their points, mesh spacing comparable to $`1/(NH)`$, and derivative bounds $`O_j((NH)^j)`$. Omit intervals meeting

```math
\|ds\|\le d Q_3 H^{\nu/4}/(NH),\qquad 1\le d\le H^{1-\nu}/Q_3.
```

Their union has measure $`\lesssim H^{1-7\nu/4}/N`$ by enlarging by $`O(d/(NH))`$ in the inequality and summing. For the grid center use (2) on $`\mathcal D`$, then on the rest Cauchy and local (5) give the bound

```math
\lesssim H^{-2+2\alpha_0}H^{(3-7\nu/4)/2}H^{1/2}
  = H^{2\alpha_0-7\nu/8}.
```

For the grid residual use the $`H^{-1}`$ entry bound and Hölder on both ordinary cubics.

Of the remaining intervals mark those containing a point with one of these properties.

* A scalar test of local (1) for the grid with exponent $`\nu_0`$ reaches modulus $`H^{-\nu_0}`$ at $`\pm ks`$, $`1\le k\le C_1H`$. Use the tests with original divisor index divisible by $`a`$, expressed in the grid coordinates.
* $`\|ks\|\le H^{3\nu}/N`$ for some $`H^{1-3\nu}\le k\le H^{1+3\nu}`$.
The unmarked intervals cost a fixed power. For $`R_3`$ use local (3)–(4) and the small-value saving by Hölder. For $`Z_3`$ use §1 if $`Q_3\ge H^\nu`$. Otherwise the initial discard and trilinear (6) give $`dQ_3>H^{1-\nu}`$ on its support. Then $`dQ_3\le H^{1+\nu}`$ would imply the second test. The resulting bound $`z_3\lesssim H^{-1-\nu}`$ suffices by the ordinary squares.

On the retained intervals

```math
\sup_E|B_{3,E}|\lesssim H^{-1+\nu}
\tag{4}
```

by $`dQ_3>H^{1-\nu}`$ and local (3). Omit those meeting the first test with $`k<H^{1-4\nu}`$. They have measure $`\lesssim H^{1-4\nu+5\nu_0}/N`$. Indeed each of the $`\lesssim H^{3\nu_0}`$ scalar tests has degree $`\lesssim N`$ and squared integral $`\lesssim1/N`$. Summing its squared suprema over bins of length $`1/N`$ gives $`\lesssim1`$ by Parseval and integration of the derivative, as in [single-grid squares §2](../single-grid/squares.md#2-branches-and-multiplicities). Thus $`\lesssim H^{2\nu_0}`$ bins contain high points of any one test, and enlarging their preimages by $`O(1/(NH))`$ costs a bounded factor. The integral saves by (4) and Hölder on the ordinary cubics since $`4\nu-5\nu_0>3\nu`$.
We are left with

```math
\sum_{I\in\mathcal J}
\mathcal I\big(\varphi_I(s)\mathcal T(R_1,R_2,B_3)\big).
\tag{5}
```

Here the marked intervals $`\mathcal J`$ have the covering property of [single-grid squares §1](../single-grid/squares.md#1-the-estimate) with $`\le H^{8\nu}`$ bins, including $`O(H^{3\nu})`$ for the second test. In particular their number is bounded by a fixed power of $`H`$ as each bin has $`k`$ preimages at multiplier $`k`$, intersecting $`O(1+H/k)`$ intervals per branch.

## 3. Replacement and divisibility

We have $`g_i/h_i<H^{-\kappa}`$ by ordinariness and the support sizes. Also

```math
\mathcal I(z_i^2)\lesssim H g_i/h_i. \tag{6}
```

Indeed $`q\mid l(x_i+a n)`$ requires $`(q,la)=(q,l g_i)`$ by divisibility of $`l x_i`$. It selects one class modulo $`q/(q,l g_i)`$. Thus for $`q\le H^{2.05}`$

```math
b_q\lesssim\sum_{l\le C_1 H}\frac{(q,l g_i)}{ql}
  \lesssim (q,g_i)/q
```

by the divisor bound at $`q/(q,g_i)`$. Using $`\sum_q b_q\lesssim1`$ and the strip duration as for local (5) gives (6). Hence (4), (6) and the ordinary squares allow replacing both $`R_i`$ in (5) by $`B_i`$ with power-saving error, also on any subfamily of intervals.
Writing $`\epsilon_i=\pm1`$ for the phase signs, the term at multiplier $`m`$ in $`B_{i,E}`$ has factor

```math
H^{-1} e(\epsilon_i m x_i\theta) P_i(\epsilon_i m s),
  \qquad P_i(t)=N^{-1}\sum_n f_i(x_i+a n)e(n t),
\tag{7}
```

and the smooth and divisor tests. The ordinary squares and (4) now require $`Q_1Q_2\lesssim H^{2\nu}`$. Hence $`h_i\gtrsim H^{1-2\nu}`$ for $`i=1,2`$. Indeed $`h_3\lesssim a\lesssim h_i`$, so at least one ordinary height is $`\gtrsim H`$. Two values of $`h_i/Q_i`$ are at least $`H^{1-2\nu-o(1)}`$ by the assumed comparison. If one of those is the grid role we again use $`h_3\lesssim h_i`$.

Averaging in $`\theta=(s+j)/a`$ over $`j\bmod a`$, since $`B_3`$ and the partition depend only on $`s`$, gives

```math
a\mid\epsilon_1m_1x_1+\epsilon_2m_2x_2.
\tag{8}
```

The two $`g_i`$ are coprime since any common prime divides every label and is at most $`a\le H^{1+o(1)}`$. Thus each $`g_i`$ divides the opposite multiplier. Restricting that full vector to these multiples gives normalized square integral $`\lesssim H/g_i`$ by local (5)'s proof, since there are $`O(H/g_i)`$ such multipliers and product frequencies have subpower multiplicity by the bounded divisor count through $`H^{100}`$. We deduce $`g_i\lesssim H^{2\nu}`$ from (4) and Cauchy.

## 4. The multipliers on the intervals

Call $`m`$ low in role $`i=1,2`$ on $`I`$ if $`\sup_I|P_i(\epsilon_i m s)|<H^{-\chi}`$ and high otherwise. As in [single-grid translates §5](../single-grid/translates.md#5-squares-on-the-mesh), the low vector $`B_i^{L,I}`$ on $`I`$ satisfies

```math
\sum_{I\in\mathcal J}
\mathcal I(\varphi_I(s)\|B_i^{L,I}\|_2^2)
  \lesssim H^{1-\chi/30+6\nu}.
\tag{9}
```

Here are the checks of scale. On expanding a square, averaging the shifts first forces $`a/g_i\mid m-m'`$. If $`|m-m'|>aH^{4\nu}`$, the integral frequency from the outside phases in (7) has size $`\gtrsim NH H^{2\nu}`$. The remaining factors and the partition have derivatives of any fixed order $`j`$ bounded by $`(NH)^j H^{o(1)}`$. Integration by parts therefore supplies any fixed power saving in $`H`$, times the interval length $`O(1/(NH))`$. This cancels the factor $`N`$ in $`\mathcal I`$ and the number of retained intervals and other choices is polynomial in $`H`$.

For each $`m`$ the remaining $`m'`$ number $`O(1+g_i H^{4\nu})\lesssim H^{6\nu}`$. Bound a product by the two squares, noting that the shared divisor index has subpower multiplicity. Thus the cost is bounded up to subpowers and negligible errors by

```math
NH^{6\nu}\sum_{I\in\mathcal J}\frac1{NH}
\sum_{1\le m\le C_1H}
\min\left(\sup_I |P_i(\epsilon_i m s)|^2,H^{-2\chi}\right).
```

This proves (9) by [single-grid squares (1)](../single-grid/squares.md#1-the-estimate). That proof uses the height comparison only for $`r<N`$ and $`H^\beta R/N=o(1)`$ with $`R\le H^{1+4\nu}`$, $`\beta=\chi/20`$, so applies here as well. The high vector has total normalized square $`\lesssim H`$ by (9) and local (5). Terms involving low vectors therefore save a power by Cauchy over interval and angle, (4) and the choice of $`\nu`$.

We may delete whole intervals to require that all high multipliers on each remaining $`I`$ in the first two roles satisfy

```math
m\ge H^{1-\lambda},\qquad
(m,a)\le H^\lambda,\qquad
\max(m_1,m_2)/(m_1,m_2)\le H^\lambda
\tag{10}
```

with the last inequality on pairs across the roles. Indeed if a multiplier is high on $`I`$, at each $`s\in I`$ one of $`O(H^{2\chi})`$ tests $`|P_i(\epsilon_i m s+u)|`$ reaches $`H^{-\chi}/2`$, using a fixed mesh of shifts $`|u|\ll1/N`$ of step $`H^{-2\chi}/N`$ and the derivative bound $`\lesssim N`$. There are $`\lesssim H^{1-\lambda}`$ exceptional multipliers for either of the first two inequalities by divisor counting at $`a`$. Parseval and the union bound give measure $`\lesssim H^{1-\lambda+4\chi}/N`$. For the remaining inequality use peaks §1 at the parameters of §2 on the shifted tests, which have the same support and coefficient bounds. This costs $`\lesssim H^{1-\delta_*+4\chi}/N`$. Both estimates also hold on the original circle. Delete at the stage of (5), using (4) and the ordinary cubics. This saves a power, and the subsequent estimates hold for every subfamily.
For the remaining pairs satisfying (8), let $`d=(m_1,m_2)`$ and $`d'=(d,a)`$. By (10),

```math
d\ge H^{1-2\lambda},\qquad d'\le H^\lambda,\qquad
b_i=\epsilon_i d'm_i/d,\qquad 1\le |b_i|\le H^{2\lambda}.
```

Since $`a\mid b_1x_1+b_2x_2`$, condition (2) of the main statements gives

```math
\frac{|\epsilon_1 m_1x_1+\epsilon_2 m_2x_2|}{a}
  =\frac d{d'}\frac{|b_1x_1+b_2x_2|}{a}>NH H^{\rho-3\lambda}.
```

This is an integral frequency. Again integrate by parts in $`s`$. The factors other than this phase include the full grid vector with frequencies $`\lesssim NH`$ and the smooth partition, so the same derivative bounds hold with the same interval-length gain. Every multiplier choice is fixed on its interval. The resulting power saving contradicts the lower bound on (5), proving the estimate for (1).
