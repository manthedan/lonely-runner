# When the points and the affine functions are integral

[Main results and proof index](README.md)

This gives an application of [the direction theorem](README.md#1-a-concentration-theorem) and its dual. For sets $`X,A\subset\mathbb Z`$ write $`XA=\{xa:x\in X,\ a\in A\}`$. Use the scales $`Y,r`$ and the convention on subpower factors from that theorem. Put $`M=Yr`$.

## 1. Product sets

Consider $`\lesssim rM`$ points $`(x,y)`$ and $`\lesssim YM`$ lines $`y=ax+b`$ with $`x,y,a,b`$ integral and of size $`Y^{O(1)}`$. Suppose we have marked $`\gtrsim M^2`$ incidences, arbitrarily.

**Proposition.** After the coordinate changes

```math
u=x-x_0,\qquad z=y-a_0(x-x_0),\qquad
v=a-a_0,\qquad w=b+a x_0, \tag{1}
```

for integers $`x_0,a_0`$, we can retain $`\gtrsim M^2`$ marked incidences $`z=uv+w`$ in sets

```math
(u,z)\in X\times Q,\qquad (v,w)\in A\times Q,
  \qquad XA\subseteq Q.
```

The sets have polynomially bounded integer elements and satisfy

```math
|X|\asymp r,\quad |A|\asymp Y,\quad |Q|\asymp M,\qquad
|X+X|\lesssim r,\quad |A+A|\lesssim Y,\quad |Q+Q|\lesssim M. \tag{2}
```

In particular, they fit inside the complete incidence construction with points $`X\times(Q+Q)`$ and lines $`z=v u+w`$ for $`(v,w)\in A\times Q`$, by adjoining zero to $`Q`$ if needed. Conversely any such three sets with $`XA\subseteq Q`$ and (2) give a construction on these scales. Every line meets the point set at each first coordinate in $`X`$.

Moreover all but $`o(1)`$ of the original marks as a fraction of the total can be covered by subpower many such constructions with separate changes (1). To see this consequence, for each $`\tau>0`$ allow $`Y^{\pm\tau}`$ factors in the outputs and require at least $`M^2Y^{-\tau}`$ retained marks. The proposition gives this uniformly whenever there are at least $`M^2Y^{-\eta}`$ input marks for some sufficiently small fixed $`\eta>0`$, for the original sets and all choices of marks. Otherwise a contradicting sequence could be taken with $`\eta\to0`$. Extract and remove the retained marks repeatedly. The number of steps is $`\lesssim Y^\tau`$ by the point-line bound. For fixed $`\tau`$ the remaining fraction tends to zero. Now take $`\tau`$ to zero sufficiently slowly.

## 2. Two directions and two fixed coordinates

Apply the direction theorem first to the given configuration and second to its dual, where $`(a,b)`$ is a point and $`b=-x a+y`$ is a line. In the dual interchange $`Y`$ and $`r`$, which have comparable logarithms. All hypotheses still hold with adjusted fixed constants. The conclusions apply to the marked incidences since the exceptional counts in the theorem save fixed powers even among all incidences. After discarding a negligible fraction of marks, there are $`\lesssim r`$ first coordinates $`x`$ and $`\lesssim Y`$ slopes $`a`$.

We may also require that for every such $`x`$ the fiber of points has size $`\lesssim M`$. Indeed there are arbitrarily few first coordinates as a subpower fraction of $`r`$ with fiber size exceeding a sufficiently large subpower multiple of $`M`$. Each costs at most the number of lines in marks. Likewise require $`\lesssim M`$ lines at every slope.

For every marked point $`p=(x,y)`$ and every first coordinate $`x_0`$ let $`g(p,x_0)`$ be the number of its marked lines that have a mark at first coordinate $`x_0`$. Summing counts the squares of line degrees. Consequently

```math
\sum_{p,x_0}g(p,x_0)\gtrsim rM^2,\qquad
\sum_{p,x_0}g(p,x_0)^2\gtrsim M^3,
```

using Cauchy first on $`\lesssim YM`$ lines and then on $`\lesssim r^2M`$ pairs $`(p,x_0)`$. The contribution to the second sum from choosing the same line twice is $`\lesssim rM^2`$ since every line meets at most $`\lesssim r`$ fibers. The part with $`x=x_0`$ is $`\lesssim YM^2`$ by the slope count. Both are negligible.

For distinct lines of slopes $`a,a_0`$ counted together at $`p,x_0`$, their two ordinates at $`x_0`$ are $`w,z`$ respectively in (1). Fix $`x_0,a_0`$ retaining $`\gtrsim M^2`$ choices by averaging. Thus

```math
z-w=(x-x_0)(a-a_0)=uv\ne0. \tag{3}
```

All choices of $`(u,v)`$ for fixed $`z,w`$ number at most a subpower by the divisor bound. Each choice fixes the entire arrangement of this pair of lines and the marked point $`p`$.

Join the two ordinates $`z,w`$ in a bipartite graph. Each side has size $`\lesssim M`$, and there are $`\gtrsim M^2`$ edges with $`\lesssim M`$ distinct differences by (3). By [the walk argument](../slope-kakeya/adjacent.md#3-two-sets-with-small-difference-sets) for edge values $`z-w`$, restrict to sets $`Z,W`$ of size $`\asymp M`$, retaining $`\gtrsim M^2`$ edges and satisfying

```math
|Z-Z|,\ |W-W|,\ |Z-W|\lesssim M.
```

In particular $`D=Z-W`$ has $`|D-D|\lesssim M`$. Indeed $`W`$ is covered by subpower many translates of $`Z-Z`$ and every fixed sum and difference of $`Z`$ has size $`\lesssim M`$ by [the covering and sumset bounds](../slope-kakeya/reciprocal.md#4-passing-to-sumsets).

## 3. Differences of the factors

For each retained edge keep one realization in (3) and hence its incidence at $`p`$ on the line of slope $`a`$. Distinct edges give distinct such incidences by (1). Group them by $`(u,v)`$, giving at most $`\lesssim M`$ possibilities. Each group has size at most $`|W|\lesssim M`$. Thus we have a graph $`\Gamma`$ between sets $`U,V`$ of nonzero integers of sizes $`\asymp r,\asymp Y`$, with $`\gtrsim M`$ edges each representing $`\gtrsim M`$ incidences, and with $`uv\in D`$ on every edge.

Here is an elementary observation on this graph. Take all differences $`u-u'`$ over pairs having at least a sufficiently slowly decreasing subpower fraction of $`Y`$ common neighbors. The set $`D_U`$ of such differences has size $`\lesssim r`$. Indeed for each nonzero difference choose one realizing pair. Each common neighbor $`v`$ gives

```math
(u-u')v\in D-D.
```

There are subpower many representations of any one nonzero value by a difference and a neighbor by the integer divisor bound. Since $`|D-D|\lesssim M`$, the claim follows. Similarly differences of pairs in $`V`$ with $`\gtrsim r`$ common neighbors form a set $`D_V`$ of size $`\lesssim Y`$. These bounds hold for any choices of subpower thresholds.

We now choose $`X\subset U`$ and $`A\subset A^+\subset V`$ of sizes $`\asymp r,\asymp Y`$ on the respective sides, retaining $`\gtrsim M`$ edges between $`X`$ and $`A`$. We require

```math
|X+X|\lesssim r,\qquad |A+A^+|\lesssim Y \tag{4}
```

and, for every $`u\in X,v\in A`$, at least $`\gtrsim M`$ walks of length three joining them in $`\Gamma`$ with middle vertices $`v'\in A^+,u'\in X`$.

First remove $`u`$ of degree below a sufficiently small subpower multiple of $`Y`$, keeping $`\gtrsim M`$ edges. Call a pair of remaining first vertices bad if it has fewer than $`Y^{1-\sigma}`$ common neighbors, with $`\sigma>0`$ small and fixed temporarily. The neighborhood of a uniform second vertex has expected size $`\gtrsim r`$ and contains in expectation $`\lesssim r^2 Y^{-\sigma}`$ ordered bad pairs. Hence some neighborhood has size $`\gtrsim r`$ and fewer than $`r^2Y^{-\sigma/2}`$ bad pairs. Remove members bad with more than $`rY^{-\sigma/4}`$ others there. This leaves $`X`$ of size $`\asymp r`$ and degree sum $`\gtrsim M`$. Define $`A,A^+`$ by the respective degree thresholds $`rY^{-\sigma/8},rY^{-2\sigma}`$ into $`X`$. Discarding edges outside $`X\times A`$ for the incidence count costs negligibly among the edges from $`X`$.

Take $`\sigma\downarrow0`$ sufficiently slowly so that the displayed losses in powers of $`Y^\sigma`$ dominate all prior subpower losses. At these thresholds an element of $`X`$ has $`\gtrsim r`$ good partners among the neighbors in $`X`$ of each $`v\in A`$. This gives the following consequences.

* Any two vertices in $`X`$ have $`\gtrsim r`$ intermediates in $`X`$ good with both. Thus every difference in $`X-X`$ has $`\gtrsim r`$ representations as a sum of two differences in $`D_U`$. Distinct intermediates give distinct representations for fixed endpoints. Hence $`|X-X|\lesssim r`$.
* For $`v\in A,v'\in A^+`$ choose a neighbor in $`X`$ of $`v'`$ and then a neighbor in $`X`$ of $`v`$ good with the first. These $`\gtrsim r^2`$ pairs each have $`\gtrsim Y`$ common neighbors in $`V`$, giving $`\gtrsim r^2Y`$ walks of length four between $`v`$ and $`v'`$. A middle vertex in $`V`$ costs at most $`\lesssim r^2`$ such walks. Thus $`\gtrsim Y`$ middle vertices each give $`\gtrsim r^2`$ walks. Each such vertex has $`\gtrsim r`$ common neighbors in $`X`$ with each endpoint. With a sufficiently small subpower threshold for $`D_V`$, counting representations as above gives $`|A-A^+|\lesssim Y`$.
* For $`u\in X,v\in A`$ there are $`\gtrsim rY^{-\sigma/8}`$ neighbors $`u'`$ in $`X`$ of $`v`$ good with $`u`$. Each gives at least $`Y^{1-\sigma}`$ common neighbors $`v'`$ of $`u,u'`$ in $`V`$. Choices with $`v'\notin A^+`$ cost at most $`|V|rY^{-2\sigma}`$ in total, negligible by the choice of $`\sigma`$. This gives the required walks of length three.

Since $`A\subseteq A^+`$, the two difference bounds imply (4) by the covering and sumset bounds.

## 4. Completing the product

For every $`u\in X,v\in A`$ and each of its walks $`u,v',u',v`$,

```math
(u+u')(v+v')=uv+uv'+u'v+u'v' \ \in\ uv+3D,
```

where $`3D=D+D+D`$. These walks give $`\gtrsim M`$ distinct **ordered pairs** in $`(X+X)\times(A+A^+)`$ for the fixed $`u,v`$. Choose a maximal disjoint family of translates $`uv+3D`$ for $`(u,v)\in X\times A`$. The corresponding sets of ordered pairs are disjoint as well. By (4) the family has subpower size. Maximality shows that the full product set $`XA`$ lies in subpower many translates of $`3D-3D`$.

Put $`Q=Z\cup W\cup XA\cup\{0\}`$. It has size $`\asymp M`$ and $`|Q+Q|\lesssim M`$, by the covering estimates at the end of §2. Every retained edge between $`X`$ and $`A`$ represents $`\gtrsim M`$ marked incidences in these sets, so $`\gtrsim M^2`$ marks have all the claimed properties.
