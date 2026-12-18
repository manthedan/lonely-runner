# Changes in a count with retained centers

[Main results and proof index](README.md)

As in [the departure estimate](departures.md), take at most $`N`$ different positive integer speeds, of arbitrary height. For each speed $`v`$ retain some centers $`j/v`$, using a function $`f_v(j)\in\{0,1\}`$ of $`\gcd(j,v)`$ nonincreasing under divisibility of this gcd. Require at most one retained interval per real center. In particular we may retain the widest interval at each center. Indeed a smaller speed competes at $`j/v`$ exactly when it is divisible by $`v/\gcd(j,v)`$, and increasing the gcd under divisibility preserves any such competition.

Let $`X(t)`$ count the retained intervals containing $`t`$, using the original length $`\ell_v=2/(Nv)`$ and real lifts. Put

```math
\alpha_v=v^{-1}\sum_{0\le j<v} f_v(j),\qquad
M=\mathbb E X=\frac2N\sum_v\alpha_v.
```

For $`h>0`$ take $`u`$ uniform on $`[h,2h]`$ and $`t`$ independently uniform modulo one. Let $`K`$ count the retained intervals containing exactly one of $`t,t+u`$. Write

```math
S=\sum_v\min(vh,2/N),\qquad
S_f=\sum_v\alpha_v\min(vh,2/N).
```

**Theorem.** For $`0<S\le1`$,

```math
\boxed{\displaystyle
  \mathbb E K(K-1)\ll(S^{1/10000}+N^{-1/10000})S_f.} \tag{1}
```

We always have $`2S_f\le\mathbb E K\le4S_f`$, by integrating two intervals of length $`\min(u,\ell_v)`$ per retained center. The factor $`S_f`$ in (1) permits the retained fractions to be very small.

