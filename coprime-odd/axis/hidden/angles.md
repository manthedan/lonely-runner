# An auxiliary cyclic coordinate

[Main results and proof index](../../README.md)

Retain the conclusions of [the threshold estimates](project.md). We construct the character and prove the angular bounds used in [the vacancy argument](README.md#3-applying-the-vacancy-estimate). Until the final transfer, all rows lie in $`G_0`$.

## 1. Repeated visible prime

Suppose $`p\mid |H|`$. Use the median rows $`B_x(1/2)`$. Let $`S`$ consist of labels satisfying [the arithmetic condition in the orientation proof](../orientation.md#3-arcs-at-a-typical-label) whose median rows have at least $`k`$ entries. We have

```math
\delta=\mu(H\setminus S)<.0033+2\cdot.0513=.1059,
```

since a median row smaller than $`k`$ costs at least $`1/2`$ in the mean deficit, using (3) of the threshold estimates. Every retained row has span at most $`k`$ and at most one hole. Two median rows together with **any support marker** at a partner triple give no zero-sum, since the two thresholds are complementary and $`p`$ is repeated.

Use the [repeated-prime triangle calculation](../small/repeated.md) to get $`|D(x,y,z)|\le1.5`$ for regular triangles. That calculation holds for all $`k\ge4`$. In [the center argument](../center.md) we have $`18\delta+4\cdot.52<4`$. For the comparison of decompositions, use instead the [connectivity proof at nineteen](../small/nineteen.md#1-the-character). The density of the vertex set exceeds $`1-2\delta>.788`$, and every vertex has neighbors of density above

```math
1-3\delta-1/7-2\cdot.145>.249.
```

If disconnected we have more than $`.249(.394-.106)>.0717`$ of all pairs across two disjoint parts with difference in $`S`$. These would have to fail one of two partner tests. The total proportion failing is at most $`2\sum_{q\mid |H|}q^{-2}<.068`$ over primes. This follows from [the estimate with thirteen omitted](../small/arithmetic.py) by adding $`2/169`$, allowing as usual $`o(1)`$ for the growing extra primes. This proves connectivity. The other extension requirements $`2\delta+.23<1`$ and $`3\delta<1`$ are satisfied. Obtain a character $`\phi:G_0\to\mathbf R/p\mathbf Z`$ and the endpoint lifts $`L_x`$ of the center argument.

Write $`L_*`$ for their minimum. Use [the repeated-prime endpoint argument](../small/repeated.md) with $`J_y=h_y^-`$ and $`s`$ any real lift of the value of a support point above an arithmetically admissible $`x`$. With the notation of [the endpoint averages](../angles.md#2-averages), the bound there holds whenever $`m=p-s-L_y-L_z<2k-1`$ on the two-active samples. In this case

```math
P_2 s-Q L_*\ge P_2(p+1)-(P_2+Q/2)(p-k+1)
  =(P_2-Q)k-Q.
```

Indeed the aggregate width term $`p-w_y+h_y`$ is at most $`p-k+1`$ because active rows have at least $`k`$ entries. We have $`P_2-Q\ge1-.23-4\delta>.346`$, $`Q\le 2\delta<.212`$ and $`k-p/4\ge.75`$, so the right side exceeds $`(P_2-Q)p/4`$.

At an initial endpoint giving $`s=L_*`$, the triangle bound gives $`m\le1`$, hence $`L_*>p/4`$. For any support point negate if necessary to take $`s\in[0,p/2]`$. Then $`m<p/2<2k-1`$, so again $`s>p/4`$. This proves the full angular bound in this case.

## 2. Simple visible prime

Suppose $`p\nmid |H|`$. To work on a group with additive triples of row labels, take a large odd integer $`N`$ and

```math
C=N^{-1}\mathbf Z/\mathbf Z,\qquad
T(\theta)=1-(2-1/p)\|\theta\|,\qquad
R_{x,\theta}=B_x(T(\theta)),\quad \theta\in C.
```

Use the empty set at threshold one. The rows are now indexed by $`H\times C`$. Test primitivity only on the original labels in $`H`$. The added coordinate never enters a prime test. In particular the partner statistics, prime sums, counting estimates and residue conditions in the harmonic argument all concern the same primes as before.

Suppose $`\theta_1+\theta_2+\theta_3=0`$. Then $`\sum_i\|\theta_i\|\le1`$ by using representatives in $`[-1/2,1/2]`$ and considering sums zero or $`\pm1`$. Thus

```math
\sum_i T(\theta_i)\ge1+1/p.
```

At a partner triple of labels, the three corresponding rows therefore contain no forbidden zero-sum in $`G_0`$. Indeed if such a sum occurred, the three fibers in $`P`$ would have densities summing to more than $`1+1/p`$ but admit no triple of the required sum. By Kneser's theorem the sum of the first two fibers has cardinality at least the sum of their sizes minus the order of its stabilizer. This stabilizer is proper since the third fiber is nonempty, so its order is at most $`|P|/p`$, a contradiction.

For a uniform $`\theta`$ the threshold distribution approaches the uniform distribution on $`[1/(2p),1]`$. The discrepancy for any interval is $`O(1/N)`$. In any fixed row the shape changes at most $`p`$ times. We take $`N`$ sufficiently large throughout, with errors tending to zero independently of the original group at fixed $`p`$. For the exact theorem one can take $`N\to\infty`$ at the fixed input. All strict tests below have fixed slack. For the sequential theorem let $`N`$ grow with the sequence. Write $`\mathbb E'`$ for averages with these new thresholds, and $`\mathbb E`$ for the original uniform threshold average. Ignoring errors tending to zero,

```math
\begin{aligned}
  \mathbb E' X &\le \frac{2p}{2p-1}\mathbb E X
  &&(X\ge0),\\
  \mathbb E' X &\le \mathbb E X
  &&(X\text{ nonincreasing in the threshold}),\\
  \mathbb E'(r-k)&\ge \frac{1/3-1/(2p)-T_1}{1-1/(2p)}.
\end{aligned} \tag{1}
```

The first two lines hold for the shape statistics just described. For the last, the omitted part costs at most $`1/(2p)`$ in expected excess up to one, plus the whole tail $`T_1`$.

**A marker in the full support.** In the angular argument for an arbitrary original support point, one cannot assume that point is in an auxiliary row. Use the marker at the added coordinate $`\theta_*=(N-1)/(2N)`$. For arbitrary $`\theta_1=t`$, $`\theta_2=-\theta_*-t`$,

```math
T(\theta_1)+T(\theta_2)\ge 2-(2-1/p)(1-\|\theta_*\|)>1
```

for large $`N`$. This follows by the same three-distance bound. Thus the two endpoint rows admit the complementary threshold argument with any full support marker, as required. In the preliminary argument for a minimum lift, use the actual added coordinate of its row and the three-threshold bound instead. In both arguments the endpoint marginals are uniform on all added coordinates and negation-invariant on the partner labels.

**Removing the added coordinate.** The center construction gives a character on $`G_0\times C`$. In the least-squares argument for its real lifts choose the minimizing function invariant under $`\theta\mapsto-\theta`$ by averaging with its reflection. Indeed the rows, their centers and the triangle errors are invariant under simultaneous reflection of the added coordinates. Thus after extension the character has the same invariance, since the extension is calculated by sums of two values. On $`C`$ its image is killed by two and the order of $`C`$ is odd, so the character factors through $`G_0`$. In particular its value on the marker above is independent of the choice of added coordinate.

## 3. Simple primes at least 31

Use [the usual active rows](../orientation.md#3-arcs-at-a-typical-label) with the new thresholds. All spans and the exceptional width bound still hold by [the support comparison](project.md#4-geometry-and-the-common-direction), since the exceptional width requires $`\gamma_x>.17`$. By (1) and (2) of the threshold estimates,

```math
D'=\mathbb E'(k-r)_+<.248,\qquad
\mathbb E'(r-k)>.322,\qquad
\mathbb E'(r-k-1)_+<10^{-5}
```

in the limit. Also

```math
\delta<.0033+(.248-D'_S)/3<.086
```

where $`D'_S`$ is the contribution to $`D'`$ of active rows. In the [center argument](../center.md) the usual triple bound $`7.5`$ holds, and $`18\delta+4\cdot.52<4`$ and $`4\delta<.35`$ suffice for the harmonic argument and extension.

For the endpoint argument the two uses of the marker are as in §2 above. The final estimate in [the averaging step](../angles.md#2-averages) is now bounded below, after subtracting $`(P_2-Q)p/4`$, by

```math
\tfrac94\cdot.77-10\delta-.678-10^{-5}-3D'_S-.108>.08.
```

The choice of a pair to exclude $`s<2`$ still works by $`.23+2(\delta+D')<1`$. Thus the same angular conclusion holds at all admissible labels.

## 4. A simple nineteen

Use [the rows in the proof at nineteen](../small/nineteen.md) with the new thresholds. The bounds are

```math
D'<(38/37)\cdot.221,\qquad
\delta<.019+D'/2<.133.
```

The harmonic argument holds since $`18\delta+4\cdot.375<4`$. For connectivity the vertex density exceeds $`.734`$ and the neighbor density exceeds $`1-3\delta-1/7-2\cdot.096>.266`$. A disconnection would require a failure proportion above $`.266(.367-.133)>.062`$, impossible.

In the pair inequality of that proof, retain the usual trimming to empty over $`\gamma_x\ge.295`$, with loss below $`19\cdot10^{-6}`$. For the trimmed row $`R`$, the feature

```math
1_{\{0\in R\}}+3\cdot1_{\{|R|=7\}}-1_{\{R\text{ is a corner}\}}
```

is nonincreasing in threshold, since all such rows have size at most seven. Therefore (1) there still holds with $`.315`$ replacing $`.333`$, by (1) here and the trimming cost. The resulting lower bound on $`48\mathbb E' W`$ is

```math
56-84\cdot.23-360\cdot.019+166\cdot.315-46(.507+1.154)>0.
```

The marker tests qualify by §2. In the exclusion of $`s<1.5`$, the excess probability minus deficit is still above $`.315>.23+2\cdot.019`$ on these trimmed rows. This proves the desired angular estimate.

## 5. A simple thirteen

See [the additional calculation](thirteen.md).
