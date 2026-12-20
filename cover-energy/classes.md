# Counting rational values before and after another multiplication

[Main results and proof index](README.md)

Suppose a cover has cost at most $`K P^{\eta-\epsilon}`$ for a fixed $`\epsilon>0`$. We may decrease $`\epsilon`$ as needed. Assign one approximant $`a/d`$ and radius parameter to each covered row. Use representatives $`x,b\in[0,1)`$ and real distances to the approximants, changing integer lifts accordingly. Reduce the fractions and decrease the radius parameters to $`\max(1,X|x-a/d|)`$.

## 1. Values at a bin

Restrict denominators $`d`$ and the new radius parameters to common dyadic ranges $`D,V`$, retaining $`\gtrsim K`$ rows. Dyadic restrictions throughout keep the relevant count exponent. Put $`W=D V`$. If $`N_d`$ is the number of distinct denominators retained then

```math
N_d W\lesssim K P^{\eta-\epsilon}. \tag{3}
```

Indeed reduction permits only subpower choices per original denominator by the divisor bound. In particular $`W/Y`$ saves a power by (1).

Discard at a row the boundedly many labels dividing its denominator. At a remaining edge, with $`p x-b=I+O(P^{o(1)}/Y)`$, take

```math
f=p a/d-I,\qquad |b-f|\lesssim V/Y,\qquad
f\equiv-I\bmod p. \tag{4}
```

The denominator is exactly $`d`$ and there is at most one value per bin and denominator. The values have polynomial height, where height means the maximum of the absolute numerator and positive denominator in lowest terms.

