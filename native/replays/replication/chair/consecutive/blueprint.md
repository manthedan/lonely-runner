# Consecutive deletions force a different optimizer

Research draft for hostile review. The result solves a second-order optimization for the [terminal interval](../farey/blueprint.md). The normalization below is a logarithmic factor finer than that paper's leading scale. The contrast with [even gaps](../beyond/blueprint.md) comes from times at which two original speeds fail together. See [the inequalities](bounds.md) and [comparisons and checks](sources.md).

## D1. Unbounded insertion theorem

Let $`N,m`$ be integers with $`m\to\infty,\ m=o(N)`$, and Q any positive integer. Delete **all** $`Q q_i,\ q_i=N-i,\ 1\le i\le m`$, from $`Q[1,N-1]`$. Insert m distinct positive integers outside the original progression, of unrestricted height. The resulting V has $`N-1`$ speeds. Write $`p_N(V)`$ for the length of times modulo one clearing all speeds strictly at radius $`1/N`$. Then uniformly in Q

```math
\inf_V p_N(V)=
  \left(\frac{4}{\pi^2}(\log 2-1/2)+o(1)\right)\frac{m^2}{N^2}. \tag{8}
```

In particular there is strict clearance on every sequence in the statement. Reinstating deleted speeds is excluded. With that permission the original progression would have zero strict length.

Let $`V_2`$ insert $`2Q q_i`$ at each i. It realizes (8) asymptotically. Put $`E=\{i:2Q q_i\notin V\}`$. A sequence is within $`o(m^2/N^2)`$ of the infimum **if and only if** $`|E|=o(m)`$ and $`\sum_{i\in E}C_{q_i}=o(m^2/N^2)`$, with the C of [A3](../beyond/blueprint.md) using lower endpoint i and numerator i in place of $`2i`$. This also shows that all but $`o(m)`$ replacements must be multiples of Q. The statement allows a single exceptional row to be expensive.

## D2. Two orientations

First fix T and assume that one $`t_i q_i`$ in Q units is inserted per site, $`2\le t_i\le T`$. Take $`P=N^2p_N/(2m^2)`$. Use [X2–3](../switch/blueprint.md), which apply to this menu by considering every common multiplier. Below we give the cells in units of $`m^2P`$. Write $`x=Qt\bmod1=(h+z/N)/q_l`$ on the positive side for l, with $`hF=-1\bmod q_l,\ l\le F<N`$. We count both reflected signs.

1. A single original failure at l has $`0<z<l/F,\ (F,q_l)=1`$. Put $`\Delta=F`$.
2. A pair of original failures at $`e<l`$ has $`F=q_e,\ (q_e,q_l)=1`$ and $`l/F<z<1`$. Take **the right index l positive**, using reflection for the other orientation. Put $`\Delta=l-e`$. Thus $`(\Delta,q_l)=1`$, and the negative error at e in units of $`1/N`$ is $`(N-q_ez)/q_l=1-z+O(m/N)`$. Each unordered coprime pair occurs once in this convention, already including both signs.

The weight in each case is $`N\,dz/q_l`$. The own tests require $`z>1/t_l`$ and, in the pair case, $`z<1-1/t_e+O_T(m/N)`$. All other attackers i require

```math
j\Delta=t_i(l-i),\quad 0<j<t_i,\quad
(j-1)/t_i\le z\le(j+1)/t_i, \tag{9}
```

up to $`O_T(m/N)`$ in the endpoints, by X3. Here $`i<l`$ and in a pair $`e<i<l`$. There are $`O_T(m^2)`$ relevant cells and contacts because $`F\le Tl`$ on singles and (9) gives at most T possibilities per ordered index pair in each orientation. Consequently one may use the displayed limiting endpoints, replace the lower pair endpoint by zero and replace the weight by $`dz`$, with error $`o_T(1)`$ in P uniformly over all assignments. Equalities involving just one F per l also cost $`o(1)`$ after normalization.

## D3. The all-double baseline

The pair cells have zero leading length for the doubles. In singles $`l\le F<2l,\ z>1/2`$, an even F is blocked by $`i=l-F/2`$ with $`j=1`$, while an odd F has no such row. The leading baseline is therefore all odd F on these singles, weighted by $`l/F-1/2`$. Put

```math
W_i=\prod_{3\le p\le 10m,\ p\mid q_i}(1-1/p),\qquad
\beta_i(B)=\prod_{3\le p\le B,\ p\nmid q_i}(1-1/p)
```

over primes. The density of odd units against $`q_i`$ is $`W_i/2`$ in the averaged sense of [A4](../beyond/blueprint.md), now with $`q_i=N-i`$. Thus $`P(V_2)\to 2(\log 2-1/2)/\pi^2`$, since the mean of W against a test function on $`i/m`$ is $`\prod_{p\ge3}(1-p^{-2})=8/\pi^2`$ times the integral.

## D4. Intervals to reserve

We count only cells with **odd** $`\Delta`$. At site i with $`t_i>2`$ let d be its odd part when that is greater than 1, and set $`d=3`$ for powers of two. Reserve the following new intervals in addition to the baseline.

* In the single cells at i, take $`1/d<z<1/2`$ subject to $`z<i/F`$.
* In pairs containing i, take the same interval in its own coordinate, z at the right endpoint and $`1-z`$ at the left. There is no single-cell cap here.

Both choices are feasible for the endpoints since $`t_i\ge d`$ and the opposite endpoint test costs at most one half. They are disjoint even if both endpoints change. For own coordinates between $`1/3`$ and $`1/2`$, require also $`(\Delta,3\cdot5\cdot7)=1`$. For those below $`1/3`$, require coprimality with every odd prime through 113. No extra prime restrictions apply to the baseline.

