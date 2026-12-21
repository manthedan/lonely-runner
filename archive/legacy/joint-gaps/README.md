# When both coordinates recur

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Consider a point whose time gap to a second point repeats with positive frequency along the real line. Suppose also that its finite displacement to a third point repeats with positive frequency under translations in the finite adèles. Then it has a partner with an exactly repeating displacement in both coordinates together. We prove this without requiring the two original partners to coincide. The intersection of the corresponding rational cosets lies on the graph of a rational linear isomorphism, up to translation.

## 1. The three recurrence tests

Let $`F=\mathbb A_f`$ denote the finite adèles and $`K=\widehat{\mathbb Z}`$ the integral subgroup, of Haar volume one. Take the [stationary point process](../finite-blocks/README.md#1-stationary-process) on $`G=\mathbb R\times F`$. Its law is invariant under all translations and the simultaneous positive rational dilations $`D_q`$. The intensity is $`c\,ds\,dz`$ with $`0<c<\infty`$ and the ordered distinct pair intensity is its product square. Extra marks may be retained. Pairs have distinct times and distinct finite coordinates almost surely. Write $`(s_i,z_i)`$ for the two coordinates.

In the ordinary cell $`\mathbb R\times K`$ use the following sets of points. Each test requires a different partner.

* $`Y_R`$ uses a [recurring real gap](../prime-lags/README.md#1-setting). In the real translation component the gap $`s_j-s_i`$ is an atom of the displacement measure per unit root time in this cell.
* $`Y_E`$ uses a [recurring exact displacement](../prime-atoms/README.md#2-the-result). The same test uses the full displacement $`(s_j-s_i,z_j-z_i)`$.
* $`Y_F`$ uses a [recurring finite displacement](../prime-dual/README.md#1-process). Here take the component for translations of $`F`$.
  Require $`z_j-z_i`$ to be an atom of the displacement measure per unit finite volume for the process in some bounded time window containing the two times. This test concerns the full process and the partner may be anywhere in finite position.

**Theorem 1.** Almost surely,

```math
Y_E=Y_R\cap Y_F. \tag{1}
```

The same conclusion holds in every cell of $`K`$, and on exhausting the space by enlarged cells $`(n!)^{-1}K`$. In fact the selected point can use a partner of either kind in the ordinary cell when the conclusion gives membership in $`Y_E`$ there.

The rational cosets of $`Y_R`$ and $`Y_F`$ are the positive-rate sets from [the real construction](../prime-hidden/README.md#2-the-result) and [the finite construction](../prime-dual/README.md#2-results), respectively. They are defined throughout $`G`$. A real coset $`R`$ has all its time gaps in its rational direction space $`U_R\subset\mathbb R`$. A finite coset $`C`$ has all its finite displacements in its rational direction space $`U_C\subset F`$. Both spaces have finite dimension at least two.

**Theorem 2.** Almost surely the following holds for every such $`R,C`$ with $`A=R\cap C\ne\varnothing`$.

* There is a unique rational linear isomorphism $`M:U_R\to U_C`$ such that

```math
z_j-z_i=M(s_j-s_i)\qquad(i,j\in A). \tag{2}
```

  Every displacement within $`A`$ is recurring as an exact displacement in any cell of the exhaustion containing its endpoints.
* In the ordered process, within almost every ergodic component for **all** translations, the spaces $`U_R,U_C`$, their drifts and $`M`$ are fixed, with measurable choices of bases.

## 2. Proof

1. [Ordering and rates](order.md) gives the simultaneous selections and shows $`Y_E\subset Y_R\cap Y_F`$. The complete weighted table of exact atoms in the ordinary cell stays fixed under all translations.
2. [Local predictions](rules.md) obtains linear tests at a prime which have high probability of success even conditionally on each possible label. Primes where this fails are negligible among the agreements of observed pairs.
3. [Common primes](agreement.md) compares an occurrence of a real gap to all its repetitions in one real coset. Along a fixed sequence of primes shared by the two labels, the same is true for all the repetitions up to finitely many exceptions.
4. [Rectangles](rectangles.md) applies the [common-prime criterion for finite displacements](../finite-frames/README.md#2-consequences). All occurrences of a given time gap within $`A`$ must have the same finite displacement. This proves the remaining inclusion in (1).
5. [The linear graph](graph.md) gives an injectivity argument on the rational span of all exact differences. It then identifies both projections and the component data in Theorem 2.

## 3. Checks

With Python 3.10 or later and assertions enabled run [the finite checks](check.py).

~~~sh
python3 -IB check.py
~~~

The script compares 256 two-label mixtures with their supporting functionals, including 52 strict gains from mixing and 3,584 support checks with 828 equalities. It tests 16,668 individual-label error bounds and 403 for whole label sets. Of 7,680 rectangle examples, 528 pass the parallelism test inside one line, with 480 nonconstant shifts, while all 432 examples passing outside one line have constant shifts. There are 16,896 span tests with 2,336 exceptional primes and 1,784 kernel index checks with 1,768 strict increases. These are finite diagnostics. The recurrence and limiting conclusions require the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