Let $`m_b`$ count these values at $`b`$. By [the pair count of Rectangles](../rectangles/covers.md#1-distinct-denominators-at-a-bin),

```math
\sum_b m_b^2\lesssim R+(N_d W)^2/Y. \tag{5}
```

Indeed for two different denominators $`d,d'`$ the nonzero cross determinant has size $`\lesssim D^2 V/Y`$ and is divisible by $`(d,d')`$. For each such determinant there are $`O((d,d'))`$ choices of numerators since the fractions lie in $`[-1,2]`$. Each pair of fractions permits $`\lesssim V`$ bins by spacing. This gives $`\lesssim W^2/Y`$ bins per denominator pair, as required.

## 2. Pairs at a row

Use ordered pairs of different labels $`p,q`$ at the retained rows. For $`t=0`$ use all such pairs. For $`t>0`$ select $`\gtrsim K\ell^2=RP^2`$ of them so that at fixed $`(b,q,f)`$ there are fewer than $`P^{1-\xi}`$ pairs with first bin $`b`$, second label $`q`$ and first value $`f`$ in (4), for some fixed $`\xi>0`$.

Here is one way to see the selection for $`t>0`$ directly, following [the entropy argument of Prime Paths](../prime-paths/setup.md#2-the-pairs-to-be-used). Each first edge has a unique assigned class $`(b,f)`$, whose label determines that edge up to subpowers by (4), the range of $`I`$ and row spacing. Call a pair good if at least $`P^{1-\xi}`$ pairs occur with its class and second label. Choose an integer $`n`$ with $`nt>k`$ and then $`\xi>0`$ such that $`nt>k+n^2\xi`$ and $`\xi<1`$. The number of classes occurring on good pairs is $`\lesssim K\ell P^{-1+\xi}`$, since each contains at least $`\gtrsim P^{1-\xi}`$ first edges. A class permits $`\lesssim\ell P^\xi`$ good second labels by its $`\lesssim P`$ first edges.

If the other pairs were fewer by a power, choose $`n`$ independent uniform labels at a uniform retained row, writing them as $`p,q_1,\ldots,q_{n-1}`$. With probability $`1-o(1)`$ every $`(p,q_i)`$ is a good pair. Repeated labels have negligible probability. Use entropy to base $`P`$, so the exceptions cost $`o(1)`$ since all ranges have polynomial size. The joint entropy including the row is $`k+n(1-t)+o(1)`$. Specifying first the class, then the $`q_i`$, then $`p`$ given the $`q_i`$, recovers the row to subpower ambiguity.

Subtracting the class and second-label entropy bounds gives

```math
H(p\mid q_1,\dots,q_{n-1})\ge 1-n\xi-o(1).
```

By exchangeability and the chain rule the $`n`$ labels have joint entropy at least $`n(1-n\xi)-o(1)`$, a contradiction. Thus we can take the pairs failing goodness after passing to a subsequence.

## 3. Product bins

Use the equal partition at resolution $`Y/P`$ and send a pair to the product bin $`z`$ of $`p q x`$. At $`z`$ use vertices

```math
a_1=(q,b),\qquad a_2=(p,b')
```

where $`b,b'`$ are the respective first and second original bins. These vertices fix the pair up to subpowers. Indeed the difference of two possible rows is sent within $`\lesssim1/Y`$ of integers by $`p,q`$. These integers are exactly proportional since $`P/Y`$ saves a power by $`k>\beta`$. Apply coprimality and spacing.

Let $`A_z`$ count all vertices $`(r,b)`$ with $`\|r b-z\|\lesssim P/Y`$, using enough slack for both positions and the common label range. We have

```math
\sum_z A_z\lesssim RP,\qquad
\sum_z A_z^2\lesssim RP^2 P^\zeta,\qquad
\zeta=\max(0,\beta-2t). \tag{6}
```

Indeed each $`(r,b)`$ has subpower choices for $`z`$. For the second estimate use [the centered projection bound](../dense-completion/completion.md#1-a-centered-estimate), retaining the mean term since $`RP/Y\asymp_*P^{\beta-2t}`$. Equivalently apply its two-list bound to bins $`z`$ of each dyadic occupancy, using the first estimate when the mean term dominates.

For a vertex $`a_1=(q,b)`$ put $`L_1`$ equal to the nearest integer to $`q b-z`$, and similarly use $`L_2`$ at $`a_2`$. As in [Rational Assignments, (14)](../rational-tags/closure.md#2-counting-classes-of-product-bins), the values $`f,f'`$ from (4) satisfy

```math
g=q f-L_1=p f'-L_2,\qquad
g\equiv-L_1\bmod q,\qquad g\equiv-L_2\bmod p.
```

The equality holds because the two integers $`q I+L_1,p I'+L_2`$ both approximate $`pq x-z`$ to within $`\lesssim P/Y`$, and both edges use the same row approximant. The congruences use that its denominator is coprime to both labels.

At each $`z`$ group the vertices by $`g`$ in these pairs. A vertex $`(r,b)`$ is a member of at most $`m_b`$ classes. Two distinct classes intersect in subpower many vertices. Their common primes divide a nonzero cross determinant of polynomial size. At each such $`r`$, the class fixes the branch residue modulo $`r`$, which determines $`b`$ up to subpower choices by the bin spacing.

Take $`0<\delta<\min(\epsilon,(1-\zeta)/2)`$. The classes of size at most $`P^\delta\sqrt{A_z}`$ account for a power-saving fraction of the pairs. Indeed by (5)–(6) and pair multiplicity their total cost is

```math
\begin{aligned}
  &\lesssim P^\delta\sum_z\sqrt{A_z}
    \sum_{(r,b)\text{ at }z}m_b\\
  &\lesssim P^\delta
    \left(P\sum_b m_b^2\right)^{1/2}
    \left(\sum_z A_z^2\right)^{1/2}\\
  &\lesssim RP^2 P^{\delta+(\zeta-1)/2}
    \left(1+\frac{N_d W}{\sqrt{R Y}}\right).
\end{aligned}
```

For the saving, use (3) and the identity

```math
\eta=(1-\beta)/2-t+(1-\zeta)/2.
```

Larger classes have total membership $`\lesssim A_z`$ at each $`z`$. Indeed if there are $`m`$ of total size $`S`$, Cauchy–Schwarz and their intersections give $`S^2\lesssim A_z(S+m^2)`$, with $`S\ge m P^\delta\sqrt{A_z}`$.

There are consequently $`\lesssim RP`$ larger-class memberships in all. Any first membership $`(z,g,q,b)`$ fixes $`f=(g+L_1)/q`$ as well. For $`t>0`$ this accounts for fewer than $`P^{1-\xi}`$ selected pairs, contradicting their total count.

## 4. The full degree case

When $`t=0`$, each first membership accounts for $`\lesssim P`$ pairs by the fixed-class edge bound. Thus we can keep $`\gtrsim K P^2`$ pairs each at a membership with $`\gtrsim P`$ pairs, by a sufficiently small subpower cutoff. In particular their classes $`(b,f)`$ each contain $`\gtrsim P`$ original edges.

Take the graph of the retained rows and all such classes, with the original edges having these assigned classes. It has $`\gtrsim K P`$ edges since each first edge can be paired with only $`\lesssim P`$ second labels. The vertex counts are $`\lesssim K`$ on both sides by the row and edge bounds and the lower bound on class sizes. Prune to degrees $`\gtrsim P`$ on both sides, keeping the edge exponent. At each vertex labels have subpower multiplicity. Each edge preserves its denominator, and (4) gives exact multiplication of fractions modulo one.

Apply [the four-label count of Rectangles §2](../rectangles/covers.md#2-four-labels-at-one-denominator). Its proof works with classes as vertices, as follows. From a row with denominator $`d`$ take $`\gtrsim P^4`$ paths of four edges with distinct labels.

At given row endpoints, with fractions $`a/d,a'/d`$ and residuals $`u=X(x-a/d),u'=X(x'-a'/d)`$, the products $`A,B`$ of odd and even labels satisfy

```math
A a\equiv B a'\bmod d,\qquad
|A u-B u'|\lesssim P^2,\qquad (A,B)=1.
```

Indeed on one edge $`p u=P Y(b-f)+O(P^{o(1)})`$. Eliminate the two class residuals and the middle row residual. The congruence has index $`d`$, the strip inside the product box has area $`\lesssim P^4/V`$ by the choice of $`V`$, and in rank one there is at most one positive coprime pair. Thus there are $`\lesssim1+P^4/W`$ product pairs by triangulation. Each pair fixes the path up to subpowers by factoring and following the labels.

Since $`W\lesssim K P^\eta`$ and $`k+1-\beta<4`$, the number of endpoints of denominator $`d`$ is $`\gtrsim W`$. Summing over denominators gives a cover of the surviving rows of cost $`\lesssim K`$, contrary to the hypothesis for $`t=0`$. This proves Theorem 1.
