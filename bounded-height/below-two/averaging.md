# From local gaps to an unconditional speed count

[Main results and proof index](README.md)

Use the hypotheses and notation of the [main theorem](README.md). We write $`W=24/35`$, $`c=1/3`$ and $`U=U_{210}`$. The [lower test](partners.md) in each allowed speed law $`\eta`$ at a lower gap in $`U`$ is

```math
\tfrac32s\ \ge\ D_\eta+\tfrac12 B_{0,\eta}(s)+E_\eta(s). \tag{1}
```

Here $`B_{0,\eta}`$ integrates below two conditional on $`U`$, so $`B_{0,\eta}'\le1`$. We prove the required transfer over primes at least eleven and then choose the shift.

## 1. Denominator masks and speed masks

Use two copies of the random set of primes $`p\ge11`$ with independent inclusion probabilities $`1/p`$. Each is the divisibility mask at these primes under Haar probability. Write $`T`$ for the denominator mask and $`S`$ for the speed mask. Let $`K_T`$ average over speeds conditioned on $`S\cap T=\varnothing`$, with the other coordinates unchanged. This conditioning has positive probability for almost every $`T`$ since $`\sum_{p\in T}1/p`$ has finite expectation.

At a specified speed mask $`S`$ let $`D(S),B_0(S,x), E(S,x)`$ be the corresponding conditional quantities. For example $`B_0(S,x)`$ integrates $`F`$ over $`2-x<v<2`$ conditional on $`U`$ and the stated mask, using its actual conditional digits. In particular $`D_\eta=K_T D`$ and $`B_{0,\eta}(x)=K_T B_0(\cdot,x)`$ for the unweighted law at mask $`T`$.

On the denominator side put $`b_T(x)=B_0(T,x)`$. Thus $`f_T(s)=b_T'(s)`$ is the mean occupancy at $`2-s`$ on $`U`$ conditional on $`T`$. We write $`\bar B_0(x)=\mathbb E b_T(x)`$, $`\bar D=\mathbb E D(S)`$, with the same overbar convention for other unconditioned quantities. In particular

```math
\bar D=3(1-\bar M)+\bar H(c)\ge0,\qquad
W\bar B_0(c)=3\int_{\substack{2-c<v<2\\v\in U}}F(v)\,dv.
```

The variable $`v`$ includes all compact labels.

At almost every lower depth $`s`$ with $`f_T(s)<1`$, the ordinary test (1) holds for $`K_T`$. For the [ordinary and tagged rates](weights.md) at an active prime $`p\notin T`$, the corresponding tilted test holds when $`f_T(s)<u`$ at the indicated level $`u`$. Indeed one can fix the inactive denominator labels to make the mean among the active units less than $`u`$, and work on a slice where all required almost-everywhere implications hold. The resulting prices depend on the mask and the chosen rate alone. These arguments use disintegration of the original profile throughout.

## 2. The endpoint comes from above two

We need the following endpoint in every speed law used in §1,

```math
D_\eta+\frac W3 B_{0,\eta}(c)\ \le\ c. \tag{2}
```

There is no assumption of a lower gap at depth $`c`$.

