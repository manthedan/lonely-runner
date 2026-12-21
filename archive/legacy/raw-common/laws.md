# The two probability bounds

[Statement and notation](README.md) · [Global inequalities](checks.md)

## 1. The midpoint and the earlier indicator

For any of the four displacements the bounded scaled velocities on each positive-density fixed layer follow from empirical tightness and the slab bound in [the displacement argument](../mixed-subcover/setup.md#3-displacements-and-mixed-products). Take time uniform at the midpoint. On a retained layer, $`N\tau v`$ is a bounded affine form of the normalized coordinates, with limiting coefficients after extraction. This gives the continuous width used in [the midpoint line calculation](../positive-grid/common.md#2-the-finite-line-calculation). Earlier or later decisions on $`G`$ at any fixed finite set of multiples of the displacement are measurable in the distinguished observations there, including the horizontal colors. Rounding the widths on each layer leaves the same single-column tests as in the cited calculation. Null error boundaries justify removal of the rounding.

Use [the substitution lemma at polynomial height](../free-colors/README.md#3-adding-the-colors-and-passing-to-the-counts) and the mixed input in §1 of the [statement](README.md#1-criterion). The former supplies the sparse pair law and the single mean with any two additional line patterns, and the latter supplies the unconditional two-sparse, one-structural formula. Apply [the finite line laws](../line-probabilities/finite.md) and [the sorted exhaustion](../line-probabilities/limit.md) with the bounded distinguished observations retained. The expected tail control is unchanged by shortening, since the widths decrease and the elections still choose the largest interval at a center. In exhaustion inside a class, changing its elected interval can alter the common count only at a center where the newly eligible interval itself contributes. The endpoint domination for the mixed products is as in [the two-time argument](../mixed-subcover/setup.md#3-displacements-and-mixed-products). In particular for conditional single and pair identities one may apply the exhaustion with the original endpoint counts as dominating variables and with the finite observations included. This gives the following version of the midpoint law.

There is a decreasing sequence $`Z=(p_i)`$ independent of $`e`$, with $`y=\sum_i I_i`$, such that conditional on $`Z,e`$ any three distinct indicators are independent with respective probabilities $`p_i`$. The conditional mean of $`x`$ stays $`h`$ after any two of these indicators are observed, and $`\mathbb E[(x)_2\mid Z,e]=h^2`$. Also

```math
\mathbb E\sum_i p_i=r,\qquad
\mathbb E\sum_{i\ne j}p_i^a p_j^b
  =\mathbb E\sum_i p_i^a\,\mathbb E\sum_j p_j^b
  \qquad (a,b\in\{1,2\}).
```

This is the first weighted pair calculation on the structural factors. These facts give (3) of the statement in the common counts. Use $`\mathbb E (x)_2y=h^2r`$ only unconditionally.

## 2. Starting outside the one-dimensional union

We need just one direction of [the departure argument](../mixed-subcover/mesh.md). Let $`\rho`$ be the limiting mean of intervals lost in $`W,P`$ combined over $`\tau`$, so $`\rho\le s`$. At times separated by $`\tau/J`$ with fixed integer $`J\ge1`$ take the stationary sequence of $`G`$-hit indicators $`e_j`$ with $`e_0=e`$. Let $`L_j`$ count winning intervals from $`W,P`$ at step zero gone by step $`j`$, and $`A_j`$ those at $`j`$ absent at zero. Their common mean $`r_j`$ is increasing in the weak sense and concave with $`r_0=0`$, $`r_J=\rho`$, from the minimum of length and displacement. In this section $`r_0`$ refers only to this sequence. Tightness gives $`\delta=r_1\to0`$ as $`J\to\infty`$.

Use the conditional pair laws of [the displacement setup](../mixed-subcover/setup.md#3-displacements-and-mixed-products). In the limit, given the indicator sequence, the mean of $`(L_j-L_i)A_v`$ is $`(r_j-r_i)r_v`$ for fixed $`0\le i\le j`$, $`v\ge0`$. The tests are disjoint on an individual interval. For each fixed finite set of steps one lift suffices and a departed original interval cannot return. These statements extend to the countable collection by joint extraction and increasing finite conditioning.

On $`e=0`$ let $`i_*`$ be the last zero of the indicator through step $`J`$. If there is no common residual interval, every original residual interval has departed and at least one existed. Group the possible last departures up to $`i_*`$ by successive zero indices $`(i,j]`$. A last departure there forces an arrival at $`j`$ by coverage, so the conditional contribution is at most

```math
\sum_{(i,j]}(r_j-r_i)r_j
  =\frac12 r_{i_*}^2+\frac12\sum_{(i,j]}(r_j-r_i)^2.
```

Taking the sum of squares as zero off $`e=0`$, its expectation is at most $`\rho(\delta+g\rho)`$ by [the estimate after (18)](../mixed-subcover/mesh.md#1-an-inactive-starting-point).

Replace $`r_{i_*}^2`$ by $`\rho^2`$. If $`i_*<J`$, the extra charge for a last departure beyond $`i_*`$ can now be bounded by looking as far as the next zero after $`J`$. Indeed if the run of ones containing $`J`$ has age $`a=J-i_*`$ and length $`l`$, the arrival at $`v=J+l-a+1`$ gives the additional bound

```math
(\rho-r_{i_*})\left(r_v-\rho+(\rho-r_{i_*})/2\right)
  \le \rho^2 a(l+1)/J^2
```

by concavity. A run with a beginning is almost surely finite by stationarity. If $`\pi_l`$ is the probability of a run of length $`l`$ beginning at a specified location, each possible age costs at most $`\pi_l`$. By [the run summation](../mixed-subcover/mesh.md#3-looking-beyond-the-terminal-time), using only the forward direction, the extra expectation is at most $`\rho^2(1+1/J)^2g/2`$. Thus

```math
\Pr(e+x+y=0)\le
  \tfrac12(1-g)\rho^2+\tfrac12\rho(\delta+g\rho)+
  \tfrac12\rho^2(1+1/J)^2g.
```

Let $`J\to\infty`$ to obtain the first part of (6).

## 3. Structural turnover with a linear pair cutoff

We prove $`\Pr(y=0)\ge 5/8-r/2`$. We give the pair step because the [turnover proof](../positive-grid/turnover.md#1-a-lower-bound-for-a-structural-miss) uses a stronger height separation. We have only $`o_J(N^2)`$ pairs at height at most $`JN`$, for every fixed $`J`$.

Use the finite midpoint count. For $`r\le1/2`$ the union bound suffices. Otherwise choose $`0<b\le2/N`$ so the mean loss at displacement $`b`$ is $`1/2`$. Average over $`u`$ uniform in $`[b,(1+\epsilon)b]`$, $`0<\epsilon<1`$. The departure and arrival counts $`D,A`$ at fixed $`u`$ have common mean $`v(u)\in[1/2,(1+\epsilon)/2]`$. We show

```math
\mathbb E DA\le \mathbb E v(u)^2+o_\epsilon(1).
```

For speeds $`v,w`$ put $`L\ge l`$ equal to the two **original** lengths $`2/(Nv),2/(Nw)`$ in decreasing order. For the shortened intervals at the two speeds let $`K(z)`$ be the mean over $`u`$ of the overlap length of the departure test at center zero and arrival test at center $`z`$, both read at the old time on the real line. Equal centers contribute zero by nesting. With $`B=\max(L,b)`$, this kernel is supported on $`|z|\le 4B`$ and its supremum and total variation are

```math
O_\epsilon(l L/B).
```

Indeed if $`b\le2L`$, for each displacement the test intervals have lengths at most the respective original lengths. The translated overlap is trapezoidal with variation at most $`2l`$. For $`b>2L`$ they are just the full shortened intervals, one translated by the displacement. The average convolves their overlap, of integral at most $`Ll`$, with a uniform interval density of variation $`2/(\epsilon b)`$.

Apply the [marked prefix estimate (7)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) to the two signs separately with mesh $`1/M`$, $`M=\operatorname{lcm}(v,w)`$, multiplicity $`d=\gcd(v,w)`$ and $`T_0=4BM`$. This is admissible for large $`N`$ since $`LM=2H(v,w)/N`$ and $`B\le2/N`$. The marks are the two gcd-dependent winner masks. For the nonexceptional pairs of that estimate, as $`H(v,w)/N\to\infty`$, partial summation and the mesh integral comparison cost

```math
o_\epsilon(d BM\cdot l L/B)=o_\epsilon(1/N^2).
```

The same expression with big O bounds both contributions on every pair, since the number of nonzero mesh points in range is at most $`8BM`$. Thus the small-height pairs and the exceptional large-prime pairs cost arbitrarily little by the cutoff hypothesis and the summable exceptional bound in the cited proof. The main term uses independent mask fractions and $`dM\int K`$, exactly the averaged product of the two single means. This proves the desired pair estimate, including the diagonal.

If $`y_N,y'_N`$ are the old and new counts, stationarity gives

```math
2\mathbb E|y_N-1|\ge\mathbb E|D-A|
  \ge 2\mathbb E(v(u)-v(u)^2)-o_\epsilon(1)
  \ge (1-\epsilon^2)/2-o_\epsilon(1).
```

Use $`\mathbb E|y_N-1|=\mathbb E y_N-1+2\Pr(y_N=0)`$ and let $`\epsilon\downarrow0`$ after the limit. Finally

```math
\Pr(e=1,y=0)\le\mathbb E e(1-y+(y)_2/2)=g(1-r+r^2/2).
```

Subtracting from the turnover bound and also using the union bound conditional on $`e=0`$ proves the second part of (6).
