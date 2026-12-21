# A planar rectangle argument

[Theorem and proof map](README.md)

## 9. A planar lemma for three primitive directions

Here is a planar lemma independent of the colors. Suppose $`u,v`$ are independent and $`u,v,u+v`$ are all primitive in the ambient plane lattice $`\Delta`$, and $`0<A,B,C<1`$. In basis coordinates $`u,v`$ write

```math
Z=[0,A)u+[0,B)v+[0,C)(u+v).
```

If $`Z`$ has a site outside $`\mathbb Zu+\mathbb Zv`$, then $`Z`$ has a site in the relative interior of its cone of cost at most one.

Let $`n`$ be the index of $`\mathbb Zu+\mathbb Zv`$ in $`\Delta`$. Multiply the coordinates by $`n`$. The resulting lattice $`D`$ contains $`n\mathbb Z^2`$. On the quotient $`D/n\mathbb Z^2`$ each of the maps

```math
(i,j)\longmapsto i,\quad j,\quad i-j\pmod n
```

is a bijection, by primitivity of the three directions. For instance a point with $`i-j`$ divisible by $`n`$ gives, after subtracting an integral axis vector, a site on the diagonal, which must be an integral multiple of $`u+v`$. In these scaled coordinates there are no points with either coordinate zero and the other strictly between zero and $`n`$.

Let $`(S,T)`$ be a site as in the hypothesis. By the bijections both coordinates are positive and neither is divisible by $`n`$. Interchange the axes so $`S>T`$. If $`T>n`$, subtract $`(n,n)`$ to get a cheap site. Indeed $`S-n<nA,nC`$ and $`T-n<nB,nC`$, so a diagonal part of $`T-n`$ and a horizontal part of $`S-T`$ suffice.

Hence $`T<n`$. Decrease the three capacities slightly, retaining the selected site by strict upper slack, and arrange $`nC`$ nonintegral. Write $`c=\lfloor nC\rfloor`$. For any site with both coordinates in $`(0,n)`$, cost at most one is possible whenever it is feasible and the sum of the coordinates is at most $`n+c`$. Indeed the cost infimum is the maximum of the two normalized coordinates and their sum minus $`C`$, strictly below one under these assumptions.

