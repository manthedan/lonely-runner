# A mixed estimate for incidences near fractions

[Graph argument](graph.md#4-exact-rational-centers-at-both-ends)

## 1. Statement

Use $`\lesssim`$ as in [the graph lemma](graph.md#1-the-graph-lemma), allowing losses $`H^{o(1)}`$. All scale parameters below are at least one and polynomially bounded in $`H`$.

Take two families of points on the circle. In family $`i=1,2`$ take $`\lesssim K_i`$ points at mutual distances $`\gtrsim1/X_i`$. Take $`D`$ indices, each carrying a denominator in each role. In role $`i`$ let the denominators have dyadic scale $`Q_i`$, with $`D_i`$ distinct denominators. Suppose every one of these denominators has $`\gtrsim n_i`$ points of family $`i`$ within distance $`\lesssim U_i/X_i`$ of reduced fractions of that denominator. We allow different numerators for different points.

Write $`P_i=Q_i U_i`$. Take a common scale $`W`$ with

```math
(D/D_i)P_i\lesssim W,\qquad
  \frac{W}{X_i},\quad\frac{\sqrt{K_1 K_2}\,W^2}{X_1 X_2}
  \quad\text{saving fixed powers}. \tag{15}
```

Here and below saving a fixed power means bounded above by $`H^{-\sigma}`$ for some fixed $`\sigma>0`$.

**Lemma 3.** If both $`D_i n_i/K_i`$ grow by fixed positive powers, then

```math
\frac{D n_1 n_2}{\sqrt{K_1 K_2}\,W}
```

saves a fixed power.

## 2. An estimate for one family

Suppress the role index on $`Q,P,U,X,K,n`$, writing $`D_*`$ for the number of distinct denominators. We show

```math
\frac{D_* n}{K}\lesssim
  \frac{D_* P}{X}+
  \frac{D_*^{1/4} P^{5/4}}{\sqrt{n X}}. \tag{16}
```

Keep a common $`\asymp_* n`$ incidences per denominator, then points of comparable degree $`z`$ accounting for $`\gtrsim D_* n`$ incidences. Thus $`z\gtrsim D_* n/K`$ grows by a power. At each incident point of denominator $`q`$ there is a unique reduced numerator modulo $`q`$ since $`P/X`$ saves a power. Each other incident denominator $`\rho`$ furnishes a witness

```math
a\rho\equiv j\bmod q,\qquad
0<|j|\le J,\quad J\asymp_* QP/X,
```

with $`a`$ this numerator. Subtract the reduced fractions on real lifts near the point. Distinct denominators force a nonzero difference, so we may take $`J\ge1`$. Spacing of fractions of denominators $`\asymp Q`$ gives

```math
D_* n/K\lesssim z\lesssim QP/X. \tag{17}
```

Now apply the [witness calculation §§2–4](../square-root-grid/occupancy.md#2-counting-witnesses) through the estimate preceding its final ratio comparisons. To match notation, $`D_*`$ here is its $`D`$ and the weights $`w_q(a)`$ count kept incidences. They have sum $`\lesssim n`$ and maximum $`\lesssim U`$ per denominator, by selection and spacing. The witness count is $`\gtrsim D_* n z`$ since each point has comparable degree $`z`$. These steps of the calculation require only these incidence bounds and the displayed witness ranges with $`J/Q`$ saving a power. Indeed whenever the common divisor $`g`$ in that calculation divides a witness, $`Q/g\gtrsim X/P`$ grows by a power. Neither an upper bound $`P\lesssim K`$ nor its hypothesis on assignments enters the character estimates.

The resulting estimate is

```math
D_* n z\lesssim
D_*^2 n J/Q+D_*^{5/4}Q^{1/4}\sqrt{n U J}.
```

Divide by $`D_* n`$ and use $`U J\asymp_* P^2/X,\ Q\le P`$. This proves (16).

## 3. Combining the estimates

Suppose first the first term of (16) suffices up to subpowers on side $`i`$. Then $`n_i\lesssim K_i P_i/X_i`$. On the other side $`j`$, (17) gives

```math
D n_j\lesssim
(D/D_j)K_j P_j^2/X_j
  \lesssim K_j W^2/X_j.
```

Multiplication bounds the ratio of Lemma 3 by $`\lesssim\sqrt{K_1 K_2} W^2/(X_1 X_2)`$, as desired.

Otherwise we may use the second term on each side. It gives

```math
D_i^{3/4}n_i^{3/2}\lesssim K_i P_i^{5/4}/\sqrt{X_i}.
```

As $`(D/D_i)P_i\lesssim W`$, we may replace $`D_i`$ by $`D`$ and $`P_i`$ by $`W`$ together. Multiplying the two bounds now gives

```math
\left(\frac{D n_1 n_2}{\sqrt{K_1 K_2}\,W}\right)^{3/2}
  \lesssim \frac{(K_1 K_2)^{1/4} W}{\sqrt{X_1 X_2}},
```

again a fixed power saving. The comparisons can be made at each scale with the larger term in (16), so the conclusion holds throughout.
