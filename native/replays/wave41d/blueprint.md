# Wave 41D · Excess counts across separated windows

## 1. Construction tests

OBJ_W32A_DILATION selects numerators divisible by a positive integer $`d`$, divides positions and numerators by that integer and keeps unit lengths.
Thus every interval of length $`d`$ must contain a selected point, simultaneously for all integers $`d\ge1`$.
This does not force a point in every short interval. No translation symmetry in the numerator is needed.
THM_W35A_HARMONIC_COLLAPSE gives exact product pairs, hence variance $`mL`$ at every length $`L`$.
THM_W35A_G3_DILATION gives conditional bounds only. Neither divergent third moments nor unbounded multiplicity follows from the cited cards.
THM_W37A_TWO_TIME applies to shifts with $`u=m|t|\le m`$, but its penalty can be positive. The elected-hit hypotheses of THM_W37A_ENERGY_BURST are additional.

**Lattice exclusion.** Even an arbitrary measurable finite-volume transverse section in the Haar affine model of THM_W35A_ADELIC_LATTICE leaves positive void probability at every finite length.
Indeed take any bounded longitudinal interval of length $`L>0`$ and truncate the section to a bounded box so the discarded volume is below $`1/(4L)`$.
For each fixed unimodular lattice the uniform phase gives expected discarded count below one quarter by unfolding the fundamental domain.
The retained region is bounded. A diagonal basis with first entry $`8L`$ and determinant one gives phase hit probability at most one eighth by the first coordinate.
This remains below one half on an open neighborhood since the first row of the inverse basis maps the retained region into an interval of length below one half.
The phase in basis coordinates is uniform modulo one, also under the marked torus projection. Haar gives this neighborhood positive mass.
The conditional union bound proves the claim without comparing the neighborhood mass to the discarded volume.
Even countably many independent such layers of summable intensities fail by independence for a finite prefix and Markov for the tail.
The same truncation works for a finite union on one lattice by taking the union of sections.

**Other tests.** The count variance gives almost sure empirical density $`m`$ along dyadic lengths by Chebyshev and Borel–Cantelli.
Any periodic realization there has a positive integer number of points per period, forcing its period into $`\{j/m:j\ge1, j\in\mathbb Z\}`$.
Exact diffuse pairs forbid all these distances simultaneously, excluding even random periodic mixtures.
A stationary renewal model with iid positive Palm gaps has renewal measure $`m\,dt`$ on the positive axis by exact pairs.
Its gap Laplace transform satisfies $`q/(1-q)=m/s`$ for $`s>0`$, hence the gaps are exponential.
Locally finite Cox mixtures have positive conditional Poisson void. Independently Haar-marking any locally finite ground process gives positive conditional void after selection at two.
A full positive rational orbit of a nonzero real center is locally infinite. These arguments leave dependent selections open.

## 2. A necessary inequality beyond the shell relaxation

Let $`m^2 f(t)\,dt`$ be the intensity per unit left endpoint of consecutive pairs at positive distance $`t`$.
Cover gives support through one, total mass $`m`$ and first moment one by partition into successive gaps.
Write $`E(c)=\int (c-t)_+ f(t)\,dt`$. This is expected excess above one (positive part) in length $`c`$, divided by $`m^2`$, by counting internal consecutive pairs.
For cells of width $`h>0`$ indexed by integers let $`X_i`$ count points and $`Y_i=(X_i-1)_+`$.
Exact pairs give $`\mathbb E Y_i^2=m^2(h^2-E(h))`$ and $`\mathbb E X_0X_k=m^2h^2`$ for $`k\ge1`$.
The difference $`X_0X_k-Y_0Y_k`$ vanishes if either cell is empty and otherwise equals $`X_0+X_k-1`$.
For adjacent cells it is at most the combined excess, so $`\mathbb E(Y_0-Y_1)^2\le2m^2(E(2h)-E(h))`$.
Telescoping and Cauchy give at most $`k^2`$ times this for separation $`k`$.
The difference of products dominates the number of consecutive pairs crossing between those cells (at most one). Thus

```math
T_k=\int(h-|t-kh|)_+ f(t)\,dt
  \le E(h)+k^2(E(2h)-E(h)).
```

This excludes EX_W35A_SAT_STEP already at $`h=23/250,k=3`$ since the right side vanishes and the primitive shell contributes positively.
It gives a uniform small-scale bound. For $`h=1/n`$, integer $`n\ge2`$, linear interpolation yields

```math
(m-1)/m^2=E(1)=nE(h)+\sum_{k=1}^{n-1}(n-k)T_k
  \le \left(n+\frac{n^2(n^2-1)}{12}\right)E(2h).
```

Here the last coefficient uses the sums of squares and cubes. No higher factorial assumption enters.

## 3. Divisor optimization

Use the preceding width and separation, $`a=41/100`$ and

```math
w(t)=t-a+\frac{9(2h-t)_+-8(h-t)_+-(h-|t-3h|)_+}{5}.
```

Hence $`1-am\le m^2\int_0^1 wf`$.
Group pairs by the gcd of their two numerators. Haar gives shell weights $`\gamma/d^2`$, $`\gamma=1/\zeta(2)`$ by coprime probability.
Let $`f_d`$ be the consecutive fraction there. For $`e\mid d`$, selection by $`d/e`$ preserves consecutive surviving pairs and maps this shell to shell $`e`$.
The two real Jacobian factors cancel the shell weight ratio. Therefore $`z_d=f_d(ds)\le z_e=f_e(es)\le1`$ almost everywhere.
After substitution the objective divided by $`\gamma`$ integrates $`\sum_{d\le1/s}z_dw(ds)/d`$ over the unit interval (absolute integrability follows by summing inverse squares).

Retain one parent per index above one by dividing by the first divisor among two, three and five, or using parent one if none divides.
Starting at the largest index, add each positive part of the accumulated coefficient to its parent, discarding negative parts.
This upper bounds the objective pointwise by the final positive root coefficient by the parent inequality and nonnegativity.

For $`0<s\le1/100`$ use instead the two groups of odd and even indices, dominated respectively by $`z_1,z_2`$.
Keep the first negative term in each group and discard other negative terms.
The verifier checks the knots giving $`w(t)_+=(t-a)_+`$ through one.
Put $`U`$ equal to the right sum on ten thousand equal cells for the increasing function $`(1-a/t)_+`$ extended by zero at zero.
In either group the positive sum is at most $`(U+2s)/2`$ by rectangles of width $`2s`$ extending to the right with overshoot at most $`2s`$.
Since $`w`$ increases through $`1/50`$, the even coefficient is below $`1/20`$ and the odd coefficient is at most $`w(1/50)+(U+1/50)/2`$.
Their joint contribution is nonpositive by $`z_2\le z_1`$ and the checked sum bound.

Above the cutoff split at all scaled knots and reciprocal endpoints plus a uniform mesh.
With the interior index set fixed the tree bound is convex on each piece by affine inputs, addition and positive parts.
Endpoint trapezoids therefore bound the integral above. A partial inverse-square sum with integral tail bounds $`\gamma<607928/10^6`$.
The replay certifies

```math
1\le am+\frac{132761}{10^6}m^2,\qquad m>\frac{16049}{10000}.
```

This is Path A2. OPEN_W35A_DIL_EXISTENCE remains open. The estimate only uses an upper bound on the cost of transporting excess counts between cells and gives no contradiction at two.
