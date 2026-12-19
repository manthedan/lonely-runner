# Losing residue classes at a prime

[Statement and proof index](README.md)

Assume coverage, so $`m\ge1`$ by taking expectations at one time. Suppose a class has weight greater than $`m-1`$ on a set of positive measure in [the marked space](classes.md#1-weights-of-the-classes). For some $`0<\epsilon<1`$ we can take $`\eta=m-1+\epsilon`$ and restrict to $`W>\eta`$ as in that construction. Fix a marked ergodic component $`\xi`$ with [positive collision limit](classes.md#3-a-class-of-substantial-weight-gives-a-countable-cocycle). All probabilities, intensities and expectations in this chapter are in this fixed component.

The projected component on $`X`$ has the original first intensity. The marked points have a translation-invariant first intensity of their own and expected total length $`W>m-1+\epsilon`$ per unit time. Consequently the expected total length of unmarked points per unit time is less than $`1-\epsilon`$.

## 1. Finding a short hidden vector

Almost surely **every** pair of different points has finite difference in $`pK`$ at infinitely many primes $`p`$. This holds first in the original process by its product pair measure, since a Haar difference has this property by independent digits and the divergent reciprocal sum of primes. Use countable bounded windows. It persists in almost every marked component by the domination used in [the class construction](classes.md#1-weights-of-the-classes). We take $`\xi`$ with this property.

Apply [the cocycle lemma](cocycles.md) to $`z_t=z_{i(t)}-z_{i(0)}`$ on this component. Its group is torsion-free as a subgroup of $`\mathbb R\times K`$. Use the resulting subgroup $`D`$, coordinates $`n:D\to\mathbb Z^r`$, center $`b`$ and vector $`u`$. Let $`L:\mathbb R^r\to\mathbb R`$ be the linear extension of the real coordinate of $`n^{-1}`$ on $`\mathbb Z^r`$. We have

```math
L(u)=1.
```

Indeed the real part of $`z_t`$ minus $`t`$ is uniformly tight by stationarity of the waiting time to the next marked point. Also the real part of $`z_t`$ minus $`t L(u)`$ is uniformly tight by the lemma. In particular $`r\ge1`$. Write

```math
\pi(v)=v-uL(v),\qquad v\in\mathbb R^r
```

for the projection along $`u`$ to the other coordinates, called hidden coordinates here.

Take $`R>0`$ with $`\ell_i/2\le R`$ for every allowed speed. We may increase $`R`$ to be at least one. For some finite $`F\subset\Gamma_\omega`$ and $`B<\infty`$ we have the following bound. Call a marked point $`i`$ good if

```math
z_i-z_{i(0)}=f+d,\qquad
f\in F,\quad d\in D,\quad \|\pi(n(d))\|\le B. \tag{1}
```

For all sufficiently large $`q`$, the expected number of marked points in $`[-Rq,Rq]`$ failing (1) is at most $`\epsilon q/4`$.

To see this, first choose $`0<\tau<1`$ so that marked points with preceding marked gap less than $`\tau`$ have intensity at most $`\epsilon/(16R)`$. This is possible by simplicity, local finiteness and dominated convergence on a unit window. For any fixed $`\delta>0`$ the cocycle lemma gives $`F`$ with

```math
\Pr\{z_t-b(t)\notin F\}\le\delta
```

uniformly in $`t`$, and take $`B`$ bounding $`\|\pi(n(b(t)))\|`$ by [the linear estimate](cocycles.md#repeated-displacements-and-countable-cocycles). For a point with preceding gap at least $`\tau`$, almost every time in the preceding interval of length $`\tau`$ uses this point as its reference. If (1) fails, all these times are exceptional in the last probability bound. The intervals are disjoint up to endpoints. The expected number failing (1) in the indicated real window is at most

```math
(2Rq)\frac{\epsilon}{16R}
  +\delta(2Rq+\tau)/\tau.
```

Taking $`\delta`$ small enough gives the claim.

There are arbitrarily many good points in some samples. Indeed the marked rate times $`2R`$ is at least $`W>\epsilon`$, and we have just bounded the exceptions. Thus for **every fixed** integer $`J\ge1`$ there exists $`h\in D`$ with nonzero real coordinate and

```math
\|\pi(n(h))\|\le1/J,\qquad
p\mid h\ \text{for infinitely many primes }p. \tag{2}
```

Take a sample with sufficiently many good points for the pigeonhole principle, on the full measure set with the prime property and distinct real coordinates. Use two good points with the same $`f`$ in (1) and hidden coordinates within $`1/J`$ of one another in the bounded ball. Their difference gives (2). Once obtained, $`h`$ is just a fixed group element. The sample used to find it is no longer needed.

## 2. Counting distinct colors

For primes $`p`$ in (2), color the points by $`\lambda_i\bmod p`$. Fix $`f\in F`$ and consider the points in $`[-Rp,Rp]`$ satisfying (1) with this $`f`$. Pick one representative per color present among them. For each representative take these $`J`$ integer vectors,

```math
n(d)+j n(h),\qquad 1\le j\le J.
```

They are distinct within one group by the nonzero real displacement. A coincidence between groups would equate the colors, because $`p\mid h`$ and the offset $`f`$ and reference point are common. All the vectors are in the region

```math
\|\pi(v)\|\le B+1,\qquad L(v)\in I,
```

where $`I`$ is one real interval of length at most $`2Rp+2J|L(n(h))|`$, possibly translated depending on the sample. The number of integer vectors there is at most

```math
C(1+2Rp+2J|L(n(h))|) \tag{3}
```

with $`C`$ depending only on $`L,u,B,r`$. For instance partition $`I`$ into intervals of length at most one and use $`v=uL(v)+\pi(v)`$ to bound the diameter of each piece.

Choose $`J`$ so large that $`2RC|F|/J<\epsilon/8`$, then choose $`h`$ by (2), then take a sufficiently large prime from (2). Summing (3) over $`f`$ and dividing by $`J`$ shows that good marked points in $`[-Rp,Rp]`$ account for at most $`\epsilon p/4`$ distinct colors, sample by sample. Including bad marked points raises this upper bound to at most $`\epsilon p/2`$ in expectation.

But at time zero the covering condition requires every color. A contributing point must have $`|s_i|\le p\ell_i/2`$, so all the marked contributors are in our real window. The expected number of unmarked contributors, by their first intensity, is $`p(m-W)<p(1-\epsilon)`$. Even adding every one of them to the expected number of marked colors gives less than $`p`$. This contradiction proves $`W\le m-1`$ almost everywhere.
