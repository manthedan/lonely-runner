# A shifted structural layer tested against one axis row

[Main results and proof index](README.md)

This lemma concerns the torus term in the nonzero-level comparison for rational planes. It removes the diffuse-denominator assumption on the axis. The proof needs no limiting conditional law on the starred plane.

## 1. Statement

Use three lists W, U and P of distinct positive integers within each list, of sizes $`O(N)`$. Give each label a rational planar row $`c_v=(x_v,y_v)`$ with

```math
v=F x_v+G y_v
```

for fixed F, G common to the lists at each N, $`G\ne0`$. On U require $`x_v=0`$. On W and P require $`x_v\ne0`$, the numerators and denominators of $`x_v`$ in lowest terms uniformly bounded by $`N^{o(1)}`$. Assume that

```math
\#\{(u,u')\in U^2:\ H(u,u')\le JN\}=o_J(N^2)
  \quad(J>0\text{ fixed}), \tag{1}
```

where H denotes the maximum of the absolute reduced numerator and denominator of a nonzero ratio. We write $`H(v,w)`$ also for nonzero rational arguments.

P is contained in an affine image

```math
c(j)=c_0+\sum_{i=1}^d c_i j_i,\qquad |j_i|\le L_i
```

of fixed dimension with each $`L_i\to\infty`$, $`\prod L_i=O(N)`$ and distinct row values on the box. Require a common denominator $`N^{o(1)}`$ for all first coordinates on P. Passing to sublists is allowed. The lift of an observed box in [Rational planes, transfer §1](../rational-planes/transfer.md#1-lifting-a-presentation) has these properties on its shifted rows when the short side has subpower size.

Assign marks $`f_v(m)\in[0,1]`$ depending on $`(v,m)`$, the gcd, for $`v\in W,U`$, with $`\alpha_v`$ their means over $`m\bmod v`$. On P take $`f_p=1`$ and $`\alpha_p=1`$. Allow arbitrary intervals $`I_v\subset[-C,C]`$ for a fixed C, in each role. The scaled error for row v at torus point $`(s,t)`$ with integer numerator $`m_v`$ is

```math
\xi_v=N(vt+x_v s-m_v).
```

Use t uniform modulo one and s independently uniform on an integral period divisible by every $`v\,\mathrm{den}(x_v)`$ in the lists. This is the ordinary two-coordinate torus calculation with the specified numerator marks. Indeed averaging both coordinates of the rational rows on any sufficiently enlarged periods gives the same Haar probability on their joint image modulo the individual label periods, since the two changes of coordinates are invertible over the reals.

For $`(w,p,u)\in W\times P\times U`$, write $`x_w/x_p=b/a`$ with $`a>0`$, $`b\ne0`$, $`(a,b)=1`$. Put $`r=aw-bp`$. Let T be the expected sum over triples and their integer numerators of

```math
f_w(m_w) f_u(m_u)\prod_{v=w,p,u}\mathbf1_{\xi_v\in I_v}
\ \mathbf1_{\{u(a m_w-b m_p)\ne r m_u\}}.
```

The last condition selects precisely the nonzero levels of the unique primitive relation on these three rows. Then

```math
T=\prod_{D=W,P,U}\left(\frac1N\sum_{v\in D}
  \alpha_v |I_v|\right)+o(1). \tag{2}
```

All three positions may be treated as indexed copies, including if the lists overlap. The masks and intervals can depend on the role.

## 2. The one-dimensional formula

At fixed t substitute $`\eta=\xi_p`$ and $`n=a m_w-b m_p`$. Then

```math
\xi_w=\frac{N(rt-n)+b\eta}{a}.
```

For each n the allowable $`m_p`$ are one class modulo a, and $`m_w`$ moves by b at each step. Averaging its mark gives a number $`f'(n)`$, the average of $`f_w`$ on the class

```math
a m_w\equiv n\pmod{d},\qquad
d=(b,w)=(b,r).
```

Here $`d`$ is positive regardless of signs. The period in s gives an integer number of full cycles, since $`x_w=(b/a)x_p`$ and $`x_w`$ times that period is a multiple of w. The value of $`f'(n)`$ depends only on $`(n,d)`$, and its mean over $`n\bmod d`$ is $`\alpha_w`$. This follows by unit invariance and surjectivity of reduction from units modulo w to units modulo d.

Thus the contribution of this triple is exactly

```math
\frac1N \sum_{n,m:\ r m\ne u n}
f'(n) f_u(m) \int_0^1 K(N(rt-n))\,\mathbf1_{I_u}(N(ut-m))\,dt,
  \qquad K(\xi)=\frac1a\int_{I_p}\mathbf1_{I_w}((\xi+b\eta)/a)\,d\eta. \tag{3}
```

The factor $`1/a`$ comes from the spacing $`a/|x_p|`$ in s and the Jacobian $`1/(N|x_p|)`$. For $`L=\max(a,|b|)=N^{o(1)}`$, K has integral $`|I_w||I_p|`$, support in $`[-2CL,2CL]`$, and sup norm plus total variation $`O_C(1/L)`$. Indeed it is the convolution of the rescaled interval functions with scale factors a and $`|b|`$.

If $`r=0`$, only $`n=0`$ is possible for large N and the contribution is zero. For $`r<0`$ reflect n and K. We use $`r_0=|r|>0`$ below. Put

```math
g=(r_0,u),\quad A=r_0/g,\quad B=u/g,\quad
\Lambda=\frac{\max(A,LB)}N,\quad D=A m-Bn
```

using the reflected n when appropriate. For each integer $`D\ne0`$ take the average $`P_D`$ of the two marks over one solution plus $`(n,m)\mapsto(n+A j,m+B j)`$ for j modulo g. Then (3) equals

```math
\frac1{N^3}\sum_{D\ne0} P_D J(D),\qquad
J(D)=\frac N B\int_{I_u} K\left(\frac{ND+A\theta}B\right)d\theta. \tag{4}
```

Indeed the shifts by g give all integer translates of the time integral, and $`\theta=N(ut-m)`$ unfolds it. On the real D line this nonnegative kernel has integral $`|I_w||I_p||I_u|`$, support $`O_C(\Lambda)`$ about zero, and sup norm plus total variation $`O_C(1/\Lambda)`$. For the latter bounds use either those of K or those of the interval in $`\theta`$ by convolution, giving the minimum of $`O_C(N/(LB))`$ and $`O_C(N/A)`$. In particular the whole nonzero contribution is always $`O_C(N^{-3})`$. This bound uses the absence of $`D=0`$.

## 3. A bound on multiplicities

Fix $`\delta>0`$ small. After deleting $`O(\delta N)`$ labels of P, each line through the origin contains $`O_\delta(1)`$ of its rows. To prove this assume along a subsequence that $`|P|\gg N`$, the other case being harmless by §2. The whole affine image cannot lie on a line through zero. Otherwise the nonzero first coordinate determines each row, and there are at most $`N^{o(1)}`$ possible first coordinates by the hypotheses. Thus the preimage of each line that meets the P rows is in a proper affine hyperplane in the normalized coordinates $`j_i/L_i`$.

Partition the normalized box into cubes of side at most $`\delta`$ using a regular mesh. Each such hyperplane meets $`O_d(\delta^{1-d})`$ cubes, by solving for a coordinate of maximal coefficient. A line with M rows therefore has one cube with $`\gg_d\delta^{d-1} M`$ such rows. When $`M`$ exceeds a sufficiently large constant times $`\delta^{1-d}`$, subtracting one fixed point there gives $`\gg_d\delta^{d-1}M`$ distinct nonzero index differences of size at most $`\delta L_i`$ in each coordinate. Their images under the linear part are nonzero and on that line. Different lines give disjoint sets of these differences. There are only $`O_d(\delta^d N)`$ possible differences for fixed $`\delta`$ and large N. Deleting all these heavy lines therefore costs $`O(\delta N)`$.

For fixed p in the remaining list consider

```math
z=z(w,p)=w-\frac{x_w}{x_p}p=\frac r a.
```

Write $`M_p(z)`$ for its multiplicity among w. Then

```math
\sum_{p,z} M_p(z)^2\ll_\delta N^2. \tag{5}
```

Indeed the diagonal contributes $`O(N^2)`$. For two different labels $`w,w'`$ a coincidence implies $`c_w-c_{w'}`$ is on the line of $`c_p`$, since G is nonzero. This leaves $`O_\delta(1)`$ choices of p for the pair. Also $`z=0`$ has only $`O_\delta(N)`$ pairs by the same line bound at each w.

Thus we may omit all pairs with $`z=0`$ or $`M_p(z)>M_0`$ at cost $`O_\delta(1/N+1/M_0)`$ on either side of (2), using §2. Here $`M_0`$ is arbitrarily large but fixed. For each p separately the remaining list of $`|z|`$ is a list of positive rationals with multiplicity at most $`2M_0`$.

## 4. The determinant averages

The [weighted gcd graph estimate and dense case](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure) apply between U and any other list of $`O(N)`$ distinct positive rationals, uniformly. Clear denominators of both lists by a common multiple. For fixed J the number of pairs with relative height at most $`JN`$ is $`o_J(N^2)`$, since otherwise the dyadic bound and dense case (4) there give $`\gg N`$ labels in the U list of the form $`Z c/d`$ with $`d\asymp D_0`$, $`c\ll N/D_0`$. These have pairwise height $`O(N)`$, contradicting (1). This argument is uniform over the other list by contradiction. Use it with each p after (5), splitting the bounded multiplicities.

In particular

```math
\Lambda\ge H(u,z)/N
```

by $`H(u,z)=\max(au,r_0)/(au,r_0)`$. Thus bounded $`\Lambda`$ occurs on $`o(N^3)`$ remaining triples. Write $`T(u,z)`$ for the product of the positive reduced numerator and denominator of $`|u/z|`$. For $`2^j\le\Lambda<2^{j+1}`$ with j large, discard triples where

```math
\sum_{\ell>j^2,\ \ell\mid T(u,z)}1/\ell> j^{-1/2},
```

where $`\ell`$ ranges over primes. By the weighted bound (5) in the cited chapter the number discarded at j is

```math
O_{M_0}\left(N^3(2^{2j+2}\exp(-j^{3/2}))^{2/5}\right).
```

Indeed $`H(u,z)\le2^{j+1}N`$. This is summable with arbitrarily small tail.

On the other triples the [marked pair calculation](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) gives, for every $`0\le t\le C'\Lambda`$ with fixed $`C'`$,

```math
\sum_{1\le D\le t}P_{\pm D}
  = t\alpha_w\alpha_u+o_{C'}(\Lambda). \tag{6}
```

We spell out the two changes. First, the positive prefix can use the scale $`\Lambda`$ everywhere in the small-prime argument since that argument is a counting estimate on the integers up to $`C'\Lambda`$, independent of the two coefficients. The residues of a lift j modulo g at any fixed D give the exact conditional gcd law, since $`d\mid r_0`$. The determinant transformation is unimodular when the lift variable is treated as a second independent Haar variable at each prime, exactly as there. Reflection does not change any gcd test.

Second, the exceptional-prime bound just proved involves $`T(u,z)`$ in place of $`A B`$. A prime $`\ell`$ dividing $`A B`$ but not $`T(u,z)`$ has $`\nu_\ell(r_0)=\nu_\ell(u)+\nu_\ell(a)`$, with $`\nu_\ell(a)>0`$. Hence $`\ell\mid A`$, $`\ell\nmid B`$ and $`\ell\nmid d`$ by $`(a,b)=1`$. This prime is absent in the first mark and the second has its correct full marginal at every D, since B is a unit and $`\nu_\ell(g)=\nu_\ell(u)`$. Such primes contribute zero discrepancy. At the other primes the original large-prime estimate applies, with total prefix cost $`O_{C'}(\Lambda(j^{-1/2}+\sum_{\ell>j^2}\ell^{-2}))`$. This proves (6) uniformly as $`j\to\infty`$.

Now use partial summation in (4) with (6). The sum over $`D\ne0`$ is

```math
\alpha_w\alpha_u |I_w||I_p||I_u|+o_C(1).
```

The uniform bound of §2 covers all earlier exceptions. First discard the summable tail and bounded scales as above with $`\delta,M_0`$ fixed. Then take $`M_0`$ arbitrarily large and $`\delta`$ arbitrarily small. This proves (2).

## 5. Application

In [Axis pairs](../axis-pairs/README.md#1-statement) replace diffuseness by (1) on the axis list U. For a shifted selection in a single structural layer the same upper bound holds. In the nonzero-level transfer of [Rational planes](../rational-planes/transfer.md#2-transfer-with-the-winner-masks), omit the ordinary compact cutoff altogether. Upon lifting the layer the first coordinates have a common subpower denominator. Use the two shifted roles first in the arithmetic comparison. The nonnegative squares for the two winner marks can be applied irrespective of row order. Remove them by (12) there on the nonzero levels, drop the remaining cuts and use (2) here on this torus directly. The zero-level argument needs no diffuseness on U. The same conclusion for finitely many such layers follows by summing. If a positive selected fraction has zero first coordinate this last step does not cover that fraction.
