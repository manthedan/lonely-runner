# From the graph to the third moment

[Main theorem](README.md#1-statement)

## 1. The residual estimate

Use [the residual setup](../wiener-cubics/residual.md#1-hypotheses) with $`\epsilon=1/20`$. Thus fix $`0<\kappa<1/10,\ C>3,\ 0<\gamma<1`$ and $`0<\eta<\min(\epsilon,\gamma)/4`$. We make **no** assumption (1) of that setup. For clarity, take

```math
0<h\le H,\quad Y=Nh\ge1,\quad H^\gamma\le M\le H.
```

Let $`V\subset[Y/2,Y]`$ consist of $`\rho N\le N`$ positive integers with $`E(V)\le N^3 H^{-\kappa}`$. Put

```math
F(t)=\frac1N\sum_{v\in V} c_v e^{2\pi i v t},\qquad
G(t)=\sum_m \psi(m/M) F(mt)
```

with $`|c_v|\le1`$ and $`\psi`$ smooth on fixed compact support away from zero with all fixed derivatives uniformly bounded. For reduced fractions $`a/q`$ modulo one use the arcs

```math
q\le h M H^\eta,\qquad
\|t-a/q\|\le H^\eta/(Y M).
```

On each let $`R`$ be the sum $`G`$ omitting the labels divisible by $`q`$. Elsewhere let $`R=G`$.

**Lemma 4.** For some fixed $`0<\omega<1/10`$ and $`\delta>0`$, whenever $`H^{3-\omega}\le N\le H^C`$,

```math
\int |R|^3\ll H^{-\delta}\rho M/N. \tag{22}
```

The exponents may be chosen depending only on $`\kappa,C,\gamma,\eta`$ and a fixed compact set away from zero containing the supports.

## 2. Reductions

If the lemma fails, take $`\omega,\delta\downarrow0`$ to obtain a sequence of nonempty lists with

```math
\int |R|^3\gtrsim \rho M/N,\qquad N\ge H^{3-o(1)}.
```

Here $`\gtrsim`$ allows factors $`H^{o(1)}`$ as in [the graph lemma](graph.md#1-the-graph-lemma). To keep all fixed derivative bounds uniform even if a new family of tests is used at each stage $`j`$, take $`H`$ so large that the bounds through order $`j`$ in that family are at most $`H^{1/j}`$. Divide the test by $`H^{1/j}`$, costing only a subpower overall. The arcs are disjoint for large $`H`$ by $`hM H^{3\eta}=o(N)`$.

Pass to limiting exponents to base $`H`$. If the exponent of $`N`$ exceeds three, the first alternative of (1) in [Wiener Residual](../wiener-cubics/residual.md#1-hypotheses) holds for some fixed $`\sigma>0`$, so its strict estimate applies. If $`h<1`$ on a subsequence, use [§5 there](../wiener-cubics/residual.md#5-shorter-physical-scales), which needs no such alternative. Hence

```math
N=H^{3+o(1)},\qquad 1\le h\le H.
```

As in [the level selection and low-mass argument](../wiener-cubics/residual.md#2-large-and-small-amplitudes) we obtain

```math
\Pr(|R|\ge A)\gtrsim \frac{M}{N A^3},
  \qquad 1\lesssim A\ll M,\qquad \rho\asymp_*1. \tag{23}
```

Indeed the [ordinary square and cubic bounds](../raw-center-tail/fourier.md#1-the-subtraction) give $`\int (|R|^2+|R|^3)\lesssim\rho M/N`$. Thus one dyadic level obeys (23) initially with an extra factor $`\rho`$ on the right of the probability bound. The ordinary bounds apply with scale exponent between $`4\eta`$ and $`\min(\gamma,\epsilon)`$. If $`\rho\le H^{-b}`$ for fixed $`b>0`$, the Poisson argument in the cited low-mass calculation forces $`\gg N A/M`$ hits even after removal of one most populated center at radius $`H^\beta/M`$, where $`0<\beta<\min(\eta,b)/4`$. The [raw tail estimate](../raw-center-tail/tail.md#1-statement) bounds this probability by $`\lesssim H^{2\beta}\rho^2 M/(N A^3)`$, a contradiction.

The level $`A`$ must have exponent zero. Suppose instead that its exponent is $`a>0`$. Decrease it to $`\min(A,M)`$ if necessary, changing the threshold by at most a constant. The energy bound excludes the [dense progression](../joint-large-values/README.md#1-theorem) there at tolerance $`\kappa/6`$, since the labels it contains have sumset size at most $`4 N H^{\kappa/6}`$. Choose $`0<\epsilon'<\min(a/2,\gamma/2,1/20)`$, so

```math
(M/A)^3\le N H^{-\epsilon'}
```

for all sufficiently large $`H`$.

Use [Joint large values Theorem 1](../joint-large-values/README.md#1-theorem) with scale parameter $`\epsilon'`$, obtaining a saving exponent $`\delta'>0`$. At $`|R|\ge A`$ the same Poisson argument supplies $`\gg N A/M`$ hits at radius $`H^\beta/M`$ after removal of one center, with $`0<\beta<\min(\eta,\epsilon',\delta')/4`$. To see the removal, each retained label contributes $`O(M/N)`$, with negligible total from labels outside the radius. Any center of half the resulting hits would have denominator $`\ll h M/A`$ by counting multiples and lie within $`2 H^\beta/(YM)`$ of the time. It would already have been subtracted. Restoring labels cannot decrease the count left after one removal. Apply the cited theorem with scales $`M/H^\beta,A/H^\beta`$. Their ratio is unchanged and the required amplitude exceeds $`H^{\epsilon'}`$. The upper bound is $`H^{2\beta-\delta'} M/(N A^3)`$, contradicting (23).

## 3. The graph at bounded levels

Take the set in (23), now of measure $`\gtrsim M/N`$ with $`|R|\gtrsim1`$. Use [Wiener Residual §3 and the sampling in §4](../wiener-cubics/residual.md#3-rational-assignments). We recall the needed inputs to distinguish these steps from its final inference involving a Fourier norm.

* The energy bound excludes translated progressions of length $`\lesssim N`$ with $`\gtrsim N`$ labels, by Cauchy–Schwarz on their sums. Thus [the rational assignment argument](../wiener-cubics/residual.md#3-rational-assignments) excludes the assigned fractions there, using $`M`$ of positive exponent, the given smooth tests and the rational subtraction. It also gives $`|G|\gtrsim1`$ after discarding a negligible part.

* Write $`L=M`$, $`X=YL`$, $`K=h L^2`$. The sum of squared suprema of $`G`$ over cells at resolution $`1/X`$ is $`\lesssim K`$, using Parseval, divisor multiplicity and the corresponding derivative estimate. Thus there are $`\asymp_* K`$ separated samples with $`\gtrsim1/X`$ of the retained set in each cell. The assignment exclusion on the cells yields [occupancy (2)](graph.md#1-the-graph-lemma) after thinning, since $`K^3/X^2=h L^4/N^2`$ saves a fixed power.
* Fixing one sign of the multiplier and a dyadic level of $`|F(mt)|`$ gives, after restriction to $`\gtrsim K`$ samples and a possible reflection, $`\gtrsim\ell`$ distinct positive multipliers $`m\asymp L`$ per sample with $`|F(mt)|\gtrsim1/\ell`$, where $`1\le\ell\lesssim L`$. By the squared supremum estimate on $`F`$, now at resolution $`1/Y`$, at most $`\lesssim h\ell^2`$ bins can contain such values of $`mt`$.

These steps in Wiener Residual use neither alternative in its (1). We now have $`\ell\lesssim1`$ by [Lemma 2](graph.md#1-the-graph-lemma). Every output bin receives at most $`\lesssim L^2`$ samples since each multiplier has $`O(L)`$ inverse branches taking it to intervals of length $`O(1/X)`$. Thus $`\gtrsim h`$ bins contain points with $`|F|\gtrsim1`$. Since $`|F'|\ll Y`$ this gives $`\int|F|^4\gtrsim h/Y=1/N`$, using a separated subcollection of bins. But $`\int|F|^4\le E(V)/N^4`$ by expansion and the coefficient bound. This proves Lemma 4.

## 4. Proof of Theorem 1

Take $`\epsilon=1/20`$, $`\gamma=\kappa/100`$, $`\eta=\min(\epsilon,\gamma)/10`$ in [the distinct-center transfer](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd). Use the fixed $`\omega`$ of Lemma 4 at these parameters. We spell out why that transfer applies.

* The speed and gcd reductions use the energy saving and divisor estimates, unchanged here. In [the tensor decomposition](../wiener-cubics/transfer.md#2-smooth-tensors) all real smoothing and approximation tolerances can use fixed compact supports, independent of the tolerance. The dyadic multiplier tests therefore use a common compact set away from zero independent of that tolerance. Hence one $`\omega`$ suffices. For each fixed tolerance the derivative bounds needed there are uniform in the scales.
* The only use of the extra hypothesis (1) of Wiener Cubics in that transfer is for the residual on lists restricted by a speed band and a divisibility condition, then divided by a common integer. Use Lemma 4 instead, including for $`h_i<1`$. The divided list retains the energy bound. A fixed factor can normalize the coefficients from each tensor. For $`M_i\ge H^\gamma`$, with $`\rho=\rho_{gd}`$ in the notation there bounding the relative mass, this gives exactly

```math
\int |R_i|^3\ll H^{-\delta}\rho M_i/N
```

needed in [Mixed §1](../wiener-cubics/mixed.md#1-reduction). At smaller $`M_i`$ the elementary bound there suffices. The other mixed estimates use $`N\ge H^{5/2+\epsilon}`$, which holds here, and the same energy and divisor bounds.

* In [the principal integral and conclusion](../wiener-cubics/transfer.md#3-the-principal-integral), all surviving central factors have the same reduced center. After imposing the exact gcd the denominator is one. Its continuous integral and the summable errors are unchanged, giving the asserted third moment.

Finally the pair estimate and two-displacement argument in [the same conclusion](../wiener-cubics/transfer.md#4-conclusion) use only the energy saving and this third moment. In detail, for every fixed $`C_1`$ there are $`o(N^2)`$ ordered pairs with $`\max(v,w)/(v,w)\le C_1 N`$. Fix $`v`$ and then one of its subpower many divisors $`r=(v,w)`$. By Cauchy–Schwarz on pair sums there are $`O_{C_1}(N H^{-\kappa/4})`$ choices of $`w`$ divisible by $`r`$ with $`w/r\le C_1 N`$. Thus $`p_N(V)\to0`$ on any subsequence would force the same third moment to exceed $`(2|V|/N)^3`$ by at least $`1/80-o(1)`$, a contradiction.
