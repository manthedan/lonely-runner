# Two observations and compact extensions under translations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In the [two-query problem](../prime-pairwise/queries.md#4-two-queries-and-fourth-moments), a pair of marks on the recurring candidates may be used to predict the intensity of the other points. We show that the part of the pair observation in finite-dimensional translation modules contributes zero to the prediction. The modules are relative to the observation already available. They need not be preserved individually by rational dilations.

## 1. Setting

Use the [stationary extension](../prime-pairwise/recurrent.md#2-the-extended-setting) of an all-prime process with product factorial pairs. The position group is

```math
G=\mathbb R\times\mathbb A_f,
  \qquad D=[0,1)\times\widehat{\mathbb Z}
```

with Haar measure giving $`D`$ volume one. Write $`Y`$ for the process of points with recurring real gaps and $`Z`$ for the other points. Work with the [enlarged observation](../prime-pairwise/factor.md#1-hypotheses) $`B`$ of the pairwise theorem. This includes the real Kronecker observation. The candidates for $`Y`$ are known from $`B`$. Above any fixed threshold on their positive conditional atom masses given the real Kronecker observation, they form a simple point process $`C`$ of finite intensity with second factorial measure bounded by a constant times product Haar. The mark $`M_a`$ at $`a\in C`$ records presence with any extra mark, or absence. Given $`B`$ the marks are pairwise independent. Also, writing $`Z_A`$ for any fixed extra mark test,

```math
\mathbb E[Z_A\mid B]=c_A\,dg,\qquad
I(f)=Z_A(f)-c_A\int f,\qquad
\|I(f)\|_2\le c\|f\|_2. \tag{1}
```

Here $`c_A`$ is invariant and bounded and $`c`$ is a constant. See [Queries §4](../prime-pairwise/queries.md#4-two-queries-and-fourth-moments). These observations and processes are equivariant for translations in $`G`$ and dilations by positive rational numbers.

For bounded mark tests $`h_1,h_2`$ write

```math
H_i(a)=h_i(M_a)-\mathbb E[h_i(M_a)\mid B],\qquad
V_{ab}=H_1(a)H_2(b)\quad(a\ne b).
```

Choose sites by any measurable enumeration given $`B`$. Equivalently we can use sums

```math
V=\sum_{a\ne b}w_{ab}(B)V_{ab} \tag{2}
```

with bounded coefficients having at most a fixed finite number of nonzero terms on each sample.

On the Hilbert space of the full law, a **finite module over $`B`$** is a space of sums $`\sum_{i=1}^r f_i(B)u_i`$ with square-integrable coefficients and

```math
\mathbb E[u_i\overline{u_j}\mid B]
  =1_{\{i=j\}}\,1_{E_i}(B)
```

for measurable $`E_i`$. Thus its conditional dimension may vary and is at most $`r`$. Let $`\mathcal H_c`$ be the closed span of finite modules preserved by all translations, with projection $`P_c`$. This includes the functions known from $`B`$. Every fiberwise projection here uses the conditional law over $`B`$.

**Theorem 1.** For every $`V`$ in (2) and every $`f\in L^2(G)`$,

```math
\mathbb E[\overline{P_c V}\,I(f)\mid B]=0. \tag{3}
```

This holds also for the closed span of (2), allowing the tests and thresholds to vary. In particular (3) applies to every two-site product with its conditional mean subtracted. The separate one-site terms are orthogonal to $`\mathcal H_c`$.

Thus any change of the residual intensity after two queries requires both the pair and the centered count to have a part orthogonal to the compact translation modules. If all such pair variables belong to $`\mathcal H_c`$ the two observations preserve the intensity. For the conclusion about arbitrary mark events use a countable determining algebra and bounded compactly supported counts in (1), starting with rectangles in the two marks.

The statement concerns the entire projection $`P_c`$. It gives no assertion of vanishing separately for each choice of a finite module. The remaining part of the two-query problem and the unrestricted covering problem remain open.

## 2. Method

1. [A displacement observed together with frequency](displacements.md) gives a Hilbert space version of the [intertwining obstruction](../prime-locality/products.md#2-no-intertwining-into-two-or-more-regular-coordinates). A positive operator measure, invariant under translations and transported by rational dilations, kills the centered counts. Only its marginal on displacements must vanish on Haar null sets.
2. [Averaging at the first site](averaging.md) constructs such a measure from (2). For any fixed first site, summing over all second sites has a Bessel bound. This allows an average over first sites in growing regions. The average records every contribution from finite translation modules by a trace identity.

## 3. Checks

Run [the finite diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script tests the product of frequency and displacement on 44,100 modular pairs, including 2,116,800 simultaneous changes of scale and 48 couplings with uniform marginals. For random affine functions on four prime fields it tests all 70 two-site bijections, 306 Bessel bounds, 1,260 conditional projection identities and 1,026 changes of variables in the averaged form. The finite tests address individual identities. The infinite-prime exclusion and the limiting argument use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
