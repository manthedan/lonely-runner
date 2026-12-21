# Two lattices at a pair

[Theorems](README.md) · [Rare choices](rarity.md)

## 1. An ordinary estimate at a prime

We use the [intrinsic lattices and dual norms](../prime-layers/short.md#1-phase-and-lattice) at the marked coset. The lattice is

```math
\Gamma=\{v\in U:v_\ell\in K_\ell\text{ at all finite primes }\ell\},
  \qquad
\|v\|=\max(|Lv|,\|\bar v\|_{K_\infty}).
```

Here $`L`$ is physical evaluation, injective on $`U`$, $`u`$ is the drift with $`Lu=1`$ and $`\bar v`$ denotes the class in $`U_{\mathbb R}/\mathbb R u`$. Use $`\Gamma^*`$ and $`\|\cdot\|_*`$ for the dual lattice and norm. The local modules and the real body depend only on the real component, and the norms are finite-dimensional. Denote simultaneous dilation of positions in the real and finite coordinates by $`D_t`$ for $`t`$ positive rational. Integer translations below act on the finite labels alone.

Given a prime $`p`$ and first finite label $`j`$, let $`j_0`$ be the representative of $`j\bmod p`$ in $`[0,p)`$ and put

```math
X_0=D_{1/p}(X-j_0).
```

Use subscripts $`0`$ for the lattice and the body in this real component. Fix $`B\ge1`$. Call the prime good for $`(\omega,j)`$ when

```math
\begin{gathered}
p\Gamma_0\subseteq\Gamma,\qquad
[\Gamma:p\Gamma_0]\text{ is a prime in }[p/2,2p],\qquad
K_\infty=pK_{\infty,0},\\
p\Gamma_0\cap\{v:\|v\|\le B\}=\{0\}.
\end{gathered} \tag{5}
```

We first verify (3) of [Rare choices](rarity.md#2-removing-a-small-reciprocal-sum) for the set of primes failing (5).

Under $`\lambda\times dj`$, at each fixed $`p`$ the component in $`X_0`$ has the ordinary law. This follows by invariance for each $`j_0`$. Its enlargement $`D_p X_0`$ is $`X-j_0`$, which has the modules and bodies of $`X`$ since the label translation is integral.

Use [the simultaneous index statement](../phase-digits/place.md#1-a-simultaneous-index-statement) for the full list $`I_*`$, evaluated on an ordinary component and **its** enlargements by each prime in the list. With probability tending to one the first line of (5) holds for these comparisons apart from primes in a set of reciprocal sum $`o(1)`$. Indeed the local inclusions are equalities except at a single finite place $`l`$ with index $`l`$ and $`l/p\to1`$. They give the stated lattice index by the Chinese remainder theorem, and the [low marginal comparison](../prime-layers/choices.md#2-large-primes-appearing-together) includes the real body. The omitted primes lie in the lists removed in [the array](../phase-lists/windows.md#1-the-array), of the asserted reciprocal sum. Thus the expected reciprocal sum of failures of this first line is $`o(H)`$. Expectation uses just the marginal law at each $`p`$. Consequently the estimate applies also to the actual comparisons with $`X_0`$, which varies with $`p`$.

If the first line holds and the second fails, there exists $`v_0\in\Gamma_0\setminus\{0\}`$ with

```math
\|v_0\|_0\le B,\qquad |Lv_0|\le B/p.
```

Indeed take $`v_0=v/p`$. In an ordinary component the lattice has finitely many vectors in the fixed ball and their nonzero members have nonzero physical evaluation. Hence this event has probability tending to zero uniformly for $`p\ge H^2`$. This proves (3), even in mean.

## 2. The pair experiment

Use the [change at a prescribed pair](../prime-layers/change.md#1-pair-measure), restricted to the singular measure $`d\nu(z)\,d\sigma_z(\Phi)`$ on $`|s|\le R`$. For an integer $`J\to\infty`$ sample $`\lceil\log J\rceil\le i\le J`$ with probabilities proportional to $`1/i`$. In $`[P,2P)`$, $`P=2^i`$, draw distinct uniform primes $`p,q`$ in order, and draw $`b`$ uniformly from $`0,\dots,q-1`$. Weight by $`p1_{\{a\in pK\}}`$. Form

```math
X'=D_q X_0+b,\qquad
j'=(q/p)(j-j_0)+b,\qquad
(s',a')=(q/p)(s,a).
```

Use primes on lattice and component symbols for this target. The changes hold in the common rational direction space with unchanged drift. The selected ordered pair has the same optional marks. The weighted source marginal converges in total variation to the unweighted singular measure. At the target the measure for fixed $`p,q`$ is bounded by

```math
2q1_{\{a'\in qK\}}\,d\nu(z')\,d\sigma_{z'}(\Phi')
  \quad\text{on }|s'|\le 2R.
```

These facts follow from the cited change, since [conditional transport](../prime-layers/phase.md#2-finite-coordinates) preserves the singular part separately. In particular the component marginal controls apply to both ends after averaging.

We can now require (5) at the source with $`p`$, and at the target with $`q`$, losing vanishing weighted mass. Indeed each prime has sampling probability at most $`C/(p\log J)`$ or $`C/(q\log J)`$, respectively. Use [the mean conclusion (4)](rarity.md#2-removing-a-small-reciprocal-sum) with $`T=2^{J+1}`$ and $`H\sim\log J`$.
At the target apply this on the larger fixed window using its corresponding singular measure, with nothing to check if that measure vanishes. Note that $`j'\equiv b\bmod q`$. Thus at both ends the inner process in §1 is exactly $`X_0`$.

## 3. A cross pairing

Except on vanishing weighted mass, for all nonzero rows $`w\in\Gamma^*`$ and nonzero vectors $`v'\in\Gamma'`$ satisfying $`\|w\|_*,\|v'\|' \le B`$, the rational number

```math
(p/q)w(v') \tag{6}
```

has reduced denominator the prime $`[\Gamma':q\Gamma_0]`$ of (5).

Indeed $`(p/q)w`$ takes integer values on $`q\Gamma_0`$ by (5) at the source. The class of $`v'`$ is nonzero by (5) at the target and therefore generates the quotient of prime order. Thus if (6) were integral we would have $`w'=(p/q)w\in(\Gamma')^*`$. Its dual norm is at most $`2B`$ since $`K_\infty'=(q/p)K_\infty`$ and the drift is unchanged. This contradicts [separation of bounded dual rows](../prime-layers/change.md#3-separation) outside vanishing weighted mass. All estimates also apply in the reverse direction, using the same dual separation with $`2B`$.

In particular this excludes any zero among the indicated pairings. It is important here that (5) holds at primes selected by their divisibility of the observed displacement. Ordinary small-vector estimates by themselves apply to an independently selected prime.

## 4. Invariant rational subspaces

Now suppose $`V_z\subseteq U^*`$ is a measurable choice of rational subspace on the singular branch, unchanged by the pair transformations. That is, we require the same subspace for the source and target data in §2, in their common rational identification. Suppose on positive singular mass in a fixed window we have $`0<\dim V_z<r`$. On this event select nonzero

```math
w_z\in V_z\cap\Gamma^*,\qquad
v_z\in V_z^\perp\cap\Gamma.
```

Such choices exist by rationality and can be made by enumeration. The rows and vectors selected individually need not be invariant.

By the marginal bounds in §2, for a sufficiently large fixed $`B`$ there is positive limiting weighted mass where the source row $`w_z`$ and target vector $`v_{z'}`$ are both defined and of norm at most $`B`$. Indeed the event on dimensions is preserved in each change and has positive limiting weighted mass. The masses removed by the norm bounds can be made arbitrarily small using first the fixed source and target singular measures and then marginal control. On these data $`w_z(v_{z'})=0`$, contrary to §3. This proves the subspace conclusion.

In particular set

```math
V_z=\operatorname{span}_{\mathbb Q}
\{w\in U^*\setminus\{0\}:\widehat{\nu_z}(w)\ne0\}.
```

This is measurable in rational bases and unchanged under all these changes. Indeed the [conditional phase law](../prime-layers/phase.md#1-conditioning-and-transport) is sent to the target law by an affine transformation with rational scalar linear part, so its nonzero Fourier magnitudes correspond under multiplication of rows by a nonzero rational. If $`\sigma_z`$ has positive mass, Fourier uniqueness gives $`V_z\ne0`$. The result just proved gives $`V_z=U^*`$ at almost all such data.

The same argument applies for every rational threshold $`c>0`$ and every bounded interval $`I`$ with rational endpoints, to

```math
V_z(I,c)=\operatorname{span}_{\mathbb Q}
\{w\in U^*\setminus\{0\}:s(wu)\in I,\
|\widehat{\nu_z}(w)|>c\}.
```

Indeed $`s`$ scales inversely to the row, and $`u`$ is unchanged. Whenever any row qualifies this span is all of $`U^*`$, simultaneously for the countable family. Since $`r\ge2`$ and $`w\mapsto s(wu)`$ is injective away from the null case $`s=0`$, no qualifying frequency is isolated among frequencies above the same threshold.
