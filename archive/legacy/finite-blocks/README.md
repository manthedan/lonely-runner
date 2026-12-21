# Coverage by points with recurring finite displacements

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A finite adèle records a local coordinate at each prime. We consider exact recurrences of differences of these adèles, allowing the real times to vary. We show that the points in such recurrences cannot supply a cover of mean at most two. The argument uses contraction in one local field at a time to separate their frequency spaces.

## 1. Stationary process

Write $`K=\widehat{\mathbb Z}`$, $`F=\mathbb A_f`$ for the finite adèles and $`G=\mathbb R\times F`$, with Haar volume $`|[0,1]\times K|=1`$. Use the [finite-coordinate setting](../prime-dual/README.md#1-process), allowing extra marks in a standard Borel space. The law of a simple point process $`X`$ on $`G`$ is invariant under translations and simultaneous positive rational dilations. These actions keep the extra marks. The intensity is $`dg\,\alpha(dx)`$ with finite positive mass $`c=\alpha(\text{all})`$ on marks and its ordered distinct pair intensity is the product. The usual [ordinary all-prime processes](../prime-locality/recurrent.md#1-ordinary-process) with product pairs have such an extension after a common uniform translation of their finite labels.

In the ergodic components for translations by $`F`$, consider the measure of finite displacements of pairs with both times in $`[-k,k)`$, per unit $`F`$ volume of first points. Call a pair of different points recurrent in the finite coordinates when their finite difference is an atom of this measure for some positive integer $`k`$ enclosing both times. Write $`Y`$ for the union of all such pairs and $`Z=X-Y`$. This definition uses the whole of $`G`$. It differs from [recurrence of real gaps](../mark-queries/README.md#1-statement-for-all-prime-processes).

By [finite-coordinate recurrence](../prime-dual/README.md#2-results), $`Y`$ splits into countably many positive-rate cosets, each with a finite-dimensional rational subspace $`U\subset F`$ and intrinsic drift $`u\in U\otimes_{\mathbb Q} F`$. Its frequency space is

```math
V=\{a u:a\in U^*\}\subset F,
```

where $`U^*`$ is the rational dual. We group cosets into blocks as follows. Two cosets are in the same block if for some finite idèle $`d`$ and rational isomorphism $`M:U_i\to U_j`$,

```math
Mv=dv\quad(v\in U_i\subset F),\qquad M u_i=d u_j.
```

A finite idèle is an element of $`F`$ with an inverse in $`F`$. This is an equivalence relation by composition. It includes all cosets with the same $`U,u`$.

**Theorem 1.** Almost surely the sums of the frequency spaces within the different blocks form a direct sum across blocks. Moreover, equality of two frequency spaces implies equality of the physical spaces $`U`$ and the drifts.

**Theorem 2.** Given the component, any one block retains its first intensity on observing all the other blocks of $`Y`$. The same assertion holds for $`Z`$ on observing all of $`Y`$. These are statements about joint positions and extra marks. For the individual-block assertion we use the component in a law ordering the cosets by decreasing rate, with uniform tie breaking. The assertion for $`Z`$ holds also without this ordering.

## 2. A consequence for covers

Give a point of mark $`x`$ a centered closed interval of length $`\ell(x)`$, with $`0<a\le\ell\le b<\infty`$. Suppose that the points with finite label in $`K`$ cover the whole real line almost surely and $`m=\int\ell\,d\alpha\le2`$. Use the component intensities on marks, per unit $`G`$ volume.

**Theorem 3.** Almost surely each block of $`Y`$ has mean contribution at most $`m-1`$. Moreover

```math
\Pr(Y\text{ in the ordinary cell misses zero})\ge 1/8,
  \qquad \int\ell\,d\alpha_Z\ge 1+1/2048
  \quad\text{almost surely for the rate bound}. \tag{1}
```

Here $`\alpha_Z`$ is the component rate of $`Z`$. Thus the entire $`Y`$ contributes at most $`m-1-1/2048`$. No upper bound on the number of cosets or their dimensions is needed.

**Corollary 4.** The mean contribution of the points having neither a recurring real gap nor a recurring finite displacement is at least

```math
2+1/1024-m\ge 1/1024.
```

Indeed, the [real-gap result](../mark-queries/application.md#2-consequence-for-a-cover) on this same process gives a contribution at least $`1+1/2048`$ from points outside real recurrence, while (1) gives that much from those outside finite recurrence. Add and subtract the total mean. On the full space the real-recurrence designation uses the ordinary cell and its consistent copies on enlarging finite windows as in [the extension argument](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor).

## 3. Proof guide

* [Components](components.md) records the coordinate theorem and the first moments needed in the proof.
* [Local contraction](contraction.md) excludes preserved proper rational subspaces. The proof projects the hidden coordinates to one local field and compares a translate on a long time interval with the same test on its unit subintervals.
* [The frequency spaces](spaces.md) proves Theorem 1 and obtains Theorem 2 using [the carrier theorem](../mark-queries/README.md#2-a-carrier-theorem).
* [Loss of coverage](cover.md) proves Theorem 3. A small displacement in hidden coordinates can be made usable in the ordinary cell by a rational dilation arbitrarily close to one.

The two recurrence tests leave open covers using points without either kind of recurrence.

## 4. Checks

Run [the finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests cover 1,008 total variation comparisons including 707 strict inequalities and 840 separated supports. They check 948 restrictions of forms, 750 surjective cases, 17,058 adjusted vectors and 1,068 scalar identifications. The lattice calculations use 144 directions, 1,152 representatives and 8,064 disjoint shifts. The coverage checks include 1,385 dilations, 4,155 denominator clearances, 274,230 translates and 405,504 tests of the intersection inequality with one equality at $`1/1024`$. These are finite checks of individual calculations. The component and limiting arguments use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
