# Projecting many lifts to a short incidence graph

This is an intermediate lemma for Fourier sums on narrow grids. Powers are logarithmic asymptotic notation. In particular $`A\lesssim B`$ means at most $`H^{o(1)} B`$ in the displayed sequences.

## 1. A graph bound at one step

Let $`H\to\infty`$, $`H^{2+\epsilon}\le N\le H^C`$ with fixed $`\epsilon>0,C>2`$. Let $`X`$ contain $`K\gtrsim H`$ points on the circle separated by $`\gtrsim1/N`$. Each has at least $`R\ge1`$ distinct multipliers $`m\asymp H`$ for which $`m x`$ is assigned one of a list of $`L`$ right bins of length $`\lesssim H/N`$. Take one assignment per multiplier. Suppose

```math
L\lesssim R^2/H.
```

Then a sublist of $`\gtrsim K`$ points has rational assignments $`a_x/q_x`$ (always reduced) with

```math
U_x=\max(1,N\|x-a_x/q_x\|),\qquad
\sum_{q\ {\mathrm{distinct}}} q\max_{x:q_x=q} U_x\lesssim H.
\tag{1}
```

We may take all $`q_x`$ of comparable size and all $`U_x`$ of comparable size.

**Proof.** Trim to a common number $`R`$ of multipliers. For ordered points $`x,y`$, count paths to a shared right bin. Their total is at least $`K^2R^2/L\gtrsim K^2 H`$. For fixed $`x,y`$ each path gives a distinct integer triple

```math
(m,n,l),\qquad |m x-n y-l|\lesssim H/N
```

