# Matching two rooted configurations

[Statements](README.md) · [Finite laws](finite.md)

## 1. Conditional laws

Write $`T_g`$ for subtracting $`g\in G`$ from all positions and $`D_q`$ for dilation by $`q\in\mathbb Q_{>0}`$. Denote the law of the configuration by $`P`$, the conditional law given the translation-invariant field $`\mathcal H`$ by $`P_m`$ and the distribution of the component $`m`$ by $`\rho`$. Use a standard Borel representation, with $`m`$ including the conditional law itself. Almost every $`P_m`$ is translation invariant. Rational dilations permute these laws by uniqueness of the conditional distributions, preserving $`\rho`$.

In each such law the first intensity is $`dg\,\alpha(db)`$. For instance average the counts of marks in any fixed Borel test over expanding product boxes in $`G`$. The count divided by box volume tends in mean square to the prescribed rate by product pairs. Conditional expectations given $`\mathcal H`$ use the same conditional rate at every volume, by stationarity. Use countably many determining tests.

The atoms for (1) may be listed measurably given $`m`$, by listing the atoms of each finite measure, for instance via quantiles in a real Borel coding. Write $`\Gamma_m`$ for their countable generated subgroup. The atom set is unchanged under $`m\mapsto D_qm`$, since dilation leaves the labels fixed and scales the windows of (1), and we use an exhaustion containing every compact set. Translation invariance allows any unit-volume box for the first point in (1). Thus the label graph is measurable and travels with the points.

## 2. Rooting

For each conditional law take the Palm probability $`P_m^0`$. We use the formula

```math
\int \sum_{x\in X} f(x,T_xX)\,dP_m(X)
  =c\int_G\int f(u,\xi)\,dP_m^0(\xi)\,du \tag{3}
```

for nonnegative tests. To see it, at a fixed bounded test in the second variable the measure on the first is translation invariant and finite on compact sets. Taking its mass in a fixed unit box and dividing by $`c`$ defines the measurable family of probabilities in (3). The configurations $`\xi`$ have a point at zero. Their laws transport under rational dilations along with $`m`$ since these dilations preserve volume on $`G`$.

The symmetry for moving the root is

```math
\int\sum_{x\in\xi} f(\xi,x)\,dP_m^0(\xi)
  = \int\sum_{x\in\xi} f(T_x\xi,-x)\,dP_m^0(\xi). \tag{4}
```

Indeed sum over two points $`u,v`$ of the original process, evaluating $`f(T_uX,v-u)`$. Requiring $`u`$ in the unit box gives the left side times $`c`$. Requiring $`v`$ there instead gives the same integral by (3), since the translated box for $`u`$ has the same volume at each fixed displacement. Swapping the two points then gives the right side times $`c`$.

Draw $`m`$ with law $`\rho`$. Draw $`\xi,\xi'`$ independently from $`P_m^0`$ given $`m`$. Match $`x\in\xi`$ to $`x'\in\xi'`$ when

```math
B_x-B_0=B'_{x'}-B'_0.
```

Each point has at most one partner. The two origins are matched.

Use $`\omega`$ for the data consisting of $`\xi`$, the marked subset $`W\subset\xi`$ of points with partners, their partners' marks, and the array

```math
C_{xy}=y'-x' \quad(x,y\in W)
```

of partner differences. In particular the location of the second origin is not extra data in $`\omega`$. The operation $`T_g`$ moves the first points by subtraction and carries the matched data with them. Dilation multiplies positions and differences by the same rational, fixing all marks. Write $`\pi`$ for the law of $`\omega`$. It is dilation invariant and satisfies

```math
\int\sum_{x\in W} f(\omega,x)\,d\pi
  =\int\sum_{x\in W} f(T_x\omega,-x)\,d\pi. \tag{5}
```

Indeed the sum over matches is a double sum with an equality test on the two label increments. Apply (4) independently in both copies. The equality is unchanged when both increments are negated, and every other match persists under the simultaneous rerooting since the same offset is subtracted on the two sides. The stored differences remain the same.

## 3. Inverting the rooted law

On unrooted data of the same type with $`W\ne\varnothing`$ choose measurable weights $`w(x,\omega)\ge0`$ summing to one on $`W`$. For example take the first point of $`W`$ in a measurable enumeration. Define a measure $`Q`$ by

```math
\int F\,dQ
  =\int\!\!\int_G w(u,T_{-u}\omega) F(T_{-u}\omega)\,du\,d\pi.
```

We claim

```math
\int\sum_{x\in W} f(x,T_x\omega)\,dQ
  =\int_G\int f(v,\omega)\,d\pi\,dv. \tag{6}
```

Indeed on substitution, write the matched points in the integrand as $`u+x`$ for $`x\in W(\omega)`$. Set $`v=u+x`$ in that summand to obtain at each $`v`$ the integrand

```math
\sum_{x\in W(\omega)}
w(v-x,T_{x-v}\omega) f(v,T_x\omega).
```

Apply (5) to replace it in the integral by

```math
\sum_{x\in W(\omega)}
w(v+x,T_{-v}\omega) f(v,\omega)= f(v,\omega).
```

This proves (6).

The measure $`Q`$ is sigma-finite by (6), since the matched count on a compact box has integral equal to its volume. Formula (6) also determines $`Q`$ by weighting the sum to count each sample once. Hence $`Q`$ is translation invariant and dilation invariant, since applying either transformation gives the same right side after the change of variables.

Its projection to the first configuration is absolutely continuous with respect to $`P`$, in the sense of null sets. Indeed the first rooted configuration under $`\pi`$ has law $`\int P_m^0\,d\rho`$. If an event is null under $`P`$, its count with one point marked in any box is zero. Apply (3) and exhaust the boxes. The event has zero integral even before including $`w`$ in the definition of $`Q`$.

The measure $`Q`$ need not be finite. The next step shows that all the data with more than one match are accessible in finite invariant laws.