For clarity we recall how to apply the [upper row argument](../application.md#3-summing-without-loss-at-the-fold) and the [reflection tables](../reflection/tail.md) here. Take a denominator in $`U`$ at $`2+d`$ with $`d>c`$ approaching $`c`$. Its density is zero, so all active unit sums are available. Use only the upper calculation of those papers. In particular use their upper potentials, with both child orders allowed. No restriction at five or seven is needed for this step. Keep the exact denominator labels at these primes and use uniform speed labels there. The denominator is a unit, so primitivity holds at both primes. Each reflected or multiplied position in the upper proof has its prescribed uniform marginal there, and the fold transports the ordered ordinary pair to the prescribed pair at the child. The same reasoning at the other inactive primes uses the unit condition on the speed precisely at the divisors of the denominator. At the prime determining a tag, the transition and any swap are exactly those of the [tagged upper table](../reflection/tail.md#3-a-weight-depending-on-an-earlier-prime).

Here is one justification for using those finite upper potentials directly on the active $`p`$-adic coordinate. For given hole sets in that proof approximate the two inputs and the two child sets by cylinders of relative density above $`3/4`$ in each set. At a sufficiently fine common level they have the prescribed finite avoidance relation. Otherwise take independent lifts of a witnessing input residue pair. Its sum is a unit, and the two inputs and the forbidden child entry each lie in the required set with failure probability below $`1/4`$, since each indicated linear form lifts uniformly. This contradicts the almost-everywhere avoidance. The terminal inequality passes in the same way by including the complement of the proposed occupied terminal set. Ordinary and tagged masses of the approximations converge. The potentials in [the reflection calculation](../reflection/tail.md#2-local-integer-tests) are continuous functions of the ordinary and flag masses after rounding is averaged, since each individual rounding is continuous off a null set of auxiliary thresholds. The same table therefore gives the limiting inequalities. This argument uses only unit sums at the active prime and the weight assigned to each actual position.

Consequently the [upper count before restricting its reflected speeds](../reflection/rows.md#3-above-two) gives, at the endpoint,

```math
c\ \ge\ D_\eta+
  3\int_{\substack{2-c<v<2,\ v\in U\\
0<\nu_2(q-v)\in2\mathbb Z}} F(v)\,d\eta(v).
```

The discarded row ranges above the cap have total length $`O(d-c)`$ as in the cited proof. The potentials and costs are bounded, and the moving real endpoints of the retained integrals converge. One can fix the inactive labels first and take a sequence of good real depths decreasing to $`c`$. Now average over the odd two-adic coordinate of $`q`$. For any fixed odd $`v`$ the valuation condition has probability $`\sum_{j\ge1}2^{-2j}=1/3`$. This proves (2).

In particular

```math
\bar D+W\bar B_0(c)/3\le c. \tag{3}
```

Indeed one can choose ordinary masks in the full-measure set for (2) with $`\sum_{p\in T}1/p`$ arbitrarily small. First omit a fixed initial segment, an event of positive probability, then use the conditional expectation of the remaining sum. The conditional speed laws converge in total variation to the original law.

## 3. A family of shifts

Take $`\beta,e\ge0`$ and $`k`$ for which the local tests give

```math
ks\ge D_\eta+\beta B_{0,\eta}(s)+e E_\eta(s)
```

at every permitted level. In particular take $`(k,\beta,e)=(3/2,1/2,0)`$ by (1). For a fixed $`0\le x\le c`$ require

```math
m=\beta+3e/2<k,\qquad
\big((\beta-W/3)_++3e/2\big)x\le(k-1)c.
```

Define

```math
\begin{aligned}
  P_T&=K_T[D+\beta B_0(\cdot,x)+eE(\cdot,x)],\\
  Q_T&=k b_T(c)+m(x-b_T(x)),\\
  \phi(s)&=ks+m(x-s)_+.
\end{aligned}
```

Then

```math
\boxed{\quad
  \mathbb E Q_T\ \ge\
  P_\varnothing+\frac7{13}\mathbb E(P_\varnothing-P_T)_+.
  \quad} \tag{4}
```

Here $`K_\varnothing`$ is the original speed law, defined without requiring an atom at the empty mask.

Indeed the Lipschitz bounds for $`B_0,E`$ give

```math
\phi(s)\ge D_\eta+\beta B_{0,\eta}(x)+eE_\eta(x)
```

at each permitted gap, and at $`s=c`$ by (2). The right side is a linear expectation of one bounded speed function $`P(S)`$. Put $`y=\phi(s)`$ and let $`g_T(y)=f_T(s)`$, extended by one below $`\phi(0)`$ and by zero above $`\phi(c)`$. Then $`g_T=1`$ almost everywhere below $`P_T`$, and

```math
Q_T-P_T=\int_{P_T}^\infty g_T(y)\,dy.
```

This follows by change of variables, since $`\phi'`$ equals $`k-m`$ below $`x`$ and $`k`$ above it. It remains true for negative prices.

For $`p\notin T`$ set $`\delta_p(T)=P_T-P_{T\cup\{p\}}`$. Whenever $`g_T(y)<u`$, the ordinary and tagged rates at that level give the two inequalities

```math
\begin{aligned}
  y&\ge P_T+(p-1)\lambda_p(u)\delta_p(T),\\
  y&\ge P_T+(p-1)\eta_p(u)
    \big(\delta_p(T)-(1-1/\ell)\delta_p(T\cup\{\ell\})\big)
\end{aligned}
```

for each eligible earlier prime $`\ell\notin T`$. Here $`\lambda_p,\eta_p`$ are the two rate functions of [the allocation](../reflection/tail.md#1-prices-and-levels). These changes of expectation follow by conditioning the speed first on divisibility by $`p`$, and in the second line also on divisibility by $`\ell`$.

These are precisely the inputs to [the reflection allocation, §4](../reflection/tail.md#4-allocation), giving

```math
\mathbb E(Q_T-P_T)\ \ge\
  \frac{20}{13}\,\mathbb E\sum_{p\in T}(\delta_p(T_{>p}))_+,
  \qquad T_{>p}=\{q\in T:q>p\}. \tag{5}
```

To spell out its application to an infinite tail, use the assigned shares for $`p`$ up to any finite cutoff. Fixing all larger prime decisions, including those beyond the cutoff, leaves the same finite tree of earlier prime choices for each $`p`$. The budget proof applies unchanged on this conditional space. Indeed a share at level $`u`$ uses only the interval from $`P_T`$ to the larger tilted price where $`g_T(y)\ge u`$. The total share at a given $`T,u`$ is at most one. The tagged part for $`\ell`$ combines with the child having $`\ell`$ present by the inequality

```math
[\delta_p(T)-(1-1/\ell)\delta_p(T\cup\{\ell\})]_+
  +(1-1/\ell)[\delta_p(T\cup\{\ell\})]_+
  \ \ge\ [\delta_p(T)]_+.
```

The probability ratio for that child is $`1/(\ell-1)`$, exactly as in the cited calculation. The numerical capacity and delivered amounts are certified by [the allocation checker](../reflection/check.py). Integrating and then sending the finite cutoff to infinity proves (5) by nonnegativity.

For almost every $`T`$ we have $`P_{T_{>p}}\to P_\varnothing`$, since the probability of meeting the forbidden tail tends to zero. The sum of positive parts thus dominates $`(P_\varnothing-P_T)_+`$ by telescoping. Subtracting the possible mean shortfall $`\mathbb E(P_\varnothing-P_T)`$ from (5) proves (4).

## 4. The choice of shift

Write $`\gamma=7/13`$ and $`\epsilon=1/30`$. For any nonnegative speed function $`X(S)`$,

```math
K_T X\le R_T\,\mathbb E X,\qquad
R_T=\prod_{p\in T}\frac p{p-1},\qquad
\mathbb E R_T\le1+\epsilon. \tag{6}
```

Indeed the mean is $`\prod_{p\ge11}(1+1/(p(p-1)))`$. Multiply the factors through $`10^4`$ and use $`1/(1-10^{-4})`$ for the remaining product by summing over all integers above $`10^4`$. The [arithmetic check](check_constants.py) verifies the bound as a rational inequality.

If $`\bar D=0`$ the count follows at once. Otherwise set

```math
(k,\beta,e)=(3/2,1/2,0),\qquad
x=\frac{\gamma\bar D}{\beta(2-\gamma\epsilon)}
  =\frac{420}{773}\bar D.
```

We have $`0<x\le\bar D/k\le c`$ by (3), and the shift conditions hold. Write $`D_T=K_T D`$. The ordinary lower test forces full occupancy on the interval of depths $`0<s<D_T/k`$ within $`(0,c)`$. In particular

```math
b_T(x)\ge x\min(1,(D_T)_+/\bar D).
```

Taking the mean gives

```math
\mathbb E(\bar D-D_T)_+
  \ \ge\ \bar D\big(1-\bar B_0(x)/x\big).
```

By (6) applied to $`B_0(\cdot,x)`$,

```math
\mathbb E(P_\varnothing-P_T)_+
  \ \ge\ \bar D\big(1-\bar B_0(x)/x\big)-\beta\epsilon\bar B_0(x).
```

Insert this in (4). The result is

```math
k\bar B_0(c)\ge (1+\gamma)\bar D-\beta x+
  \big(\beta(2-\gamma\epsilon)-\gamma\bar D/x\big)\bar B_0(x).
```

Our choice of $`x`$ cancels the last term. Therefore

```math
\boxed{\quad
  \bar B_0(c)\ge\frac{25460}{30147}\bar D,\qquad
  W\bar B_0(c)\ge\frac{40736}{70343}\bar D.
  \quad} \tag{7}
```

Combining with (3) gives $`\bar D\le70343/251765`$.

Finally $`\bar D`$ is the subsequential limit of $`3G_N/N`$ and $`W\bar B_0(c)`$ that of $`3L_N/N`$ with the counts in the [main theorem](README.md). All real boundaries have measure zero and the finite prime conditions are clopen. Every subsequence has such a further subsequence, so the bounds hold up to $`o(N)`$ along the original sequence.
