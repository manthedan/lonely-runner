# Triple returns on rational enlargements of a two-dimensional progression

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

On a rank-two progression one may allow rational coordinates of subpower height for a sparse set of speeds, even when they require unbounded enlargements of both the progression and its denominators. We bound three-hit scores and exclude almost coverage for a sparse list of this kind together with an arbitrary selection in the original box. The range includes speed scales $`N^{3/2-\delta}`$ for every fixed $`0<\delta<1/2`$ with a suitable side-length condition.

## 1. Results

Take fixed $`\epsilon>0`$ and let

```math
N^\epsilon\le H,\qquad L_1 L_2=N,\qquad
\min L_i\ge H^{1+\epsilon},\qquad
s\in\mathbb Z^2\ \text{primitive},\quad \max_i|s_i|L_i\asymp NH.
```

Use three lists each of $`O(N)`$ distinct positive integer speeds. The lists may overlap. All speeds $`v`$ satisfy $`v\asymp NH`$ and have supplied rational coordinates

```math
v=s\cdot z_v,\qquad z_v=J_v/b_v,\qquad
1\le b_v\le D,\quad J_v\in\mathbb Z^2,\quad
|J_{v,i}|\le D L_i,\qquad D=N^{o(1)}.
```

Here $`b_v`$ is integral. We call a list sparse when the number of ordered equal sums $`v_1+v_2=v_3+v_4`$ on it is $`o(N^3)`$. Require the first list to be sparse.

Take real time $`t`$ uniform modulo one. A hit in role $`i`$ is a pair $`(v,n)`$ with $`n\in\mathbb Z`$ and $`N(vt-n)\in I_{i,v}`$. The intervals lie in a fixed bounded range. The center is $`n/v`$ modulo one. Let $`S`$ be the sum of measurable periodic scores on ordered triples, one hit in each role at three distinct centers. Each score lies in $`[0,1]`$. At each time, fixing hits in any two positions leaves at most a fixed constant total score over the remaining position.

**Theorem 1.** For centered intervals we have

```math
\mathbb E S\le
  \prod_{i=1}^3\left(\frac1N\sum_v |I_{i,v}|\right)+o(1).
```

**Theorem 2.** Suppose the third list has integral coordinates with $`|z_{v,i}|\le C L_i`$ for a fixed $`C`$. The intervals in all three roles may now be arbitrary in the bounded range. In role $`i`$ one may also weight the hit by $`F_{i,v}(n)\in[0,1]`$ depending only on $`(n,v)`$. Require the score to be at most the product of the three hit weights. Then

```math
\mathbb E S\le
  \prod_{i=1}^3\left(\frac1N\sum_v |I_{i,v}|
  \,\mathbb E_{n\bmod v} F_{i,v}(n)\right)+o(1).
```

In particular on any list one may retain just the centers won in a least-speed election, possibly in a containing list. Whether another speed $`w`$ gives the same center is exactly the test $`v\mid wn`$.

**Corollary.** Take at most $`N`$ speeds of the indicated sizes in the union of a sparse list with the rational coordinates above and an arbitrary subset of the original integral box $`|z_{v,i}|\le C L_i`$. Then

```math
\liminf_{N\to\infty}
\Pr(\|v t\|>1/N\ \text{for every speed }v)>0.
```

One may first divide all speeds by a common positive integer and omit $`o(N)`$ arbitrary exceptions. In the corollary one may replace the fixed size bounds $`v\asymp NH`$ by tightness of $`v/(NH)`$ in $`(0,\infty)`$ with counting mass $`1/N`$ per label, provided the speeds after removing the exceptions are polynomially bounded and the coordinate requirements persist. See [the application](cover.md).

## 2. Proof guide

A hit has an integer numerator and two rational horizontal coordinates. If the three rows consisting of these data are dependent, lattice reduction gives a short relation on the speeds. The [subpower relation theorem](../harmonic-projections/README.md) controls that contribution. In the other case the determinant leaves a nonzero frequency in two torus coordinates.

1. [Transfer](transfer.md) inserts a prime dividing just one displacement, and expands the numerator requirements after a positive majorization. The multiplier tests retain the nonzero frequency.
2. [Harmonics](harmonics.md) uses [the plane sieve](../plane-sieve/README.md) through the estimate on lifts to control the part away from rational vectors. A truncation of the squared error is important on exceptional lattice shapes.
3. [Shells](shells.md) uses the nonzero frequency twice. Unit averaging gives decay in the denominator, and radial integration gives decay far from the rational vector.
4. [Completion](completion.md) converts the result into a sum of planar sections of the error box. Omitting the central section gives the upper bound for centered intervals.
5. For translated intervals we prove [a spacing lemma](mesh.md) and [a period estimate](weights.md). Together they allow the full numerator restrictions in Theorem 2, even for masks depending on many growing prime powers.
6. [The application](cover.md) uses the two estimates in different ways, first for the sparse triple and then for two sparse winners against a structural selection.

This leaves open the analogous bound for arbitrary speeds without the coordinate and side-length conditions and the unrestricted single-grid problem.

## 3. Finite checks

Run the [exact diagnostic tests](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 3,017 changes of lattice and divisibility data, including 1,231 with a nontrivial step in the kernel. It checks 330 sets of masks on 3,025 residue slices, 2,160 centered section bounds and 348 order estimates in the unit average. Including the omitted zero term would make 500 of the tested centered bounds fail. Direct interval intersections agree with the independent plane calculation in 180 tests. The checks illustrate finite identities. The limit arguments are in the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
