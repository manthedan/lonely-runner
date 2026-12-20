# Choosing a list and its frequencies

[Main results and proof index](README.md)

We enlarge the range of [Cluster Heights, Proposition 2](../cluster-heights/samples.md). Use either of the new lines of [the table](README.md#1-the-enlarged-range) and suppress role indices. Put $`Y=Nh`$. Say a sublist $`V`$ is saturated if there are time sets of measure $`\gtrsim L/(NA^2)`$ on which its own count after the specified deletion is $`\gtrsim N/L`$.

Argue by contradiction on a sequence on which the initial list is saturated and no centered progression of rank at most two and volume $`\lesssim N`$ contains $`\gtrsim N`$ labels, even on a subsequence. As there, such failure can be taken at a fixed positive exponent tolerance. In particular no translated arithmetic progression of length $`\lesssim N`$ contains $`\gtrsim N`$ labels. Each saturated sublist has $`\gtrsim N`$ labels by the [raw tail estimate](../raw-center-tail/tail.md#1-statement), so we may assume $`[h]>0`$.

## 1. The samples

For any saturated sublist $`V`$, take a fixed $`0<\omega<\epsilon/20`$ and $`P=N^\omega`$. Write $`e(t)=\exp(2\pi i t)`$ and

```math
F_V(u)=N^{-1}\sum_{v\in V}e(u v).
```

The proof in [Cluster Heights, Samples §§1–3](../cluster-heights/samples.md#1-projection-by-two-primes) through the selection of the second samples still applies. Here are the scale checks.

* The projection uses polynomial heights, two separated prime scales and $`A\ge N^\epsilon`$. It gives the conclusion directly for $`[L]=0`$ by the centered row inverse. Thus assume $`[L]>0`$.
* The assignment bound in Samples §2 takes $`[L]<1/2`$, absence of a dense translated progression, and polynomial heights with $`[h]>0`$. For the graph conclusion use [Branch Parity, Lemma 3](../branch-parity/README.md#2-graph-form) with $`n=5,6`$. The respective bounds on $`[h]`$ are $`11/14,20/17`$ and the strict bounds on $`[L]`$ are $`5/14,6/17`$.

Thus there are $`\asymp_* h`$ points $`u\in[0,1)`$ spaced by $`\gg1/Y`$ on the circle with $`|F_V(u)|\gtrsim1`$. At each there are $`\gtrsim L^2`$ distinct settings $`(m,j\bmod m)`$ with positive $`m\asymp_* L`$. Each setting has an extra test $`(p,a,b)`$ with $`p\in[P,2P]`$ prime, $`a=1+\nu_p(m)`$, $`b\bmod p^a`$. For $`\gtrsim N/L`$ integer vectors $`x=(v,n)`$ at this setting,

```math
v\in V,\quad |n-u v|\le R,\quad
n+jv\equiv0\bmod m,\quad n+bv\equiv0\bmod p^a,\quad p\nmid v, \tag{1}
```

where $`1\le R\lesssim1`$ is common. Indeed this is the opening identity of [Samples §4](../cluster-heights/samples.md#4-extra-congruences) at the preimage corresponding to the setting. Remove every $`m`$ divisible by the square of any prime in $`[P,2P]`$, costing $`\lesssim L^2/P`$ settings by counting multiples. Thus $`a\le2`$.

## 2. Additive growth

Every saturated sublist has additive energy $`\gtrsim N^3`$. Indeed, each of the $`\gtrsim h`$ large values in §1 persists on a disjoint interval of length $`\gtrsim 1/Y`$ by $`|F'_V|\ll Y`$. Hence $`\int|F_V|^4\gtrsim h/Y=1/N`$, as required. By the [additive energy lemma](../common-residues/tools.md#3-additive-energy) there is a subset $`V_0`$ with $`|V_0|\gtrsim N`$, $`|V_0+V_0|\lesssim N`$.

We can arrange saturation and this growth bound on the same list. For any fixed $`\lambda>0`$ successively remove pieces with at least $`N^{1-\lambda}`$ labels and sumset size at most $`N^{1+\lambda}`$ while possible. The remainder has

```math
\Pr\{ T_{\mathrm{rem}}\ge N^{-\delta}N/L\}\le N^{-\delta}L/(NA^2)
```

for some fixed $`\delta>0`$ eventually, by the preceding paragraph applied on a violating subsequence with $`\delta\downarrow0`$. As in [Cluster Heights, Boxes §1](../cluster-heights/boxes.md#1-fixed-pieces), let $`\lambda`$ decrease sufficiently slowly so both losses from the remainder are negligible.

More explicitly, whenever a saturated list is partitioned into subpower many pieces, at least one piece is saturated with its own deletion, allowing the piece to vary with $`N`$. Indeed, outside a set of negligible measure compared to the saturation event, the second largest center has at most $`N^{1-1/25}/L`$ hits by the estimate in Boxes §1. Its ratio of exceptional measure to $`L/(N A^2)`$ is $`\lesssim L N^{4/25}/N`$, independently of $`h`$. Thus the sum of the counts on the pieces with their own deletions loses at most $`N^{1-1/25}/L`$ per piece against the full count. This proves the claim by pigeonholing and also allows the negligible remainder above to be ignored.

Hence take the saturated $`V`$ itself with $`|V+V|\lesssim N`$. All fixed signed sumsets $`U=rV-sV`$ have size $`\lesssim N`$ by the [small sumset bounds](../common-residues/tools.md#2-small-sumsets). None contains $`\gtrsim N`$ labels on a translated arithmetic progression of length $`\lesssim N`$. Indeed if $`W`$ is such a set of labels then $`|V+W|\lesssim N`$, and a maximal disjoint family of translates $`v+W`$ for $`v\in V`$ covers $`V`$ by $`\lesssim1`$ translates of $`W-W`$ upon enlargement. This would give the prohibited progression in $`V`$.

## 3. Large common divisors

We will need a uniform statement, before choosing $`\omega`$. For a nonzero integer pair $`(x,y)`$ call $`\gcd(x,y)`$ its content.

**Lemma 2.** Fix $`\eta>0`$ and a signed sumset $`U`$ as in §2. There is a $`\delta>0`$ such that, in any family of points $`u\in[0,1)`$ spaced by at least $`1/Y`$ on the circle and satisfying $`|F_V(u)|\ge N^{-\delta}`$, at most $`h N^{-\delta}`$ points have more than $`N^{1-\delta}`$ pairs of the form

```math
x\in U,\quad x\ne0,\quad y\in\mathbb Z,\quad
|y-u x|\le N^\delta,\quad \gcd(x,y)\ge N^\eta. \tag{2}
```

Suppose otherwise and take $`\delta\downarrow0`$ along a violating subsequence. We obtain $`\gtrsim h`$ separated points with $`|F_V(u)|\gtrsim1`$ and $`\gtrsim N`$ such pairs at each. There are $`\lesssim h`$ such points by Parseval and the derivative bound. We give the details of the adaptation of [Joint Large Values, Content §§2–3](../joint-large-values/content.md#2-a-bound-on-the-content-scale) to $`U`$.

First, the second sample path test in [Cluster Heights, Samples §3](../cluster-heights/samples.md#3-at-the-large-values) applies to these points and to any restriction still of size $`\gtrsim h`$. Indeed its inputs are the separation, the large values of $`F_V`$ and absence of dense translated progressions in $`V`$. It uses $`K^3/X^2=h/N^2`$ with $`K=h,X=Y`$ and the path comparison is given there for all $`h\le N^{1-\epsilon}`$ up to subpowers. In particular it forbids, for some $`N^\eta\le c\lesssim h`$, having $`\gtrsim c`$ multipliers $`d\asymp_*c`$ per point with all the $`d u`$ in a total of $`\lesssim h`$ bins of width comparable to $`c/Y`$.

Keep $`\gtrsim h`$ points each with $`\gtrsim N`$ pairs in common dyadic ranges $`|x|\asymp Y_0`$, $`\gcd(x,y)\asymp C`$, where $`Y_0\lesssim Y`$. Use at each $`u`$ a line through a shortest nonzero integer vector for the norm of the symmetric parallelogram

```math
|x|\le 2Y_0,\qquad |y-u x|\le N^\delta.
```

If $`\gtrsim h`$ points each have $`\gtrsim N`$ pairs on that line, write $`(q,b)`$ for the primitive generator with $`q>0`$. Then $`q\lesssim Y_0/N`$ and $`|u-b/q|\lesssim 1/Y_0`$. Only $`\lesssim1`$ denominators are possible by the divisor bound on $`U\setminus\{0\}`$, and each fraction takes $`\lesssim Y/Y_0`$ of the points by spacing. Thus some $`q\gtrsim hY_0/Y`$, so the corresponding multiples in $`[-2Y_0,2Y_0]`$ form a prohibited progression in $`U`$.

Hence retain $`\gtrsim N`$ pairs off the line at each of $`\gtrsim h`$ points. For each content $`c\asymp C`$, divide by $`c`$. If such a pair occurs, the divided parallelogram also contains a shortest vector on the line, so triangulation with its integer points bounds their number by $`\lesssim Y_0/c^2`$. Therefore $`N\lesssim Y_0/C`$ and $`C\lesssim h`$.

Write $`U_c=\{x\in U:x\ne0,\ c\mid x\}`$. We have $`\sum_{c\asymp C}|U_c|\lesssim N`$ by divisors. As in Content §3, some $`c\ge N^\eta`$ with $`|U_c|\gtrsim N/C`$ has

```math
\#\{x\in U_c:\|ux/c\|\le N^\delta/c\}
\gtrsim |U_c|
```

at $`\gtrsim h`$ points. This follows by summing over all $`u,c`$ since each $`x`$ admits only $`\lesssim1`$ values of $`y`$ per point. At each such $`u`$, a Fejér kernel of length $`\lfloor c/(8N^\delta)\rfloor`$ gives $`\gtrsim c`$ multipliers $`d\asymp_*c`$ with

```math
\left||U_c|^{-1}\sum_{x\in U_c}e(d u x/c)\right|\gtrsim1.
```

All these $`d u`$ lie in $`\lesssim (Y/c)/|U_c|\lesssim h`$ bins of width comparable to $`c/Y`$ by Parseval and the derivative estimate. This violates the path test and proves the lemma.