[The last section](#5-two-consecutive-counts) deduces that if $`M`$ is bounded away from zero then two consecutive values of $`X`$ both have probability bounded away from zero.

## 1. The marks at one displacement

Write $`v=g a,w=g b`$ with $`g=\gcd(v,w)`$ and $`a\le b`$. Put $`\Delta=1/(g ab)`$ and

```math
W(d)=\prod_{p\mid d}(1-p^{-3/4})^{-4}.
```

At center displacement $`n\Delta`$ there are $`g`$ representatives modulo simultaneous integer translation. Let $`P(n)`$ denote the fraction of them with both intervals retained. For an interval $`I\subset[-U,U]`$ with $`U\ge1`$ we have

```math
\sum_{n\in I\cap\mathbb Z,\ n\ne0}P(n)
  \le \min(\alpha_v,\alpha_w)\big(|I|+O(U^{3/4} W(ab))\big).
\tag{2}
```

Indeed impose just the first mark. The numerator $`j`$ of its center is uniform modulo $`v`$ subject to $`bj\equiv -n\bmod a`$, by solving $`ak-bj=n`$. At each $`p^e\Vert a`$ its valuation agrees with that of $`n`$ up to level $`e`$. If both are divisible at this level, the extra digits of $`j`$ up to the valuation of $`v`$ are uniform. At primes not dividing $`a`$ all digits are uniform and the local laws are independent. The first retention probability therefore has the form $`F(\gcd(n,a))`$ for a function on the divisors of $`a`$, nonincreasing under divisibility. Its mean over $`n\bmod a`$ is $`\alpha_v`$, so

```math
F(1)\le \alpha_v a/\varphi(a).
```

By Möbius inversion it is $`\sum_{d\mid a,\,d\mid n}c_d`$ with $`|c_d|\le 2^{\omega(d)}F(1)`$, where $`\omega`$ counts distinct primes. The count of nonzero multiples of $`d`$ in $`I`$ differs from $`|I|/d`$ by $`O(\min(1,U/d))`$. This gives the main term $`|I|\alpha_v`$ with error at most a constant times

```math
U^{3/4}\alpha_v\frac a{\varphi(a)}
\prod_{p\mid a}\left(1+\frac{2p^{-3/4}}{1-p^{-3/4}}\right)
  \le U^{3/4}\alpha_v W(a).
```

The same proof on the other side proves (2). Excluding $`n=0`$ in the estimate for multiples is essential when $`d>U`$.

## 2. A bound for each pair

Keep $`L=\ell_v`$, $`l=\ell_w`$, $`\xi_v=h/L`$, $`x_v=\min(1,\xi_v)`$ and similarly for $`w`$. Set

```math
R=b/N,\qquad q(R)=\min(1,R^{-1/4}).
```

Call the pair eligible if either $`\xi_v\ge1/16`$ or else

```math
|nN-(b\pm a)|\le4\xi_v b
  \quad\text{for some integer }n\ge1
\text{ and one of the two signs}. \tag{3}
```

Denote this condition by $`\mathcal P`$. The contribution to (1) from the two speeds in either order, allowing all assignments of departure and arrival, is at most

```math
\frac{C}{N^2}\min(\alpha_v,\alpha_w)
\big(x_v x_w+x_w W(ab)q(R)\mathbf1_{\mathcal P}\big). \tag{4}
```

Only different centers enter, since the count uses one interval per real center and the factorial product uses distinct intervals. Each contributing displacement has multiplicity $`gP(n)`$.

First suppose $`\xi_v<1/16`$. For opposite assignments the displacement is within $`2h`$ of $`\pm(L+l)/2`$ as in [the pair calculation](departures.md#1-pairs-of-intervals). For two departures or two arrivals it is within $`2h`$ of $`\pm(L-l)/2`$, by subtracting endpoint positions. Taking absolute values gives (3), hence $`b\ge N/3`$. In units of $`\Delta`$ the displacements lie in a bounded number of intervals of lengths at most $`8\xi_v R`$ inside $`[-3R,3R]`$. Each overlap length is at most $`2x_w l`$. Since $`g l=2/(N^2 R)`$, applying (2) with $`U=3R`$ gives (4).

Now let $`\xi_v\ge1/16`$. For two departures or two arrivals the displacements have size at most $`L`$ and the overlap is at most $`l`$. For opposite assignments the corresponding bounds are $`3L`$ and $`l`$ when $`h\le L`$, or $`3h`$ and $`Ll/h`$ for the averaged overlap when $`h>L`$. Take $`z=1`$ for equal assignments and $`z=\max(1,h/L)`$ for opposite assignments. Thus the support is $`|n|\le6Rz`$ and the averaged kernel is at most $`l/z`$. If any nonzero displacement occurs then $`6Rz\ge1`$. Apply (2) with $`U=6Rz`$ and use $`(Rz)^{-1/4}\ll q(R)`$. Since $`x_w\ge x_v\ge1/16`$, this again gives (4).

## 3. The two unmarked sums

Take any sublist $`V'`$ with $`s=2\sum_{v\in V'} x_v/N\le1`$ and write $`T=\min(N,1/s)^{1/1000}`$ when $`s>0`$. All pairs in this section range over $`v,w\in V'`$, $`v\le w`$. We show

```math
\begin{aligned}
  U_0&=\frac1{N^2}\sum x_w q(R)\mathbf1_{\mathcal P}
    \ll s T^{-1/4},\\
  U_2&=\frac1{N^2}\sum x_w q(R) W(ab)^2
    \ll s (1+\log T)^{1/20}.
\end{aligned}\tag{5}
```

For $`U_0`$, the terms with $`\xi_v\ge1/16`$ cost $`O(s^2)`$. Those with $`R>T`$ cost $`O(s T^{-1/4})`$ by $`q(R)`$. For all remaining pairs the sum without $`q(R)`$ is $`O(s/T)`$ by [the dyadic block calculation](departures.md#3-reducing-to-a-pair-of-scales) and [the rectangle count](departures.md#4-the-boundary-condition-inside-a-rectangle), also for the difference sign. In fact $`b\ge N/3`$ in both cases. On fixing $`n,r,k`$ and the smaller of $`s',j`$ in the representation $`a=F_1rk,\ b=F_2 j s'`$, the same interval length bound holds for the larger factor whether $`F_1rk`$ is added or subtracted. All other steps use just $`b\le TN`$.

For $`U_2`$ take dyadic blocks $`X\le\xi_v<2X`$, $`Y\le\xi_w<2Y`$ with $`X\le Y`$. Write $`m_X,m_Y`$ for their speed counts, $`a_X=m_X/N`$ and $`b_Y=\min(1,Y)m_Y/N`$. For $`A\ge1`$ restrict to $`R\le A`$. For any $`\Omega\ge1`$ the edges in the block having $`W(ab)\ge\Omega`$ satisfy

```math
ab/W(ab)^{20000}\le
  2A^2N^2(X/Y)\Omega^{-20000}.
```

Thus the [weighted graph bound (P4)](../period-grid/power.md#1-reduced-prime-factors) gives an edge count

```math
\ll A^{4/5}N^{4/5}(X/Y)^{2/5}
(m_Xm_Y)^{3/5}\Omega^{-8000}.
```

As in the unweighted graph bound, its proof is independent of any upper bound on speed size. Summing on dyadic $`\Omega`$ bounds $`\sum W(ab)^{16}`$ over the block with $`R\le A`$ by this expression with $`\Omega=1`$. By Hölder, using this bound to power $`1/8`$ and $`(m_Xm_Y)^{7/8}`$, we get

```math
\frac1{N^2}\sum_{\text{block},\,R\le A} x_w W(ab)^2
  \ll A^{1/10} X^{1/20} a_X^{19/20}
b_Y^{19/20}\max(1,Y)^{-1/20}. \tag{6}
```

Summing the corresponding contributions to $`U_2`$ for $`R\le1`$ and for $`A/2<R\le A`$ with dyadic $`A>1`$ costs only a constant, since $`q(R)\ll A^{-1/4}`$ on each of the latter ranges.

For $`X<1`$, summing the first pair of factors $`X^{1/20} a_X^{19/20}`$ gives $`O(s^{1/20})`$ by $`a_X\le\min(1,s/X)`$. The sum of $`b_Y^{19/20}\max(1,Y)^{-1/20}`$ over all $`Y`$ is $`O(s^{19/20}(1+\log T)^{1/20})`$. Indeed use $`b_Y\le Y`$ below $`s`$ and $`b_Y\le s`$ above one. Between these bounds there are $`O(1+\log T)`$ nonempty intervals since $`Y\le Ns`$ when $`Y\le1`$ is nonempty. Use Hölder and $`\sum b_Y\le s/2`$. For $`1\le X\le Y`$ fix $`Y/X`$ and use Cauchy on the $`19/20`$ powers. This gives $`O(s^{19/10})`$ since each sum of the $`19/10`$ powers is $`O(s^{19/10})`$. Sum the remaining geometric factor $`(X/Y)^{1/20}`$. This proves (5).

## 4. Integrating the retained fractions

By Cauchy and (5),

```math
\frac1{N^2}\sum_{v\le w\in V'}
x_w q(R) W(ab)\mathbf1_{\mathcal P}
  \le \sqrt{U_0 U_2}
  \ll s T^{-1/10}.
```

The normalized sum of $`x_v x_w`$ is $`O(s^2)`$, which fits the same bound.

In (4) write

```math
\min(\alpha_v,\alpha_w)
  =\int_0^1\mathbf1_{\alpha_v\ge t}\mathbf1_{\alpha_w\ge t}\,dt.
```

At level $`t`$ take $`V'=\{v:\alpha_v\ge t\}`$. Its parameter $`s`$ is at most $`S`$, and $`\int_0^1s\,dt=S_f`$. For nonempty levels $`T^{-1/10}\le S^{1/10000}+N^{-1/10000}`$. This proves (1).

## 5. Two consecutive counts

**Corollary.** For every $`m>0`$ there are constants $`\delta_m>0`$ and $`J_m`$ such that, for all sufficiently large $`N`$, if $`M\ge m`$ then there is an integer $`0\le j<J_m`$ with

```math
\Pr(X=j)\ge\delta_m,\qquad
\Pr(X=j+1)\ge\delta_m.
```

We may suppose $`m\le2`$. Choose $`0<s<m/4`$ sufficiently small that (1) whenever $`S=s`$ gives $`\mathbb E K(K-1)\le S_f`$ for large $`N`$. Put $`\lambda_0=m/4`$ and $`\lambda_{i+1}=s\lambda_i/16`$. Among the first $`\lceil8/s\rceil`$ bands $`[\lambda_{i+1},\lambda_i)`$ there is one containing at most $`sN/8`$ of the fractions $`\alpha_v`$.

Omit all speeds with $`\alpha_v<\lambda_{i+1}`$ and leave the masks on all remaining speeds unchanged. The expected count lost is at most $`2\lambda_{i+1}`$. The remaining list has total raw mass at least $`m-2\lambda_{i+1}>s`$, so take $`h`$ such that $`S=s`$ on it by continuity. Its parameter $`S_f`$ is at least $`3s\lambda_i/4`$ since the speeds in the chosen band contribute at most $`s/4`$ to $`S`$. For the changes counted on this list,

```math
\Pr(K=1)\ge\mathbb E K-\mathbb E K(K-1)
  \ge S_f\ge 3s\lambda_i/4.
```

Whenever $`K=1`$ the new count differs by one between the two times. Both times are uniform, so the original count differs by one with probability at least

```math
3s\lambda_i/4-4\lambda_{i+1}=s\lambda_i/2.
```

This has a positive lower bound depending only on $`m`$. By $`M\le2`$ and Markov, we may also impose that both counts are at most a fixed $`J_m`$ while preserving half this lower bound. One of the $`2J_m`$ ordered consecutive pairs therefore occurs with probability bounded below. Its two marginals prove the assertion.
