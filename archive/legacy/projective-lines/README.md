# Infinite lines determined by two marks without any recurring gaps

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

In a stationary process with product pair intensities, one mark predicting a triple ratio forces recurrence. Two marks can go much further. They can specify the **entire infinite line** through their points even though no admissible change of coordinates produces a recurring real or finite displacement. We construct such a process using slopes in an affine lattice. In particular this obstruction persists when one tests all places together.

## 1. Setting

Use the adèles $`G=\mathbb R\times F`$, with $`F=\mathbb A_f`$ the finite adèles, $`K=\widehat{\mathbb Z}`$ and Haar measure giving $`[0,1]\times K`$ volume one. Use simple point processes with marks, invariant under translations and simultaneous positive rational dilations on $`G`$. The marks travel unchanged. Require intensity $`dx\,\alpha(db)`$ with $`\alpha`$ of finite positive mass and ordered factorial pair intensity equal to its product square.

All coordinates of any difference of distinct points are nonzero almost surely. For a pair $`x,y`$, its [line](../finite-poles/README.md#1-statement) consists of the points $`z`$ for which the coordinatewise ratio

```math
R(x,y,z)=(z-x)/(y-x)
```

is an adèle, including $`x,y`$ themselves. Equivalently, three distinct points on a line have the same residue at infinitely many primes.

For a real or finite displacement to recur it must be an atom of the displacement measure per unit volume within the corresponding translation component, for some bounded window on the other coordinates. Use the [admissible charts](../free-charts/README.md#1-charts), allowing also [constant factors in the volume](../point-charts/removal.md#1-a-constant-volume-factor). These are invertible measurable changes of the real or finite coordinate modulo null sets. They may be random and dependent on the process, subject to the stated symmetries of joint reanchoring and dilation.


## 2. The example

**Theorem 1.** There exists a process as above with marks $`h_x\in W=(1,2)\times K`$, with the following properties almost surely.

1. For **every** pair $`x,y`$ the line is infinite. Its marked points in ratio coordinates are exactly

```math
\left\{\left(\frac{\lambda U(h_y)}{U(h_\lambda)}, h_\lambda\right):
\lambda\in\mathbb Q,\quad h_\lambda=(1-\lambda)h_x+\lambda h_y\in W\right\}, \tag{1}
```

where $`U(h)_\infty=h_\infty`$ and $`U(h)_p=1+p h_p`$ for every prime $`p`$. In particular all the multipliers $`U(h)`$ are idèles. For each $`\lambda\ne0,1`$, the odds $`R/(1-R)`$ factor as $`\lambda U(h_y)/((1-\lambda)U(h_x))`$.

2. Every point in the cell $`\mathbb R\times K`$ belongs to arbitrarily long finite collinear configurations inside that cell.

3. In any admissible law there is **no** recurring real displacement after the real change and **no** recurring finite displacement after the finite change. In fact at each individual place, in any coordinate system of [Chart Rigidity](../chart-rigidity/README.md#1-comparing-two-systems), there is no triple of distinct points with rational ratio in that coordinate. This applies to the original coordinates too.

The claims about changes hold almost surely in each joint law, including countable families. The obstruction in item 3 applies even if the marks are first forgotten. Indeed join any such extension to the original marks by conditional independence given the unmarked process. This preserves the symmetries by uniqueness of conditional distributions.

Thus [prediction from one mark](../marked-slopes/README.md#1-model-and-conclusion) does not extend to arbitrary functions of two marks, even with the displayed factorization for each member of a countable list. The example fails to cover for any family of measurable sets depending on the given marks and having finite mean volume. It leaves open the role of such lines in a covering process.

## 3. Proof and checks

* [Slopes at every place](model.md) gives the construction and its lines.
* [Rational triples in recurring classes](triples.md) proves a general criterion for excluding chart recurrence and applies it to the example.
* [Mark differences and holes](marks.md) distinguishes repeated values in one sample from atoms in a translation component and verifies failure of coverage.
* [Finite checks](checks.md) test the ratio formulas and the counting argument.

The real construction is related to the direction processes of [El-Baz, Marklof and Vinogradov](https://arxiv.org/pdf/1306.0028#page=1). For distributional limits of directions using adèlic lattices see also [El-Baz](https://arxiv.org/pdf/1710.07944#page=3). Here we start directly with a random affine lattice. The additional step is to use an affine denominator that varies at **every** finite place and stays a unit at all of them.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
