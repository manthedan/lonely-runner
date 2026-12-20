# Components and hidden positions

[Results](README.md) · [Local contraction](contraction.md)

Throughout the proof a component is for translations of $`F`$. A statement of equivariance holds almost surely for each fixed transformation.

## 1. Rates and ordering

Use [the class construction](../prime-dual/classes.md#1-marking-classes) and [the splitting into cosets](../prime-dual/cosets.md#1-splitting-the-class). We recall its consequences here.

* Each occupied coset of each nonsingleton class has positive intensity $`c_i`$, with $`\sum_i c_i\le c`$. This intensity is per unit $`G`$ volume. The cosets and these numbers are transported by translations and rational dilations, retaining their rates. The same holds for their spaces $`U_i`$ and drifts $`u_i`$ as elements in physical rational spaces. Multiplication of a rational space by a nonzero rational preserves it.
* Order by decreasing rate, breaking finite ties uniformly on an extension, carrying the order under the actions. Use the ordered law for the proofs. To invoke results for one marked coset one can first restrict to a lower rate threshold. The law at that index, on forgetting the other markings, is dominated by the sum over the eligible choices. Almost every component then projects to a component of this latter law, by invariance of the marginal density and ergodic decomposition. This also permits a finite tuple of indices. Work through countably many positive thresholds and tuples.
* We may work with the full extra marks. For example, first take the construction on the unmarked law and then its stationary extension with all the marks. Components project to components. The displacement measures of the unmarked process in those components are unchanged. Thus the partition is the required one in the full process as well.

For any equivariant selection on this law, its component first intensity is

```math
dg\,\alpha_*(dx). \tag{2}
```

Here the measure on extra marks is unchanged by translations and positive rational dilations. Indeed use the [component rate calculation](../prime-dual/classes.md#2-restrictions-and-component-laws) on each selection retaining the marks in a fixed set. It uses only the pair density bound on the ambient process. The intensities assemble by disintegration and a countable generating family. For the whole process the rate in each such test is constant by the product pair law, using the mean square limit of counts on $`[0,1)\times(n!)^{-1}K`$ divided by $`n!`$.

Conditional on any countable list of these rate measures, each of the listed processes separately retains product factorial pairs, including the marks. To check this, weight by a bounded nonnegative function of the rates. The ordered factorial measure restricted to two mark tests has bounded density by domination by the full law. It depends only on displacement by stationarity. It is constant separately on the two open real halves by [rational dilation invariance](../prime-entropy/white.md#1-invariant-functions). Use two disjoint ordered unit time windows with the prescribed tests, both observed on $`(n!)^{-1}K`$ in finite positions. The normalized counts converge in mean square to (2) evaluated per unit volume. This identifies both constants as the corresponding weighted average of the product of the two rates. Use a countable generating family and disintegration. This proof also gives the variance identity

```math
\mathbb E\big(C(D)-c_*\operatorname{vol}(D)\big)^2
  =\mathbb E[c_*]\,|D| \tag{3}
```

for a fixed mark test on a selected process, with count $`C(D)`$, component rate $`c_*`$, and a bounded Borel region $`D\subset G`$.

## 2. The lattice of one coset

Fix an index of positive rate, suppressing it. Write $`U=U_i`$ and $`u=u_i`$. Let $`r=\dim U`$, and write

```math
\lambda:U\otimes F\longrightarrow F,\qquad
\lambda(v_f)=v\quad(v\in U),\qquad
\lambda(u)=1,\qquad P=1-u\lambda.
```

Thus $`\lambda`$ extends rational physical evaluation, $`v_f`$ denoting the finite diagonal vector in any rational basis. The coordinates of $`u`$ are rationally independent as elements of $`F`$ by [minimality of the drift space](../prime-dual/drift.md#3-intrinsic-data). We use the [hidden coordinates](../prime-dual/coordinates.md#1-a-lattice)

```math
H=(U\otimes\mathbb R)\times\ker\lambda,\qquad
\iota(v)=(v_\infty,Pv_f)\quad(v\in U).
```

On a stationary ergodic extension of a component there is a Haar random translate of the lattice

```math
\mathcal D=\{(v,\iota(v)):v\in U\}\subset F\times H.
```

The lattice has covolume one for suitable Haar volume $`dy`$ on $`H`$. Translation by $`z\in F`$ acts on the translate by adding $`z`$ in the first coordinate. Its eigenfrequencies are $`V=U^*u`$, by the character description on the compact quotient.

Every member of the coset has its finite coordinate and an attached position $`y`$ in this translate. For any bounded time interval $`I`$ the intensity of the members there in these coordinates is

```math
dz\,f_I(y)\,dy,\qquad
0\le f_I\le1,\qquad \int_H f_I(y)\,dy=c_i |I|. \tag{4}
```

Moreover each candidate has at most one prescribed time, a measurable function of $`y`$, if it is used. These are [the density and time assertions](../prime-dual/coordinates.md#3-time-is-a-function-of-position). They hold also after taking further ergodic extensions by applying the same result on the marginal and joining over it.

The joint law of the configuration and positions in a component is unique up to a common shift of all hidden positions, by [stationary coordinates](../prime-dual/coordinates.md#2-stationary-positions). Thus the probabilities

```math
d\mu_I=f_I(y)\,dy/(c_i|I|)
```

are intrinsic up to such a shift. When the sample and interval are translated in time the same positions can be used. When they are multiplied by a positive rational $`q`$ the new probability is obtained by multiplying positions by $`q`$. Indeed the lattice is preserved under simultaneous multiplication and position differences are transported in this fashion. These laws and shift-independent statistics on them can be used measurably by the coordinate construction and disintegration.

For finitely many indices in a component, when only almost sure properties and the individual intensity formulas are required, take a conditionally independent joining of their extensions over the component. Its marginals are the indicated extensions. No joint independence of the lattice translates is needed for this step.