The price unit for site i is $`m W_i\beta_i(7)/2`$ in $`m^2P`$. At fixed T the reserved gain before interference, divided by this unit on main terms only, is at least

```math
A_d+B_d y,\quad y=i/m,\quad A_d=1/6+(1/3-1/d)/2,
  \quad B_d=\log(3/2)-1/6+\tfrac12(\log(d/3)+1/d-1/3). \tag{10}
```

In fact, for the pair contribution the interval lengths multiply the number of eligible differences to either side, whose unfiltered counts sum to $`m-1`$. For singles integrate $`(i/F-1/d)_+-(i/F-1/2)_+`$ starting at $`F=i`$, split at the analogous $`1/3`$ cutoff. This gives the logarithms in (10). Both calculations use $`\beta_i(113)/\beta_i(7)\ge\prod_{11\le p\le113}(1-1/p)>1/2`$, tested exactly.

## D5. All contacts made by one source

The same arithmetic that produces a baseline loss on one side of a boundary produces a pair loss on the other. Since $`\Delta`$ is odd, (9) forces the whole power of two dividing $`t_i`$ to divide j as well. Divide both by that power. The hit interval only grows. Thus a pure power of two has no outgoing charge and otherwise we need only treat the odd part d.

For $`1\le j<d`$ reduce $`j/d=u/v=a`$, so $`v`$ is odd. Then

```math
l-i=u h',\qquad \Delta=v h',\qquad h'\ {\mathrm{odd}},\qquad
(h',q_i)=1,\quad(v,q_l)=1.
```

Use $`w=(l-i)/m`$ in $`(0,1-y]`$ and the z band $`L=(j-1)/d,\ U=(j+1)/d`$. A **single** cell has $`w>ay/(1-a)`$ and $`z<a+ay/w`$. A **pair** cell has $`w<ay/(1-a)`$, since its other index is $`l-\Delta>0`$, and admits the entire z band for an upper bound on interference. The equality corresponds to $`F=l`$ on a single, negligible as in D2.

For a given z, the total w-width is

```math
C(z)=\min(1-y,ay/(z-a))\quad(z>a),\qquad C(z)=1-y\quad(z\le a).
```

The pair width is $`D=\min(1-y,ay/(1-a))`$ and the single width $`C(z)-D`$. Dividing by the same price unit as (10), the possible baseline loss has density in w at most $`b_v/u`$, where

```math
b_v=\prod_{p\in\{3,5,7\},\,p\nmid v}p/(p-1).
```

Indeed h' must be odd and prime to $`q_i`$. At a prime $`p\mid v,\ p\nmid q_i`$ one additional class of h' is forbidden by $`(v,q_l)=1`$ since $`(u,v)=1`$. Keep just those primes among 3,5,7 and divide by $`\beta_i(7)`$. On reserved losses the density bound is $`1/u`$, by imposing just the same small prime exclusions as in the price unit. Such losses are impossible when $`v`$ shares a prime with the required product.

## D6. Quantifiers in the counts

All single-site formulas have additive errors bounded by $`m e_{i,T}`$ before division by the price unit, with $`\sum_i e_{i,T}=o_T(m)`$. At a fixed prime cutoff above $`113+2T`$, count h' in intervals by residues, and use partial summation against the bounded piecewise monotone length functions. One may equivalently count at each fixed z and then integrate the uniform interval errors. For the upper estimates one may drop large-prime exclusions. For the lower estimates and baseline, the error in imposing the large primes is bounded by the sum of $`(1+m/p)(1+O_T(m)/p)`$ over primes from the cutoff to $`O_T(m)`$, since the tested $`\Delta`$ or F is small. Divide by $`m^2`$, send m and then the cutoff to infinity. The W weights change in mean by a vanishing amount by the same proof as A4. We make no relative assertion at an individual index.

## D7. Net gain for every non-double

[The inequalities](bounds.md) give at most $`A_d+B_d y-1/1000`$ for the sum of all possible outgoing losses, even counting overlaps. Thus every non-double has positive net gain in strict length relative to the baseline, at least $`1/1000`$ times its price unit on main terms. The total comparison is

```math
P(V)\ge P(V_2)+\frac1{2000m}\sum_{i:t_i>2} W_i\beta_i(7)-o_T(1).
```

This also holds for powers of two since (10) is positive and no outgoing contact occurs. By bounded mean of $`-\log W_i`$ and $`\beta_i(7)\ge16/35`$, a fixed positive fraction costs a positive amount independent of T.

## D8. Remove the menu

Use [A3–7](../beyond/blueprint.md) with these explicit modifications. Single-cell central cost uses depth i rather than $`2i`$, so (3) has $`y_i W_i`$ replaced by $`y_i\varphi_{\le 10m}(q_i)/q_i`$, meaning $`y_i\prod_{p\le10m,p\mid q_i}(1-1/p)`$, since F need not be odd for this step. This is bounded below by $`y_i W_i/2`$. The proof of bounded partner counts needs only singles. The charge for all nonzero residuals at a given q still applies on $`0<z<1`$, including pair cells. At marked sites a remaining central contact requires $`a/q_i\le Tb`$ and either $`F<Ti`$ on singles or at most m other labels F on pairs, so the same $`O_T(mk/N^2)`$ estimate holds. Pairs touching any of j discarded sites have total length $`O(jm/N^2)`$ since each pair gives at most one reflected pair of intervals of weight $`O(N^{-2})`$. Apply (4) and D7, then the exceptional-price comparison in A7 with this same pair bound. This proves D1 without a hypothesis on Q or on the sizes of the insertions.
