# Prime labels at both ends of a repeated path

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

## 1. Result

Use the [normalized graph of Path Repetitions](../path-repetitions/README.md#2-the-graph) in the high-degree range. Write $`\lesssim,\gtrsim,\asymp_*`$ allowing uniform factors $`P^{o(1)}`$ within each sequence, and keep the scales

```math
K\asymp_*P^k,\quad \ell\asymp_*P^{1-t},\quad R=K(\ell/P)^2,\quad
Y\asymp_*P^{k+1-\beta},\qquad X=P Y,\qquad T=P X.
```

In particular $`0\le t\le\beta/2`$. Use the assignment bound at $`t=0`$ and the selected pairs with their class exclusion at $`t>0`$.

**Theorem 1.** For every $`\epsilon>0`$ there exists $`\eta>0`$ such that if

```math
1/4\le\beta\le1/3+\eta,\qquad 2\le k\le 2+(3-\beta)(3/8+\eta),
```

then necessarily

```math
k\ \ge\ 3-\min\left(8t,\ \tfrac89(\tfrac13-2t)\right)
  -\epsilon\ \ge\ \tfrac{91}{33}-\epsilon. \tag{1}
```

The exponents in the assignment bound and class exclusion may depend on the sequence.

For instance in the parameters $`K=hP^2`$, $`Y=Nh`$, with $`P=N^{3/8+o(1)}`$, $`1\le h\le N^{3/8+o(1)}`$, this requires $`h\ge N^{25/88-o(1)}`$ in the high-degree graph. This result leaves the mixed case open.

## 2. Two choices of labels

The proof uses the same three-prime graphs as [Rectangles](../rectangles/README.md), now with a loss on both sides of the graph. We count these losses in two ways, corresponding to the two terms in (1).

* [Paths](paths.md) chooses paths at one scale of repetition. We call $`r`$ a tag when it is one of the first two primes of the system and can vary while the other prime $`p`$, the projected path and three digits stay fixed. At $`\beta=1/3`$ each class used has $`P^{d+o(1)}`$ tags with $`3-k\le d\le z=1/3-2t`$.
* [Projections](projections.md) gives the common graph inequalities for two tags from the same class, keeping the multiplicity of an individual edge in the original system.
* [Comparison](comparison.md) shows that a strict inequality in those parameters would force an assignment on the original pairs.
* [Choices](choices.md) first places a fresh label at each endpoint before pairing tags. This limits $`d`$ to $`8t`$. A second count uses the actual two labels at the middle of each path. If $`d`$ is close to $`z`$, the number of tags at a right vertex leaves very little room to restrict those two labels. This gives $`d\le8z/9`$.

## 3. Finite checks

Run the [finite checks](check.py) with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py
~~~

* In modular systems with restricted label sets, 1,122 classes give 33,338 choices of a tag and two fresh labels. Of the groups at fixed class and labels, 11,554 admit distinct tags and 4,362 are singletons.
* The actual labels give 6,528 occurrences in 696 simultaneous multiplicity bands, with 25,046 degree and projection comparisons and 11,864 counts from an outer edge. The fresh labels give 49,732 occurrences in 3,489 bands, with 99,466 comparisons and 19,196 counts from a pair of paths.
* An integer mesh checks 19,485 fresh-label margins, 18,636 actual-label margins and 24,725 second comparisons. The minimum on the mesh for the row exponent is $`546/198=91/33`$.

The checks illustrate finite identities and inequalities. The arguments above give the asymptotic conclusion.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