If $`T\le c+1`$ and $`S<n`$, the sum is at most $`n+c`$ and this proves the claim. If $`T\le c+1`$ and $`S>n`$, use the coefficients $`(S-T)/n,T/n`$ in the basis $`u,u+v`$. They are in $`(0,1)`$ and their sum exceeds one. The fractional-parts pigeonhole of [Section 7](facets.md#7-splitting-points-in-two-directions) splits the point into two nonzero sites with strictly smaller amounts of both generators, since each generator is primitive. Both portions use diagonal count at most $`(T-1)/n<C`$ and horizontal count below $`(S-T)/n<A`$. The cheaper part costs at most one and is interior to the original cone.

It remains to consider

```math
c+2\le T<n,\qquad S+T\ge n+c+1.
```

Put $`a=S-c-1`$, $`b=T-c-1`$. Then $`a,b\ge1`$ and $`a<nA`$, $`b<nB`$ by feasibility. On the rectangle $`R=[0,S]\times[0,T]`$ impose the extra strip

```math
-b\le i-j\le a.
```

Both $`R`$ and this strip are invariant under $`(i,j)\mapsto(S-i,T-j)`$. Every lattice point in their intersection is feasible in $`Z`$. Indeed the other upper bounds $`i<n(A+C)`$ and $`j<n(B+C)`$ follow from the rectangle and the chosen site. Together with the two strict difference inequalities these characterize the nonnegative box image by solving for the diagonal count.

If the intersection contains a lattice point other than $`0,(S,T)`$, pair it with its reflected point. Both are interior to the cone by primitivity on the axes and $`A,B<1`$. When $`S<n`$, the one with smaller coordinate sum costs at most one. When $`S>n`$, if both have first coordinate below $`n`$ the same argument works. Otherwise the other point has first coordinate at most $`S-n<nC`$ and second coordinate at most $`T<n`$, so is cheap by the same cost criterion.

Suppose there is no such point. Then the lattice points of $`R`$ other than $`0,(S,T)`$ lie in two opposing corners $`i-j>a`$ and $`j-i>b`$, exchanged by reflection. Let $`m`$ count the points in the first corner. There each has offsets

```math
x=S-i,\qquad y=j,\qquad x+y\le c.
```

The $`x`$ coordinates are all different, the $`y`$ coordinates are all different and the sums $`x+y`$ are all different by the three bijections modulo $`n`$. The sum cannot be zero since $`S`$ is not divisible by $`n`$.

* If $`S<n`$, among the $`n-1`$ nonzero residue pairs at least $`S+T-(n-1)`$ have both coordinates in the rectangle. Removing $`(S,T)`$ gives $`2m\ge S+T-n\ge c+1`$. Both offsets of every first-corner point are positive, since $`T<n`$ and a point with $`i=S`$ has $`j=T`$. Thus the $`m`$ distinct sums lie in $`\{2,\ldots,c\}`$.
* If $`S>n`$, each level $`0\le j\le T`$ has at least one point in the rectangle. The bottom and top levels each have at least two by horizontal periodicity. Removing the two specified endpoints gives $`2m\ge T+1\ge c+3`$. Here the sums lie in $`\{1,\ldots,c\}`$.

In both cases two of the sums must be consecutive. Since the two individual offsets both change by nonzero integers, an increase in the sum by one forces the changes to have opposite signs. Thus the difference of these two lattice points in $`(i,j)`$ coordinates, with suitable sign, has both coordinates positive, at most $`c`$, and differing by one. It lies in the extra strip since $`a,b\ge1`$. This is the forbidden extra point, proving the lemma.

## 10. Closing the order-three case

By [Section 5](projection.md#5-zeros-on-the-boundary) there must be a facet containing a global zero site $`x`$ of nontrivial order a power of three modulo its facet lattice $`\Lambda`$. By [Section 7](facets.md#7-splitting-points-in-two-directions) it has three columns. Write them $`d u,v,u+v`$ where $`u,v`$ form a basis of $`\Lambda`$. Let $`\Delta`$ be the preimage in the ambient facet lattice of the three-primary subgroup modulo $`\Lambda`$. Then $`x\in\Delta\setminus\Lambda`$. The three directions $`u,v,u+v`$ are primitive in $`\Delta`$. Indeed a prime dividing any of them in $`\Delta`$ must divide the index of $`\Lambda`$ there, hence be three, excluded by [Section 8](facets.md#8-primitive-columns-modulo-three). There is a nonzero element of order three modulo $`\Lambda`$ in $`\Delta`$, necessarily represented up to sign by $`(2u+v)/3`$ since the three other lines modulo three correspond to the primitive directions just excluded. In particular $`\chi(u)=\chi(v)`$ and $`2u+v`$ has color zero.

We claim there is no cheap global site in the relative interior of this facet, of any color. The light case follows from [Section 6](projection.md#6-cheap-global-sites-in-a-facet), as does color zero. Write $`A=d\alpha,B=\beta,C=\gamma`$ for the lengths on the primitive directions in $`\Lambda`$, where $`\alpha,\beta,\gamma`$ are the weights on the three columns in the indicated order. To prove the claim in the remaining case, suppose the facet is heavy. Then $`B+C>1`$ since $`\alpha<1`$. Necessarily $`A+C\le2`$, since otherwise $`(2,1)`$ would be attainable, a supported zero.

Suppose a global nonzero-colored site $`(s,t)`$ is attainable at cost at most one. By [Section 6](projection.md#6-cheap-global-sites-in-a-facet) a local site must survive every removal containing a representation of this site at total cost at most one, provided all remaining weights are positive. We show this is impossible. If $`t\ge B+C-1`$, removing the counts already prevents any interior local site by the remaining vertical length. Otherwise $`t<C`$. Use diagonal amount $`\min(s,t)`$, which does not increase cost since the two axes have respective costs $`1/d`$ and one per unit. If $`s\le t`$, the removal is confined to the vertical and diagonal counts. These can be further removed to total above $`B+C-1`$ and below one. If $`s>t`$, take diagonal amount $`t`$ and remove from the $`d u`$ column a count of

```math
\max\big((s-t)/d,\ (A+C-1-t)/d\big).
```

Both candidates are below $`\alpha`$. The total cost is at most one since the first candidate yields the cheap representation, and the second gives $`(A+C-1+(d-1)t)/d\le1`$ since $`t<1`$ and $`A+C\le2`$. The remaining horizontal length is at most one, again excluding every local site. This proves the claim.

We can now treat all facets meeting the conditions in the first paragraph of this section, light or heavy. If $`A\le1`$, use Section 9 in $`\Delta`$ on $`u,v,u+v`$ with lengths $`A,B,C`$, shrinking $`A`$ slightly if necessary while retaining $`x`$. Its cheap conclusion is also cheap in the original system, since each unit along $`u`$ only costs $`1/d`$. This is a contradiction.

Suppose $`A>1`$, so $`d\ge2`$. If $`B+C>1/3`$, the global site $`(2u+v)/3`$ is feasible at cost at most $`2/(3d)+1/3`$ by using a sufficient diagonal amount. This is impossible. Thus $`B+C\le1/3`$. Write $`x=(s,t)`$, so $`0<t<1/3`$. Neither coordinate of this nonlocal point can be an integer, by primitivity of the axes in $`\Delta`$. Write $`s_0=\{s\}`$. If $`s_0>t-B`$, then $`(s_0,t)`$ is feasible and costs at most $`s_0/d+t<1`$. Otherwise $`s_0\le t-B<C`$. Take the point $`(1+s_0,t)`$ and diagonal amount strictly between $`t-B`$ and $`\min(t,C)`$. This gives positive axis contributions with horizontal length below one and vertical length below $`B`$. The point costs at most $`1/d+t<1`$. In either case the resulting global site in the relative interior is cheap, a contradiction.

This proves (1) for $`m=q=3`$.
