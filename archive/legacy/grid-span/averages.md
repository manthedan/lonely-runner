# Averaging at moving ends

[Main results and proof index](README.md)

Let $`F`$ be the indicator of missing the grids, as in [the span comparison](spans.md#1-the-comparison). We use its approximation in $`L^2`$ to arbitrary accuracy by avoidance of finitely many grids at pairwise separated steps, with a fixed multiple of $`N`$ as the index bound. Each approximation satisfies [the external first moment hypotheses](../grid-remainder/moment.md#1-setup) with the retained labels $`W`$.

## 1. The averaging formula

Use $`A,B`$ which are Boolean combinations of at most $`k`$ translates of $`F`$, including constant tests. Here $`k`$ is fixed, the shifts may depend arbitrarily on $`N`$ and no separation between the shifts is assumed. Let $`1<T\le2`$ be fixed. For each retained center $`n/v`$ form $`e=n/v\pm s/(Nv)`$, with a fixed orientation. Take deterministic intervals

```math
R_v(s)\subseteq[-2/(Nv),2/(Nv)]
```

whose two endpoints are Lipschitz in $`1\le s\le T`$ with constant at most $`C/(Nv)`$ for a fixed $`C`$. Empty intervals are permitted, for example by coincident endpoints. Intersections with a fixed interval can always be represented by clipping the two endpoints. Then

```math
\begin{aligned}
  &\int_1^T \frac{ds}{s^3}\sum_{v\in W}\sum_{n\in E_v}
    B(e)\int_{R_v(s)} A(e+r)\,dr\\
  &\qquad =
    \int_1^T \frac{ds}{s^3}\sum_{v\in W}|E_v|
    \int_{R_v(s)}\int B(t) A(t+r)\,dt\,dr+o(1).
\end{aligned} \tag{1}
```

The error is uniform in all choices with these bounds.

## 2. Simultaneous approximation in the averaging length

Write $`U_H A(t)=H^{-1}\int_0^H A(t+r)\,dr`$ for $`H>0`$, and likewise for the opposite orientation. For every $`\epsilon>0`$ we may partition the lengths into boundedly many intervals and choose a length $`R_N(H)`$ constant on each interval with

```math
\limsup_N\left\|\sup_{H>0}
|U_H A-U_{R_N(H)}A|\right\|_2<\epsilon. \tag{2}
```

The choices may depend on $`N`$. We give the argument including the case of multiple translates.

First replace the grid avoidance event by any sufficiently accurate finite approximation. The $`L^2`$ error in the Boolean combination is small by the union bound. Its cost in (2) is bounded by twice the $`L^2`$ norm of the one-sided maximal function of the absolute error, so we can return to the original tests by the Hardy–Littlewood maximal theorem on the circle. Longer intervals are controlled by the mean. For a fixed finite approximation we can expand the Boolean combination as a finite linear combination of products of shifted grid tests. It suffices to treat the products, using common bins and representatives below.

At step $`g_i`$ put $`H_i=1/(N^2g_i)`$. For $`D>1`$ split the union of the bands $`[H_i/D,DH_i]`$ into finitely many bins of ratio at most $`1+\eta`$, with bounded number for fixed $`D,\eta`$. On a bin of this type, any two averages of a one-bounded function differ by at most $`2\eta`$ pointwise. On each complementary interval the factors split into fast ones with $`D H_i<H`$ and slow ones with $`H_i>D H`$. Denote the corresponding products by $`A_f,A_s`$, with empty products equal to one.

Outside a set of measure $`O(1/D)`$, the slow product is unchanged by any displacement of magnitude at most any $`H`$ in that complementary interval. Each of its factors has $`O(N^2g_i)`$ endpoints, whose $`H_i/D`$ neighborhoods suffice. Constants may depend on the finite approximation. For a nonempty fast family let $`h_0=\sqrt D\max_{\mathrm{fast}} H_i`$. We claim

```math
\lim_{D\to\infty}\limsup_N
  \left\|U_{h_0} A_f-\int A_f\right\|_2=0. \tag{3}
```

Indeed its squared norm is the mean covariance of two translates with shifts $`u,v`$ independent uniform on $`[0,h_0]`$. Between any phase $`\alpha`$ of the first copy and $`\beta`$ of the second at a common step $`g_i`$, for fixed positive integers $`l,R`$ we have

```math
\Pr\left\{N^2\|l(\alpha-\beta+g_i(u-v))\|\le R\right\}
  \ll \frac{R}{N^2}+\frac{R}{N^2 l g_i h_0}.
```

The same holds with the opposite orientation. This tends to zero along any sequence $`N,D\to\infty`$. Different steps are already separated. If (3) failed, boundedness and this probability estimate would allow deterministic shifts on a subsequence with absolute covariance bounded away from zero and avoiding all these events through a slowly growing cutoff on $`l,R`$. Pass further to the [phase classes](../grid-remainder/shifts.md#1-phase-classes) of all the resulting observations together. Every class at each step belongs to a single copy. Within a class the shifted tests are read at its representative with fixed rational columns and bounded convergent shears as in that reduction.

The [separation theorem with phases](../grid-independence/separate.md#1-phases-and-observations) therefore factors the two copies in the limit, a contradiction. The original tests are periodic modulo one so the longer observation period gives the same integrals. This proves (3).

Uniformly on the complementary interval,

```math
|U_H A_f-U_H U_{h_0} A_f|\le 2h_0/H\le 2/\sqrt D.
```

Apply the maximal theorem to the centered expression in (3). It follows that $`U_H(A_f A_s)`$ is approximated on this whole interval by $`A_s\int A_f`$, with the $`L^2`$ norm of the supremum error tending to zero. The conclusion is immediate if the fast family is empty. There are only finitely many splits for our finite approximation. Choosing one length per complementary interval, taking $`D`$ large and $`\eta`$ small and using the finite approximation proves (2).

## 3. Applying the first moment

For a retained count $`X`$ as in [the outside first moment](../grid-remainder/moment.md#1-setup), with arbitrary deterministic intervals in a fixed bounded range, we have uniformly in $`R>0`$

```math
\int X B U_R A=(\mathbb E X)\int B U_R A+o(1).
```

For finite grid approximations apply [the shifted first moment](../grid-remainder/shifts.md) at each displacement uniformly and integrate. Cauchy and the uniform second moment of $`X`$ permit returning to the actual tests. Deterministic coefficients in $`[0,1]`$ on the rows of $`X`$ are allowed by integration over their superlevel sets.

In (1) first freeze the intervals $`R_v(s)`$ and weight $`s^{-3}`$ on a fine fixed partition of $`[1,T]`$. This costs $`O_C(\text{mesh})`$ on either side by the Lipschitz bound and $`\sum_v|E_v|/(Nv)\le1`$. On a fixed piece $`J`$ subtract two integrals from zero to an endpoint. It suffices, after splitting the signs, to handle a contribution with inner integral $`H_v U_{H_v} A(e)`$, where $`0<H_v\le 2/(Nv)`$ is fixed for that row and either orientation may be used. Rows with zero lengths cost nothing.

Use (2) to replace the average at $`H_v`$ by the representative average. On the left change variables from $`s`$ to $`e`$. In absolute value the error is bounded by the integral of the supremum error in (2) times twice the enclosing retained count with errors in $`[-T,T]`$, since the Jacobian gives weight $`NvH_v\le2`$. This is $`O(\epsilon)`$ in upper limit. The error on the right is also $`O(\epsilon)`$ by the sum of weights. With a common representative on each bin the first moment just proved applies on the left to the count at time $`e`$ with scaled errors in $`\pm J`$ and row coefficients $`NvH_v/2`$ on the relevant rows, zero elsewhere. Its mean times two is $`|J|\sum_v |E_v|H_v`$ on those rows. This gives the required right side with the representative average. Sum over the bounded number of bins and send the errors to zero, taking the mesh limit last. Every argument applies to arbitrary sequences of shifts and intervals, proving the uniform assertion.
