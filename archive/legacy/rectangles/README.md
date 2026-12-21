# Rectangles and a third prime in the graph of multipliers

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At high degree, [Path Repetitions](../path-repetitions/README.md#2-the-graph) forces many primes giving the same path. We choose two of these primes on a single path and change the last label at an endpoint. This yields a three-prime graph. A count of rectangles in the original bins is strong enough to contradict the degree bounds in this graph when the original degree has the full exponent.

## 1. Main result

Take the [normalized graph data of Path Repetitions](../path-repetitions/README.md#2-the-graph). Use exponents to base $`P`$ as there, with $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform factors $`P^{o(1)}`$. In particular $`K\asymp_*P^k`$ denotes the number scale for rows, $`\ell\asymp_*P^{1-t}`$ their degree, $`R=K(\ell/P)^2`$ the upper count scale for chosen bins, and

```math
Y\asymp_* P^{k+1-\beta},\qquad X=P Y,\qquad T=P X
```

the three resolutions. The labels are primes of size $`\asymp_*P`$.

**Theorem 1.** There is an absolute $`\eta>0`$ such that the normalized graph data are impossible if

```math
1/4\le\beta\le1/3+\eta,\qquad
2\le k\le 2+(3-\beta)(3/8+\eta),\qquad 0\le t\le\eta.
```

The assignment exponent at $`t=0`$ can be any fixed positive constant.

In particular the normalized graphs in a putative failure just above $`[P]=3/8`$ must have a fixed power loss in the degree. The high-degree case with $`t`$ bounded away from zero and the mixed case require further arguments.

## 2. Argument

We first establish three estimates on the original graph.

* [Covers](covers.md) rules out simultaneous rational approximations of total cost up to $`K P^{(1-\beta)/2-\epsilon}`$. For positive $`t`$ this uses only distinct reduced fractions. It also supplies a uniform assignment exponent on passing to $`t=0`$ from positive $`t`$.
* [Energy](energy.md) gives a fourth-moment bound for the bins after removing few rows. We majorize the bin indicator by a sum over all integer labels in the scale, and remove the rows responsible for any large frequency contributions.
* [Rectangles](products.md) counts simultaneous visits by three primes via product fibers of the circle. The two bin coordinates yield a grid. We use both choices of a pair through the distinguished prime.

The rest of the proof combines the estimates with [the first rank comparison](../path-repetitions/alternative.md#1-parameters).

* [Systems](systems.md) records the order of limits and the restrictions needed before choosing a path.
* [Two tags](tags.md) counts repetitions, recovers many fresh edges from the same endpoints and estimates the three-prime graph.
* [The final comparison](finish.md) proves Theorem 1.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) tests the following finite calculations.

* On cyclic groups it sums 23,130 terms for the translation multiplier and checks 1,470 frequencies and 12 fourth moments in floating point.
* From 162 fiber cases it obtains 1,162 occupied arrays and 3,156 excess preimages beyond one per occupied value. It counts 45,460 rectangles with 26,428 images, checking the local Cauchy inequality and the change of variables.
* In complete rational systems with restricted endpoint labels it tests 31,680 classes and 633,600 ordered distinct tag pairs. There are 9,228,715 simultaneous endpoint choices including the diagonal and 6,694,354 excluding it.
* Exact comparisons check 3,200 cost margins, 123,410 density settings and 1,541,540 instances of the second lift inequalities.

These tests illustrate the finite steps. The proofs above supply the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
