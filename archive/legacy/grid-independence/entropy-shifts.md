# A finite information bound for the shifted marks

[Main results and proof index](README.md)

## 1. Reduction

We prove [the independence theorem](separate.md#1-phases-and-observations). Use the extractions and conditional means of [the one-grid lemma](separate.md#3-conditional-independence-on-one-grid). By approximation and linearity take in each grid one continuous compactly supported chart weight $`\Phi_i`$ at level $`m`$, times indicators $`X_e`$ of arbitrary horizontal sets at fixed primitive columns, one position $`e`$ per distinct line in that grid. Take all factors bounded by one. Use local sections of the ordinary lattice space with the level information in the original frame residue. In particular the underlying chart frame is unique on its open patch. Outside this patch take the chart contribution to be zero.

Expand every $`X_e`$ as $`G_e+(X_e-G_e)`$ in the limiting law, where $`G_e`$ is its one-grid conditional mean. The term with all $`G_e`$ gives the product of marginal means, since the means are approximable by structured marks and [the structured case](separate.md#2-the-structured-case) applies. The one-grid lemma identifies each marginal product. We show that every term $`V`$ containing a residual $`X_e-G_e`$ has zero expectation. The assertion concerns any such term and we use induction on the number of grids present. The single-grid case follows from the lemma.

Divide all generators by their common gcd. This preserves all the joint laws used here by multiplication of time modulo $`N!`$, including with the original additive phases. Pass further to stabilize the divided generators modulo every fixed integer. Call a grid active at $`p`$ if its generator is eventually a unit at $`p`$. There is a set of primes of divergent reciprocal sum with one fixed nonempty active set $`A`$, by the finiteness of the possible sets. We work only with these primes, omitting divisors of $`m`$.

Suppose first that no grid of $`A`$ contains a residual. In each other grid the phase changes by an integral multiple of $`m`$ under $`t\mapsto t+ms/p`$. Thus all its factors in $`V`$ are unchanged, including the conditional means by their horizontal approximations. Average over $`0\le s<p`$. The product on $`A`$ tends in $`L^2`$ under this averaging to its mean as $`p\to\infty`$, by [the joint version of (3)](separate.md#2-the-structured-case). Indeed use fixed structured approximations first, with errors uniform in the averaging by phase invariance, then improve those approximations. This reduces the assertion to fewer grids. On the subfamily the same one-grid observations and conditional means are used, and generators may be normalized afresh.

## 2. A cut at high primes

Now choose a residual in an active grid, denoting its position by $`*`$ and its grid by $`i_0`$. For $`R\to\infty`$ take finitely many of the chosen primes, all $`p>R`$, and let $`P`$ be their product. Give every other position in an active grid its own disjoint block of these primes with reciprocal sum between one and two. Use just those blocks, or one such block if none is needed. Each $`P`$ is fixed for passage to the limiting law.

On the chart tuple use the event $`E_R`$ requiring the following.

* The distinguished horizontal index $`j_*`$ is a unit at every prime of $`P`$.
* At each other active position $`e`$ some prime of its block divides $`j_e`$.

At inactive positions every such prime already divides the generator. Hence at every position other than $`*`$ there is a $`p\mid P`$ dividing the product of its generator and its horizontal index.

On the patches this cut has a probability $`c_R`$ bounded below by a fixed positive number, independent of the real frames and the residues at every fixed level once $`R`$ is large relative to the level. Indeed the ordinary laws are product Haar, with independent prime orientations. The horizontal row modulo $`p`$ is uniform on nonzero pairs. Thus each target unit requirement costs the factor $`1-1/(p+1)`$, whose product is bounded below by the reciprocal sum bound. Given the target unit, divisibility at a different position has probability $`1/(p+1)`$ in a different grid and $`1/p`$ in its own grid. In the latter case take $`R`$ larger than the finitely many nonzero determinants in absolute value. Independence across primes gives the claim for all the disjoint blocks.

Consequently

```math
\mathbb E[V\,1_{E_R}]=c_R\mathbb E V+o(1). \tag{1}
```

Indeed take conditional expectation of the fixed $`V`$ onto the full ordinary data and approximate in $`L^1`$ by real-frame and fixed-level tests on the patches. This uses no independence of the arbitrary bits from prime orientations.

## 3. Independent trials in one grid

Use the $`P`$ shifts

```math
t\longmapsto t+ms/P,\qquad 0\le s<P.
```

Use [rational readings](separate.md#4-reading-the-shifts) in the limiting law. In each grid the phase shifts can be reduced modulo $`m`$ for the chart tests and horizontal marks here, hence are fixed after extraction at this $`P`$. For the single-grid conditional means this follows also by approximation. Each translate of $`V1_{E_R}`$ has its original expectation.

Condition only on $`\mathcal Z_{i_0}`$, denoted by $`\mathcal Z`$. For a shift $`s`$ let $`X_s`$ be the target indicator there if the target chart contributes and the target unit test holds, setting it identically zero otherwise. This choice of positions is known from $`\mathcal Z`$. For any two different retained shifts the target columns read on the source lattice lie on distinct rational lines. Indeed let $`(j,n),(j',n')`$ be the original integral columns at those shifts, with phase shifts $`u,u'`$ in this grid. Parallelism would give

```math
n/j+u=n'/j'+u'.
```

Both denominators on the integer-column side are coprime to $`P`$, whereas $`u-u'`$ has reduced denominator dividing $`P`$ and greater than one, by activity and $`p\nmid m`$. This is impossible. Equivalently this exclusion takes place on each source chart with fixed finer residues, by comparing rational column directions. The horizontal unit conditions guarantee nonzero indices.

Thus the bits $`X_s`$ are mutually independent given $`\mathcal Z`$ by the one-grid lemma. Their conditional expectations $`G_s`$ are exactly the target approximating limits there, set to zero at the omitted positions. Write the translated integrand as

```math
(X_s-G_s) B_s,\qquad |B_s|\le1,
```

where $`B_s`$ includes the other factors and cut conditions. We will record enough information to approximate every $`B_s`$ together.

## 4. Recording the other factors

For any fixed $`\epsilon>0`$ we construct a discrete record $`D`$, using natural logarithms for entropy, and functions $`\widetilde B_s`$ of $`(D,\mathcal Z)`$ of absolute value at most one, with

```math
\frac1P\sum_s\mathbb E|B_s-\widetilde B_s|\le\epsilon,\qquad
H(D\mid\mathcal Z)\ll_\epsilon 1+\log P+P/R. \tag{2}
```

All constants apart from $`\epsilon`$ can depend on the fixed chart tuple.

First approximate every $`G_e`$ at the other positions by a fixed horizontal structured mark and quantize its value to a finite alphabet. The mean error can be taken arbitrarily small by the one-grid construction and is the same at each shift. The $`X_e`$ already have finite alphabets. At a fixed position each of the resulting entries is the same at two shifts whenever the same physical column occurs there, since the horizontal index is unchanged. More explicitly, for fixed $`P`$ the two columns then coincide in rational source coordinates, an equality which holds already before taking limits. Quantization can be done on the limiting values, preserving equality.

Here are the ordinary data needed to locate the entries and compute the chart weights and the cuts. In each grid other than $`i_0`$, outside a set of arbitrarily small probability choose the source ordinary frame $`Y`$ in a fixed compact range, using a finite atlas. On the exceptional set declare failure and use zero outputs. Record its chart, a fixed sufficiently accurate approximation to $`Y`$ by a finite net, and its original frame matrix $`\gamma`$ modulo $`mP^3`$. The third power allows two powers for the rational matrix factors and one for reading the resulting residues. This costs $`O_\epsilon(1+\log P)`$ bits. In grid $`i_0`$ the exact ordinary data are already available.

At shift $`u`$ of denominator dividing $`P`$, candidate frames have the form $`YC`$ with $`PC`$ integral and $`\det C=1`$. Feasibility means $`U_{-u}\gamma C`$ integral, and its residues modulo $`m`$ and $`P`$ are known from the recorded matrix. In particular all necessary horizontal cuts are exact for each candidate. Only $`C`$ in a fixed bounded range need be tested because both the source and the contributing target frames lie in compact ranges. Use the approximated source frame in checking the continuous chart weights, extended by zero. The approximation can be taken close enough, independently of $`P`$, that any frame contributing at either the true or approximate point is in the open chart at both points. Indeed the support is compactly contained there and $`\|C\|`$ is bounded. Thus at most one candidate can have either weight nonzero, by uniqueness in the true chart. The errors of the weights are uniformly small by continuity. Net points may be taken in the determinant-one group. These arguments work also on a compact neighborhood of the support, so the located columns always have true physical coordinates in a fixed bounded window.

For each position other than $`*`$ list the candidates used by the approximate weights at shifts passing the cuts, identifying repeated columns by equality of the rational source vectors $`C c_e`$. The ordered list of distinct vectors to be recorded is determined by the ordinary data just described. For each such vector record its one or two alphabet entries once. No encoding of the indices is needed.

To bound the length, each listed column has $`p\mid g_i j_e`$ for some prime $`p\mid P`$ in its grid. It occurs at least $`p`$ times as a physical column among the shifted lattices, using shifts whose indices differ by multiples of $`P/p`$. Indeed this changes the required vertical integer by an integer, leaving the physical coordinates unchanged. We count all nonzero integral columns in the bounded window at those shifts, allowing nonprimitive columns and imposing no chart restrictions. Distinct listed rational vectors give distinct physical columns. The expected number of these raw occurrences is $`O(P)`$ per grid by the ordinary lattice first moment. This can also be seen by bounded-window counting before passage to the limit and Fatou, enlarging the window slightly. Hence the expected number of entries for each position is $`O(P/R)`$. This bound uses the true ordinary frames, even though the list was located with the net.

Conditional on $`\mathcal Z`$ and the recorded ordinary data the alphabet list therefore costs $`O_\epsilon(P/R)`$ in expected information, since its length is determined and the alphabet is fixed. Decoding, multiplying the factors, and using a sufficiently small error at each of the finitely many positions gives (2).

## 5. The information inequality

For conditionally independent bits $`X_s`$, entropy subadditivity after disclosing $`D`$ gives

```math
\sum_s I(X_s;D\mid\mathcal Z)
  \le I((X_s)_s;D\mid\mathcal Z)\le H(D\mid\mathcal Z).
```

Indeed their joint conditional entropy before disclosure is the sum of their individual conditional entropies. For a bit the conditional mutual information is at least

```math
2\,\mathbb E\big|\mathbb E[X_s\mid D,\mathcal Z]-G_s\big|^2.
```

This follows from the second derivative $`-1/(x(1-x))\le-4`$ of binary entropy in natural units, with endpoints by continuity.

Average the translated integrals. By (2), conditioning and Cauchy–Schwarz,

```math
\begin{aligned}
  |\mathbb E[V1_{E_R}]|
  &\le \epsilon+\frac1P\sum_s
    \mathbb E\big|\mathbb E[X_s\mid D,\mathcal Z]-G_s\big|\\
  &\le\epsilon+\sqrt{H(D\mid\mathcal Z)/(2P)}.
\end{aligned}
```

As $`R\to\infty`$ this has upper limit at most $`\epsilon`$. Now (1) and the lower bound for $`c_R`$ give $`\mathbb E V=0`$ since $`\epsilon`$ is arbitrary. This completes the induction. Every starting subsequence allowed the extractions used above, proving the asserted limit.
