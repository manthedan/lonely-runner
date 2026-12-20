# Setup and order of the parameters

[Main results and proof index](README.md)

Reduce $`\delta`$ if necessary to have $`0<\delta<1/10`$. We detail the quantifiers in the use of [the strong Fourier values theorem](../strong-bands/README.md#2-conclusion).

## 1. A fixed preparation

First use [the prepared family](../strong-bands/amplification.md#1-preparing-one-family). It fixes a band $`S/2\le\log h\le S`$ with

```math
H=e^S=N^{o(1)},\qquad S\ge(\log N)^{1/2000}.
```

As there, call a restriction large if its weight is at least $`N^2H^{-o(1)}`$. Choose [the core and its disjoint covers](../strong-bands/sets.md#1-a-cover-in-each-role) once, before any choice of a power scale. We recall the properties used here.

* At each label in the core the incident weight is at least $`N H^{-o(1)}`$. At fixed two labels the weight at a specified coefficient ratio of those two is at most $`H^{-1/10000}`$. The ratio between largest and smallest label on an edge is at most $`H^4`$.
* In each role the cover consists of at most $`H^{C_0}`$ sets $`A`$ in the core, with $`C_0`$ fixed,

```math
|A|\ge N H^{-C_0},\qquad |A-A|\le N H^{C_0}. \tag{3}
```

Restricting to covered labels in all roles leaves a large restriction.
* No choices of one set $`A`$ from the covers and a progression of length $`N^{1+o(1)}`$ in the integers can give $`N^{1-o(1)}`$ common elements on any subsequence. Indeed use [the arc bound](../strong-bands/arcs.md#2-counting-angles) at one fixed power, say $`N^{\delta/4}`$. Its proof works for any choices among the covers. A translate at nonzero step $`q`$ would give the forbidden angle set about the multiples of $`1/|q|`$.

On any large restriction one can use [amplification](../strong-bands/amplification.md#2-statement-of-amplification) at any fixed scale $`Y=N^\gamma`$, $`0<\gamma<1/2`$. On a further subsequence one obtains equations

```math
ax+by+cz=0,\qquad
0<|a|,|b|,|c|\le Y N^{o(1)},\quad
|b|,|c|\ge Y N^{-o(1)},\quad (b,c)\le N^{o(1)}. \tag{4}
```

There are $`N^{2-o(1)}`$ distinct starting pairs $`x,y`$ with $`Y^{1-o(1)}`$ distinct $`|c|`$ apiece. Each starting pair occurs on an edge of the restriction, and all $`z`$ participate on that restriction. In particular

```math
x/(x,y)\ge N^{1+\delta-o(1)}
```

by (2) and the ratio bound above. The new coefficients in (4) need not be primitive.

## 2. A variable power

For any fixed $`0<\beta<\delta/3`$ write $`X=\lfloor N^\beta\rfloor`$. Use [the multiplier construction](../strong-bands/multipliers.md#1-positive-majorants). First apply (4) at this scale on the covered part. Take one equation per indicated $`|c|`$ at a start, then fix one set in the cover per position so there are still at least

```math
N^2 X^{1-o(1)}
```

records $`(x,y,z,a,b,c)`$ with $`x\in A_1,y\in A_2,z\in A_3`$. The last two sets come from the same original role. The distinctness of $`|c|`$ at every start is retained.

Write $`\mathcal C`$ for the set of different signed coefficient triples occurring here. Use an integer $`L=X^{1+o(1)}\ge X`$ bounding all the absolute coefficients. Put

```math
F_i(t)=|A_i|^{-1}\sum_{v\in A_i} e^{2\pi i v t},\qquad
S_i(t)=\{m\in[L]:|F_i(mt)|\ge X^{-\epsilon_N}\}
```

with $`\epsilon_N\to0`$ sufficiently slowly. The construction gives a measurable set of angles $`\Omega`$ on the circle with, uniformly there,

```math
|S_i(t)|=X^{s_i+o(1)},\quad 0<s_i<1,\qquad
|\Omega|\ge X^{-3}/N. \tag{5}
```

Here $`|\Omega|`$ is Haar probability and we allow passage to subsequences. Specifically, with

```math
J(t)=\#\{(a,b,c)\in\mathcal C: (|a|,|b|,|c|)\in
S_1(t)\times S_2(t)\times S_3(t)\},
```

we have

```math
\int_\Omega J(t)\,dt\ge (X/N) X^{-o(1)}. \tag{6}
```

This is the restriction of (14) to the dyadic ranges in [the third section there](../strong-bands/multipliers.md#3-the-lower-endpoint). The weaker measure bound in (5) follows as $`J(t)\le 8 L^3`$.

## 3. Fixing the parameters

We prove two assertions under these hypotheses.

* For all sufficiently small fixed $`\beta>0`$, some $`s_i`$ is at least a fixed $`s_*>0`$ independent of $`\beta`$ by [the product argument](multipliers.md). This uses the same prepared sequence in §1 for each choice of $`\beta`$.
* For each set in §2, written $`A`$, there is an absolute $`C_*>0`$ such that

```math
|A+q\cdot A|\le N X^{C_*} \qquad (1\le q\le X) \tag{7}
```

for integers $`q`$ by [the dilation argument](dilations.md). The dot denotes scalar dilation. We write $`jA`$ without a dot for a sum of $`j`$ copies.

Use these constants to take

```math
\begin{gathered}
K=\lceil 20/\delta\rceil,\qquad
0<\kappa<\min(s_*/10,10^{-10}/K^2),\\
d\in\mathbb Z_{>0},\qquad \sum_{i=1}^{d}\frac{\kappa}{i}> C_*+1.
\end{gathered} \tag{8}
```

Take $`\beta`$ sufficiently small for both conclusions and with $`\beta d^2<\kappa`$. From now on in the [arc](arcs.md) and [entropy](entropy.md) arguments keep this $`\beta`$ fixed, take §2 on a subsequence and fix one of the three sets $`A`$ having $`s_i\ge s_*`$. Thus every loss $`N^{o(1)}`$ is also $`X^{o(1)}`$. At stage $`i`$ of the arc argument the second amplification uses $`\gamma=200\beta i`$. All these choices precede the limit in $`N`$.
