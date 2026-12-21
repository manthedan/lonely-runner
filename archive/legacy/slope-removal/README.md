# Removing slopes of affine lattices from a cover

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Two points and their marks can determine an entire infinite line even when no gap recurs in any admissible coordinates. We show that the mechanism of [Projective Lines](../projective-lines/README.md) can be eliminated from a covering process. We allow arbitrary dependence on the other points, arbitrary further marks and countably many lattices in the same experiment. The conclusion changes the law of the process.

## 1. Observing a lattice

Use $`G=\mathbb R\times\mathbb A_f`$, $`K=\widehat{\mathbb Z}`$, with Haar measure $`dx`$ giving $`[0,1]\times K`$ volume one. The process $`X`$ has marks in a standard Borel space $`S`$, first intensity $`dx\,\alpha(db)`$ for a finite positive measure $`\alpha`$, and ordered factorial pair intensity equal to its product square. Its law is invariant under all translations and simultaneous positive rational dilations. The marks travel unchanged.

An observation in a joint extension consists of an affine lattice $`\Gamma+\tau\subset G^2`$ as in [the slope construction](../projective-lines/model.md#1-the-affine-lattice). Write its coordinates as $`(s,h)`$. In real and finite blocks,

```math
\Gamma=\{(n g_\infty,n g_f):n\in\mathbb Q^2\},
  \quad g_\infty\in SL_2(\mathbb R),\quad g_f\in SL_2(K).
```

Use a fixed affine function $`U(h)=b_0+\eta h`$ over $`G`$. Require $`\eta_\infty=1`$ and, outside a finite set of primes,

```math
b_{0,p}\in\mathbb Z_p^\times,\qquad \eta_p\in p\mathbb Z_p.
```

The joint law must have the same invariances, acting on the lattice by

```math
(s,h)\mapsto(s+aU(h),h)\quad\text{for translation by }a,
  \qquad (s,h)\mapsto(ds,h)\quad\text{for dilation by }d.
```

These transformations preserve the class of lattices by [the change of integral basis](../four-cosets/model.md#1-the-lattice). No distribution on the observations is prescribed.

Call a point at $`x`$ **located** by the observation if

```math
(U(h)x,h)\in\Gamma+\tau
  \quad\text{for some }h\text{ with } U(h)\in G^\times. \tag{1}
```

Here $`G^\times`$ denotes the idèles. The witness need not be its mark. All countably many lattices may use different functions $`U`$.

Let $`Y`$ be the largest list located by such observations and put $`Z=X\setminus Y`$. One may instead use any given countable family in a joint extension. Write $`\beta`$ for the [mark rate given the affine-invariant data](../pair-criteria/observations.md#1-mark-rates-and-invariant-data) for $`Z`$.

## 2. Results

**Theorem 1.** For jointly Borel $`D_b\subseteq G`$, suppose zero belongs to at least $`k`$ of the sets $`x+D_b`$ almost surely, for a positive integer $`k`$. Assume $`\int|D_b|\,d\alpha(b)<\infty`$. Then almost surely

```math
z=\int |D_b|\,d\beta(b)>k+1/4.
```

For intervals $`D_b=[-\ell(b)/2,\ell(b)/2]\times K`$ of finite positive length and $`k=1`$,

```math
z>1.504.
```

In this case for almost every $`\beta`$ there exists another invariant interval cover with product factorial pairs and mean at most $`z`$, in which **no observation in any such extension locates even one point** with positive probability. With lengths in a prescribed compact subset of $`(0,\infty)`$, every law minimizing mean among these covers without the exclusion has this same exclusion.

More generally the [mixture and two rate bounds of Joint Removal, Theorem 3](../joint-removal/README.md#2-results) hold with the present $`\beta`$. In almost every output law there are no located positions, and we can also require the exclusions of recurrence in [measurable charts](../free-charts/README.md). We do not add the weights of the two kinds of exclusions in the input.

Thus even if the covering sets depend on additional information, a process entirely located on slopes cannot cover at any finite mean. For an interval cover at mean two the located points carry mean strictly less than $`0.496`$.

**Theorem 2.** Without a coverage assumption, the [finite tests of Aligned Pairs](../aligned-pairs/README.md#1-finite-tests) hold for the lists $`Y,Z`$ of §1. In particular the change of sampling law making $`Y`$ unlikely in a prescribed box preserves first intensities and gives the product upper bound to any prescribed precision for finitely many clipped pair sums on $`Z`$ at separated times.

## 3. Proof

1. [Linear frames](frames.md) treats horizontal vectors, classifies possible dependencies between the ordinary lattices and obtains the required independent residue directions.
2. [Conditional intensities and shifts](observations.md) uses a translation at one large prime to average point counts and to randomize the real affine translate.
3. [Exchanging two primes](exchange.md) checks the lattice change and the transport of rational lines.
4. [Sampling and removal](comparison.md) verifies the inputs to the finite tests and passes to covering laws.
5. [Finite checks](checks.md) test the residue, shift and transport calculations.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
