# Attaching independent random variables at points

[Results](README.md) · [Operator lemma](multiplier.md) · [Poisson input](poisson.md)

## 1. Hypotheses

Use $`G`$ as in the [locality lemma](multiplier.md#1-a-criterion). Work with a random background $`B`$ on a standard Borel space, including a simple point process $`Y`$ of finite intensity on $`G`$. At its points $`y`$ there are random variables $`U_y`$ which, conditionally on $`B`$, are independent uniform variables on $`[0,1]`$.

Let $`X`$ be a nonnegative random measure on $`G`$, for now without extra marks. Assume the following.

* The joint law of $`B,U,X`$ is stationary by translations in $`G`$ and preserved by simultaneous positive rational dilations. The actions are measurable, with their usual composition law. The variables $`U`$ follow their carrier points and their values do not change.
* $`X`$ has finite intensity, finite mixed moments $`\mathbb E[Y(C)X(D)]`$ for compact $`C,D`$, and satisfies for all bounded compactly supported Borel $`f`$

```math
\mathbb E|X(f)-\mathbb E X(f)|^2
  \le C_0\|f\|_2^2. \tag{5}
```

For instance, the variance bound holds for constant intensity and factorial product pairs. In the latter case the mixed moments hold if $`Y`$ has finite local second moments. No factorial identity for joint observations of $`X,Y`$ is required.

**Attached variables theorem.** The measure $`\mathbb E[X\mid B,U]`$ off $`Y`$ is $`\mathbb E[X\mid B]`$ there. Its mass at each point $`y`$ of $`Y`$ is a measurable function of $`B,y,U_y`$ alone.

In particular, if $`X`$ is a function of $`B,U`$ then the independent variables can affect the output only at their own points. All assertions extend to marked measures by testing a countable family of determining mark sets, assuming (5) for these restrictions. Mark values are fixed under the actions. For conditional independent inputs of varying distributions known from $`B,y`$, equivariantly, one can first simulate these inputs using the uniforms. Equivalently use the order and product decompositions below directly for their conditional product law.


## 2. The orthogonal increments

Give the points independent auxiliary priorities $`R_y`$ uniform on $`[0,1]`$, given all original data. For any square integrable variable $`H`$ let

```math
\Delta_y H=
  \mathbb E[H\mid B,R,(U_z)_{R_z\le R_y}]
  -\mathbb E[H\mid B,R,(U_z)_{R_z<R_y}].
```

The indicated variables with a distinguished point can be defined simultaneously by measurable enumeration from $`B`$. Use an arbitrary enumeration, as the priorities specify the comparisons. For $`H`$ depending on the original data, put $`H_1=\mathbb E[H\mid B,U]`$, $`H_0=\mathbb E[H\mid B]`$. We have

```math
H_1-H_0=\sum_{y\in Y}\Delta_y H,\qquad
\mathbb E\sum_{y\in Y}|\Delta_y H|^2
  =\mathbb E|H_1-H_0|^2. \tag{6}
```

Indeed, given $`B,R`$, the differences apply to the function $`H_1`$ of the independent coordinates, with conditional mean $`H_0`$. They are orthogonal projections with mutually orthogonal ranges for the distinct priorities. For functions of finitely many coordinates the sum telescopes by independence. Such functions are dense, proving (6) including mean square convergence without needing a first priority. These conditional constructions commute with translations and dilations by uniqueness of conditional expectations and the invariant priority comparisons.


## 3. Applying the operator lemma

Use the measure on samples with a distinguished $`y\in Y`$ given by expectation of the sum over such points. Pass to coordinates $`(y,w)`$ with $`w`$ the sample translated by $`-y`$, keeping the distinguished root at zero. One need retain only $`B,U,R`$ here. This gives a product $`dy\,dW(w)`$ by stationarity and Haar uniqueness. The measure on rooted samples is finite by the intensity bound. Dilating rooted samples acts on $`W`$ by a measure preserving action $`D_q`$, since the original dilations preserve the joint law and preserve $`dy`$.

Use the operator

```math
(Tf)(y,w)=\Delta_y X(f)
```

in these coordinates. Equations (5) and (6) bound its norm by $`\sqrt{C_0}`$, so it extends from the bounded compactly supported tests to $`L^2(G)`$. The coordinate construction and covariance of the increments give both intertwining properties in [the locality lemma](multiplier.md#1-a-criterion).

Let $`\gamma`$ be the measure defined by

```math
\mathbb E\sum_{y\in Y}\int h(y,z-y)\,X(dz)
  =\iint h(y,d)\,dy\,d\gamma(d)
```

for nonnegative $`h`$. Again this uses stationarity. The mixed moment hypothesis gives local finiteness, and $`\gamma`$ is invariant by dilation. We have

```math
\begin{aligned}
  |\langle Tf,g\otimes u\rangle|
  &\le \|u\|_\infty\mathbb E\sum_{y\in Y}|g(y)|\,|\Delta_y X(f)|\\
  &\le 2\|u\|_\infty\mathbb E\sum_{y\in Y}|g(y)|\,X(|f|).
\end{aligned}
```

Indeed the weights $`|g(y)|`$ in the enumeration are measurable in $`B`$, so we can use positivity for both conditional expectations. Thus [(1)](multiplier.md#1-a-criterion) holds with $`\rho=2\gamma`$. Consequently

```math
\Delta_y X(f)=f(y)v_y \tag{7}
```

for some square integrable function of the rooted observation, written $`v_y`$ in the original coordinates. As an identity of locally finite signed measures the increment is $`v_y\delta_y`$. Take indicators in a countable determining family first. Conditional measures used for the two terms are locally finite almost surely by their finite expectations on compact boxes, using the enumeration.


## 4. Depending only on the mark at the same point

To finish, (7) also implies that $`v_y`$ depends only on $`B,y,U_y`$. Here we use randomness of the priorities. For fixed $`B`$ and test $`f`$, expand $`H_1=\mathbb E[X(f)\mid B,U]`$ into the orthogonal sum over finite subsets $`S\subset Y`$ of terms depending on $`(U_z)_{z\in S}`$ with mean zero in each of these coordinates separately. For finite products this follows by expanding each variable into its expectation and its centered part, and finite subsets suffice by density. The coefficients do not depend on $`R`$. The term for $`S\ne\varnothing`$ contributes precisely to $`\Delta_y`$ at the largest priority in $`S`$.

For $`y`$ outside a fixed test set $`A`$ and $`f=1_A`$, (7) makes this increment zero. Every $`y\in S`$ has positive probability of being last in $`S`$. Orthogonality therefore makes each nonconstant term vanish unless $`S\subset Y\cap A`$. This holds simultaneously for a countable family of relatively compact sets generating the Borel sets and separating the points, for instance half-open real intervals with rational endpoints times compact open finite cells. Apply this to a countable basis, allowing differences. In particular the conditional mean measure on any such $`A`$ depends only on $`B`$ and the variables over $`Y\cap A`$.

Given $`B`$, the set $`Y`$ is locally finite. The sets of this family avoiding $`Y`$ determine the conditional mean measure off $`Y`$, and a shrinking sequence around any $`y\in Y`$ containing no other point gives its mass using just $`U_y`$ and $`B`$. These choices can be made measurably by enumeration. The measure off $`Y`$, already measurable in $`B`$, equals the restriction of $`\mathbb E[X\mid B]`$ there by iterated conditioning. This proves the theorem.
