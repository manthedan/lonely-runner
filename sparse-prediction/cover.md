# Why the sparse part has a certain hit

[Main results and proof index](README.md)

Use the notation of [the joint limit](support.md). For any of the high cluster processes define the ordinary hit window by

```math
r(C)=\sup\big(\{1/x:(x,a)\in C,\ a\in\widehat{\mathbb Z}\}\cup\{0\}\big),
  \qquad B_*=\{(s,C):r(C)>0,\ |s|\le r(C)\}.
```

Each such window has intensity at most twice the limiting label density of its process by the raw first moment. Up to a null event a hit has a witnessing root, since the finite positive boundary $`|s|=r(C)`$ has zero intensity by the Lebesgue time factor.

Let $`A`$ be the predictable compensator of $`R`$ in its **own natural filtration**, and $`M=R-A`$. Set

```math
D=A(B_*),\qquad a_s=A(\{s\}\times (B_*)_s).
```

Here $`(B_*)_s`$ denotes the mark section. The time atoms $`a_s`$ are predictable and at most one. We call a time with $`a_s=1`$ a certain hit. Indeed compensation on this predictable set gives an actual ordinary hit at every such time almost surely.

**Proposition.** For the selected scale and decomposition,

```math
\Pr\{f=1,\ \exists s:\ a_s=1\}>0. \tag{8}
```

Only the natural sparse process is used to define $`a_s`$. In particular its law is unchanged on taking further subsequences or choosing presentations of the structured parts.

## 1. Suppressing the other sparse hits

