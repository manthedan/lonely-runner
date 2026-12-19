# Large-window frequencies and bounds on the support

[Statement and proof index](README.md)

Use [one color and its component frequencies](classes.md#2-displacements-of-one-color-in-a-marked-component). Denote the real coordinate of $`h`$ by $`s_h`$, and let $`v_T(t)=(1-|t|/T)_+`$.

## 1. A limiting distribution preserved by projection

For every integer $`n\ge1`$ there is a limit in almost every component

```math
B_n=\lim_{T\to\infty}\frac1T
\sum_h v_T(s_h)a(h)^n. \tag{1}
```

Here and throughout, a sum over the atoms includes $`h=0`$ unless specified otherwise. To verify existence, $`a^n`$ is positive definite as a function on the discrete group, by [the Gram argument](../prime-atoms/transfer.md#1-exact-transfer-of-every-atom). Therefore

```math
L_n(t)=\sum_h a(h)^n v_1(s_h-t)
```

is a continuous positive definite function on the real line. Indeed the test on $`s_h`$ from any finite quadratic form in translates of $`v_1`$ is a positive definite function on the discrete group, by the interval autocorrelation formula. Multiply by $`a(h)^n`$ and sum. This sum is nonnegative by the same finite-box argument as for inequality (2) in the Gram argument. Absolute convergence and continuity follow by local finiteness, inherited from $`n=1`$.

In particular $`L_n`$ is bounded by $`L_n(0)`$, and the sum of $`a(h)^n`$ on any unit real interval is bounded uniformly in its location. By the spectral representation of continuous positive definite functions, the limit of

```math
\frac1T\int v_T(t)L_n(t)\,dt
```

exists, since the triangular averages on characters are bounded by one and converge to zero away from the trivial character. Replacing $`v_T*v_1`$ by $`v_T`$ changes the result by $`O_\xi(1/T)`$, by the Lipschitz bound, the supports and the uniform unit bound. This proves (1).

For $`n=1`$ we have $`B_1=c`$ almost surely. The sum in (1) divided by $`T`$ is $`\mathbb E_\xi[N_T^2]/(cT^2)`$ for the count of the color on $`[0,T]`$, by the overlap formula, with the diagonal included. Apply mean-square ergodicity to the count on a unit interval, noting the end errors have uniformly bounded second moments in each component by stationarity. Also the unconditional mean of the expression is $`c+1/T`$, so this convergence is in $`L^1`$ over the components. The expressions for higher powers converge in $`L^1`$ by domination.

For a projection to a residue modulo $`d`$, use (1) of [the class construction](classes.md#2-displacements-of-one-color-in-a-marked-component) and take the triangular average at $`T/d`$ in the projection. This gives

```math
\frac dT\sum_{h_f\in dK} v_T(s_h)a(h)^n
\ \ge\ \frac1T\sum_h v_T(s_h)a(h)^n,
```

again by positive definiteness and the character expansion. Its limit cannot exceed that of the right side on a set of positive measure since the two limits are identically distributed. Thus all $`B_n`$ are preserved exactly.

It follows that the finite measures on $`[0,1]`$

```math
\nu_T=\frac1{cT}\sum_h v_T(s_h)a(h)\,\delta_{a(h)}
```

converge weakly to a component probability measure $`\nu`$ preserved under every projection. Use polynomials and (1). Almost surely $`\nu(\{0\})=0`$. Indeed for any continuous $`\phi`$ the limiting expectation of $`\int\phi\,d\nu_T`$ is the average of $`\phi(a(h))`$ in the ordered pair law at positive gaps in $`[1,2]`$, normalized to probability. This follows by the [frequency lemma](../prime-atoms/frequencies.md#1-pair-measures-in-a-component), reversal symmetry and the diagonal cost $`O(1/T)`$. There is no mass at zero in the last law by the atom property of this color, so neither is there any in $`\nu`$.

For $`0<\delta<1`$ put

```math
H_\delta=\{h:a(h)\ge\delta\}.
```

This includes zero. If $`\nu([0,\delta])<\epsilon`$, the component expected number of ordered pairs in $`[0,T]`$ with displacement outside $`H_\delta`$ has upper limit, on division by $`c^2 T^2`$, less than $`\epsilon`$. This is the same overlap formula and the closed-set inequality for $`\nu_T`$.


## 2. One direction in a finitely generated group

All following assertions concern a fixed marked component in a set of full measure. Write $`z_t`$ for the displacement between the first points of the color at or after zero and at or after $`t`$, respectively. This is a cocycle with values in $`\Gamma`$. It has the [positive mean collision property](../prime-atoms/classes.md#3-a-class-of-substantial-weight-gives-a-countable-cocycle) in almost every component. For clarity, if the property fails on a positive-measure set of components, normalize that restriction. The proof of the cited bound still applies on this restriction. The reference points lie in two windows of some fixed length with probability at least $`3/4`$ by stationarity and positive rate. Expected counts of pairs with $`0<a(h)<\delta`$ in those two windows are uniformly small for sufficiently small $`\delta`$ at all disjoint separations, by the frequency lemma **before** restricting, and domination by a fixed multiple of that law. The expected number of possible atoms of weight at least $`\delta`$ in that gap range stays bounded by the original pair formula and the same domination. Cauchy–Schwarz gives a positive lower bound on the average of the collision probabilities over the chosen components for all such separations. Their Cesaro limits exist by the cited argument, a contradiction.

Apply the [countable cocycle lemma](../prime-atoms/cocycles.md) to this component. Use a finitely generated subgroup $`D_0\subset\Gamma`$, coordinates $`D_0\simeq\mathbb Z^s`$, a vector $`u\in D_0\otimes_{\mathbb Z}\mathbb R`$ and centers $`b(t)\in D_0`$ with

```math
b(t)=t u+O(1)
```

in these coordinates, and with $`z_t-b(t)`$ uniformly tight in $`\Gamma`$ over $`t\in\mathbb R`$. Here groups are torsion-free and can all be viewed inside $`\Gamma\otimes_{\mathbb Z}\mathbb R`$. Write $`L`$ for the real linear extension of the real coordinate on this vector space. The real displacement $`L(z_t)-t`$ is uniformly tight, since it is a difference of two waiting times with identical distributions. Thus $`L(u)=1`$. Write

```math
P(v)=v-uL(v).
```

For each $`\delta>0`$, $`H_\delta`$ lies in a finitely generated subgroup of $`\Gamma`$, with $`P(H_\delta)`$ bounded in that finite-dimensional space. Here is a proof that also handles very crowded configurations. Call a point of the color good if its displacement from the reference point at zero is in

```math
F+\{v\in D_0:\|P(v)\|\le B\}
```

for fixed finite $`F\subset\Gamma`$ and fixed $`B`$. One can choose $`F,B`$ so that the expected number of exceptions in $`[0,T]`$ has upper limit less than $`\delta c/4`$ upon division by $`T`$. First exclude points with preceding gap in the color less than a small $`\tau>0`$, whose rate can be made arbitrarily small by simplicity and finite intensity. Each remaining point is the reference for an interval of length $`\tau`$ immediately preceding it, up to endpoints. Uniform tightness and the bounded distance of $`b(t)`$ from $`tu`$ give the desired assertion by integrating over these disjoint intervals, just as in [the short-vector argument](../prime-atoms/collapse.md#1-finding-a-short-hidden-vector).

Now each $`h\in H_\delta`$ with $`h\ne0`$ occurs with expected count at least $`\delta c(T-|s_h|)`$ between points of the color on any interval of length $`T>|s_h|`$. For fixed $`h`$ a bad point rules out at most two occurrences. Hence $`h`$ is a difference of two good positions relative to their common reference in some sample. The finitely generated group $`D_0+\langle F\rangle`$ and the bounded hidden coordinates of the good positions give the assertion.

For all sufficiently small $`\delta`$, the set $`H_\delta`$ is unbounded in real coordinate, by §1 and the uniform unit bound. The direction $`u`$ then belongs to the real span of $`H_\delta`$ since $`h/L(h)\to u`$ as $`|L(h)|\to\infty`$ in $`H_\delta`$. In particular $`u`$ is determined by the frequency data, with no need to choose the cocycle centers measurably across components.