on taking representatives of the angles in $`[0,1)`$. Distinctness follows because $`m,n`$ fix the two assignments. If the triples at this pair have rank three, their number is $`\lesssim H^3/N`$ by the parallelepiped bound of [Sparse §3](../sparse-paths/paths.md#3-the-rank-and-the-length) and these pairs are negligible.

Rank one pairs are negligible as well. Only pairs with $`\gtrsim H`$ paths need be considered, by the total lower bound, with the threshold taken sufficiently small in subpowers. A primitive generator then has all entries at most subpower. Thus fixing $`x`$ gives only a subpower number of possible $`y`$ by separation, each with $`O(H)`$ paths. We conclude that pairs with rank two and $`J\gtrsim H`$ paths give total $`\gtrsim K^2 H`$.

For each such pair the projections $`(m,n)`$ have rank two. Indeed proportional projections force proportional triples by cross-multiplying their errors, since $`H^2/N`$ saves a power. The rational solution $`r,s`$ to the exact equations $`m r-n s=l`$ is defined by any two independent triples and works for every triple at the pair. Write $`q,q'`$ for the two denominators and put

```math
U=\max(1,N|x-r|,N|y-s|).
```

The projected pairs $`(m,n)`$ lie in the sublattice with $`m r-n s`$ integral, of index $`\operatorname{lcm}(q,q')`$, by computing the image modulo one. They also lie in a box $`|m|,|n|\lesssim H`$ intersected with $`|m(x-r)-n(y-s)|\lesssim H/N`$. Its area is $`\lesssim H^2/U`$. Since the intersection contains two independent lattice points, the parallelogram bound gives

```math
J\lesssim H^2/(U\operatorname{lcm}(q,q')). \tag{2}
```

Here the bound follows by tiling with a fundamental parallelogram from those two points separately on each coset of their span. A bounded dilation of the intersection contains the translates indexed by the points being counted.

It follows that $`qU\lesssim H`$ and $`q'U\lesssim H`$. For each point the rational assignment with such bounds is unique, since distinct assignments at distance at most $`H^{1+o(1)}/(Nq)`$ from that point in their respective denominators would contradict $`N\ge H^{2+\epsilon}`$. Thus the assignments agree across all retained pairs. At least $`\gtrsim K`$ points receive an assignment. Indeed every start has degree in paths at most $`R^2 H K`$ trivially, and more usefully one can ensure this conclusion by repeating the argument on any unassigned subset of size at least $`K/2`$. There the same lower bound holds with its own number of points and the same $`R,L`$, so there is a pair with a rational assignment on that subset.

Select $`\gtrsim K`$ assigned points with common dyadic bands for $`q_x`$ and $`U_x`$, and use just these points at both ends. For precision in making the preceding size argument, define assignment eligibility by a bound $`q_x U_x\le H^{1+o(1)}`$ taken with sufficiently slowly decaying exponent, using the uniform constants of (2) and a path threshold equal to a sufficiently small constant times $`R^2/L`$. The same contradiction then applies to any half-sized subset of ineligible points.

On the new points, denoting their count again by $`K`$, the rank-two pairs with $`J\gtrsim H`$ paths again carry $`\gtrsim K^2 H`$ paths and their rational assignments agree with the selected ones by uniqueness. We need at least $`\gtrsim K`$ starts each having $`\gtrsim KH`$ such paths. This follows by the same half-sized subset argument. More precisely form all these counts on the new set. If at least half the starts have smaller count, rerun the count on those starts at both ends to contradict the total lower bound. The path threshold can be fixed at a sufficiently small absolute multiple of $`R^2/L`$ throughout.

Keep the starts just obtained. For each distinct $`q_x`$ on them choose one representative. By (2) it satisfies

```math
q_x U_x\lesssim \frac H K\sum_{y}\frac{\gcd(q_x,q_y)}{q_y},
```

summing over all terminals in the selected bands. For each $`q_y`$ the sum of $`\gcd(q,q_y)/q_y`$ over $`q`$ in the same dyadic band is at most twice the divisor count of $`q_y`$, by summing over each divisor and counting its multiples. This proves (1).

## 2. A consequence for many lifts

Use the same $`N,H`$ and let $`d=H^{1+o(1)}`$ be a positive integer. Take a list of at most $`N`$ distinct positive integers $`u\le NH^{o(1)}`$ and

```math
F(\alpha)=N^{-1}\sum_u f(u)e(u\alpha),\qquad |f|\lesssim1.
```

Suppose a set of $`x`$ of measure $`\gtrsim H/N`$ has for each $`x`$ at least $`d H^{-o(1)}`$ lifts $`\theta=(x+j)/d`$ satisfying

```math
\sum_{m\asymp H}|F(m\theta)|\gtrsim1.
\tag{3}
```

Then on a subset of the original lifts of ordinary measure $`\gtrsim H/N`$ there are rational assignments $`a/q`$ with

```math
\sum_{q\ {\mathrm{distinct}}}q\ \max_{\theta:\ q\ {\mathrm{used}}}
\max(1,NH\|\theta-a/q\|)\lesssim H^2,\qquad
d/\gcd(d,q)\lesssim1. \tag{4}
```

**Proof.** At each lift pigeonhole a divisor $`g=(d,m)`$ and dyadic amplitude $`\lambda`$ with at least $`R`$ distinct multipliers in that band and $`R\lambda\gtrsim1`$. Keep common choices of $`g,\lambda,R`$ at $`\gtrsim d`$ lifts over each point of a set of $`x`$ still of measure $`\gtrsim H/N`$. This costs only subpowers by divisor counting and dyadic selection, discarding amplitudes below $`H^{-2}`$ first. Trim to $`R`$ edges at each lift.

Set $`D=d/g`$, $`M=H/g`$. At each such $`x`$, select a dyadic level $`S`$ for the number of lifts using a particular multiplier $`m`$, with $`\gtrsim R d/S`$ such multipliers. Keep one choice of $`S`$ on a subset of $`x`$ still of the required measure. Use a regular mesh in the $`x`$ variable of spacing comparable to $`1/N`$. Retain cells with comparable measure of the subset on them, so that the number $`K`$ of retained cells is $`\gtrsim H`$ and the retained measure $`\gtrsim H/N`$. This uses only polynomial cutoffs, since the total measure is bounded below by a reciprocal polynomial in $`H`$. By a bounded coloring take representatives $`x`$ in those cells separated by $`\gtrsim1/N`$.

At each selected representative there are $`\gtrsim Rd/S`$ distinct multipliers $`m'=m/g\asymp M`$ for the projected coordinate $`m'x=Dm\theta\bmod1`$. Group these coordinates in bins of length comparable to $`D/N`$. There are at most

```math
L\lesssim\frac{g}{S\lambda^2}
  \lesssim \frac{R^2 d}{D S} \tag{5}
```

occupied bins.

Indeed over a witness $`x,m'`$ in one such bin the chosen lifts give $`\gtrsim S/g`$ distinct points $`m\theta`$, since $`(d,m)=g`$. They are separated by at least $`1/D`$. After a bounded coloring of the projected bins, points from different bins are separated by $`\gg1/N`$. These points all have $`|F|\ge\lambda`$, so the bound follows by separated square sampling of $`F`$, using its degree $`\lesssim N`$ and Parseval $`\int |F|^2\lesssim 1/N`$.

We have $`K\lesssim M^2 L`$ since each bin at each $`m'`$ has $`O(M)`$ possible inverse branches with $`\lesssim1`$ representative in each by separation. Also $`R\le O(M)`$ and the count $`\gtrsim R d/S`$ of distinct multipliers is $`O(M)`$, whence (5) gives $`L\lesssim M`$. Consequently $`M\gtrsim H^{1/3}`$. In particular all subpower losses stay subpower at base $`M`$, and $`D=M^{1+o(1)}`$.

Now apply §1 with $`M`$ in place of $`H`$. Its required bin bound follows since

```math
L\lesssim(Rd/S)^2/M
```

by (5) and $`S\le d`$. Thus we obtain (1) with right side $`M`$ and with $`K H^{-o(1)}`$ of the representatives. Each assignment extends across its cell, with the offset bound increased by a constant factor at most. Hence the corresponding $`x`$ retain measure $`\gtrsim H/N`$.

Lift these assignments to the corresponding $`\theta`$. At a fixed assignment $`a'/q'`$ the lifts use $`(a'+j q')/(d q')`$ before reduction, with $`j`$ ranging over residue classes modulo $`d`$. The real offset in (4) is at most $`H^{o(1)}`$ times that in (1). Every denominator in lowest terms divides $`d q'`$, so summing over its divisors gives (4)'s first bound from (1). The common factor removed divides $`d`$ and for each $`e\mid d`$ the condition $`e\mid a'+j q'`$ has at most $`d/e`$ solutions modulo $`d`$ by coprimality. Consequently all but a negligible fraction of the selected lifts have removed factor at most subpower, by choosing the subpower sufficiently large in this last estimate. This gives the second bound and proves the consequence.