We recall precisely the part of [the suppression argument](../forecast/suppress.md#4-suppressing-all-hits-of-probability-below-one) used here. For each cutoff $`L_0>0`$ there is a nonnegative density $`U`$ of expectation one such that

```math
\begin{aligned}
  &\mathbb E[U\mid Z]=1,\qquad
    \mathbb E[U D\mid Z]\le \mathbb E[D\mid Z],\\
  &\mathbb E[U S_i(B_*)\mid Z]\le \mathbb E[S_i(B_*)\mid Z]
    \quad\text{for every fixed high structured piece }i.
\end{aligned} \tag{9}
```

Under this density, on $`D\le L_0`$ all sparse hits in $`B_*`$ are certain hits.

Here are details of the conditioning. By [Lemma 1](history.md#1-no-new-information-about-the-future) the compensator remains $`A`$ on adding the entire observation $`Z`$ to the initial filtration. Let $`H,N_*`$ denote the time projections of $`A,R`$ restricted to $`B_*`$. For $`0<r<1`$ use the predictable mask

```math
u_s=\mathbf1_{\{a_s\le r,\ H((-\infty,s])\le L_0\}}
```

and density process

```math
U_v^r=
  \exp\left(\int_{s\le v}u_s\,dH^c(s)\right)
\prod_{\substack{s\le v\\u_s=1}}\frac{1-N_*(\{s\})}{1-a_s}.
```

The continuous part is written $`H^c`$. With the fraction below read as zero for $`u_s=0`$, [Suppression §§3–4](../forecast/suppress.md) gives

```math
U_\infty^r=1-M(h_r),\qquad
h_r(s,C)=\mathbf1_{B_*}(s,C)U_{s-}^r\,\frac{u_s}{1-a_s}.
```

In particular $`h_r`$ is bounded for fixed $`r,L_0`$ and $`\mathbb E A(h_r^2)<\infty`$. The density has conditional expectation one given $`Z`$ by compensation. Further,

```math
\mathbb E[D M(h_r)\mid Z]=0.
```

Indeed $`D M(h_r)`$ depends only on $`R`$. For an arbitrary bounded function of $`Z`$, its conditional expectation given $`R`$ is in the natural past before every time by Lemma 1. Put this multiplier inside the predictable integrand and apply [Predictable (1)](../forecast/predictable.md#1-statement) in the natural filtration. Finally [Lemma 2](crossing.md#1-assumptions-and-result) applies to $`R,S_i`$ with the support (7), giving $`\mathbb E[S_i(B_*) M(h_r)\mid Z]=0`$.

As $`r`$ increases to one the densities stabilize pointwise and are dominated by an integrable variable. To recall the domination, atoms with $`1/2<a_s<1`$ within the cutoff are at most $`\lceil2L_0\rceil`$ in number. For each such atom put $`Q_s=(1-N_*(\{s\}))/(1-a_s)`$. The product of $`1+Q_s`$ over these atoms has expectation at most $`2^{\lceil2L_0\rceil}`$ by compensation in their predictable order, as in [Suppression §4](../forecast/suppress.md#4-suppressing-all-hits-of-probability-below-one). The remaining factors together with the continuous exponential cost at most $`e^{2L_0}`$. Thus the limiting density $`U`$ gives (9) by dominated convergence for its mean and Fatou for the other identities. Where $`D\le L_0`$, any hit with $`a_s<1`$ gives a zero factor eventually. This proves the assertions.

## 2. Conditioning the coverage inequality

Assume (8) fails. Then under the density $`U`$, on $`f=1,D\le L_0`$, the sparse process has no ordinary hit. But in the original law

```math
f\le \mathbf1_{\{R(B_*)\ge1\}}+\sum_i S_i(B_*)\qquad\text{almost surely}. \tag{10}
```

Indeed at finite $`N`$, the selected high hits cover the slow miss set except on a set of measure $`o(1)`$. Raw hits suffice for this inequality. Truncate to a compact speed window with rational endpoints and finitely many structured pieces, at a probability cost at most twice the omitted label fraction. Hit and no-hit tests there pass to the limit by grouped convergence and null boundaries. Exhaust by [tightness](support.md#1-parts-and-processes), giving (10). It remains true under $`U`$ by absolute continuity.

Conditional on $`Z`$, the density bounds (9) therefore give

```math
f\le f\,\mathbb E[D\mid Z]/L_0 + f\sum_i \mathbb E[S_i(B_*)\mid Z].
```

We will use a refinement in dimension one. Fix a finite prefix of the high one-dimensional pieces, and let $`J`$ indicate a possible hit in its full uncolored lattice windows at argument one. Enlarge to bounded closed windows if necessary, keeping every layer nonzero. This is $`Z`$-measurable and dominates the occurrence of any hit in the prefix by the lattice representation in [Support §3](support.md#3-a-countable-support-visible-from-the-lattice). In the last argument use $`J`$ instead of the corresponding sum of counts. Send $`L_0\to\infty`$ through integers to obtain

```math
f\le J+ f\sum_{i:\ d_i\ge2}\mathbb E[X_i\mid Z]
  +\sum_{\substack{i:\ d_i=1\\i\text{ outside prefix}}}\mathbb E[X_i\mid Z]. \tag{11}
```

Here $`X_i`$ is the limiting raw hit count of high piece $`i`$ and $`d_i`$ its horizontal dimension. Such counts dominate the cluster counts, since they retain multiplicities. All sums are integrable by the fixed-piece mean convergence of [Incidence §1](../progressions/incidence.md#1-conditional-counts) and the total density bound. The $`f`$ factor on the higher-dimensional sum uses measurability of the slow flag in $`Z`$.

## 3. Horizontal costs

Now let $`\mathcal O`$ contain only the observations at argument one and omit all offset columns in dimension one. As in [Principal scale, Pressure §1](../principal-sparse/pressure.md#1-conditioning-on-slow-misses), write

```math
P=\mathbb E[f\mid\mathcal O],\quad
T=\mathbb E\!\left[\sum_{i:\ d_i\ge2} X_i\,\middle|\,\mathcal O\right],\quad
S=\mathbb E[X_L\mid\mathcal O]
```

where $`X_L`$ is the raw count of the higher-dimensional structured slow parts. By [the conditional incidence theorem](../principal-sparse/flow.md#2-the-conditional-statement),

```math
\mathbb E\!\left[f\sum_{i:\ d_i\ge2} X_i\,\middle|\,\mathcal O\right]=P T.
```

All hypotheses hold by (5), the compact speed slices and the slow boundary bound. The additional rational arguments have been integrated out. The selected slow sparse count has conditional mean $`m_L`$ by [External](../progressions/external.md).

For any $`\epsilon>0`$ choose the one-dimensional prefix so the remaining high one-dimensional density is less than $`\epsilon/4`$. Its conditional mean cost is less than $`\epsilon/2`$ after integrating the offsets. On a positive-probability event depending only on one-dimensional linear observations, the conditional probability of $`J`$ is at most $`\epsilon/2`$ and that of any one-dimensional slow hit is at most $`\epsilon`$. Indeed take also a sufficiently large slow prefix and require very short primitive vectors in the finitely many corresponding linear lattices. The [short-vector argument](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one) applies to the full windows since no zero layer is present. New lattice points obtained by adding multiples of the short vector have bounded expected count in an enlargement after offset averaging, making the occupancy probability small.

On this event (11) and the definition of slow misses give

```math
P(1-T)\le\epsilon,\qquad P\ge1-m_L-S-\epsilon.
```

The conditional means $`S,T`$ depend only on higher-dimensional observations, independently of the one-dimensional linear event. Thus $`(1-T)_+(1-m_L-S-\epsilon)_+\le\epsilon`$ holds almost surely on the higher-dimensional space. Letting $`\epsilon`$ decrease to zero and using $`a=1-m_L>0`$, we obtain

```math
a\le aT+S\quad\text{almost surely}.
```

The [common horizontal test](../principal-sparse/pressure.md#3-a-common-horizontal-test) now gives

```math
(1-m_L)(1-h+r_H)\le l-r_L.
```

For clarity, take integral prefixes of higher-dimensional classes leaving total density at most $`\gamma`$ outside. The absolutely continuous horizontal tests bound the upper limiting expectation of $`aT+S`$ by $`a(h-r_H)+l-r_L+\gamma`$, since unsigned prefix counts cost at most their density and tails at most twice their density. We may change presentations at each tolerance. The assumed absence of a certain sparse hit on $`f=1`$ is a property of the fixed joint limit $`(R,f)`$, retained throughout. Let $`\gamma\downarrow0`$.

Using $`m_L\le2r_L`$ yields

```math
0\ge1-h-l+(2h-1)r_L+(1-2r_L)r_H>0,
```

since $`h>1/2`$, $`r_L\le1-h`$, $`h+l\le1`$ and $`r_L+r_H>0`$. This contradiction proves (8).
