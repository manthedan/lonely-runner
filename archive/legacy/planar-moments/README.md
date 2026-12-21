# Mixed moments and deletion in planar boxes

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Every almost cover by at most $`N`$ positive integer speeds selected from a single translated arithmetic progression of length $`N^{1+o(1)}`$ lies on a common grid of length $`N^{1+o(1)}`$. Here we use the Lonely Runner radius $`1/N`$. The selection within the progression can be arbitrary.

More generally, we treat speeds in a centered two-generator progression of volume close to $`N`$. Unless many labels lie on a common short grid, the set needs more than $`7N/9`$ labels and its coefficient rows must escape every algebraic curve of fixed degree. Even after any deletion of $`5N/18`$ labels it still contains many arithmetic progressions of every fixed length.

The method proves conditional second moments and mixed third moments in planar boxes with arbitrary side lengths. We need only a fixed power of $`N`$ in the height above the scale $`N`$. The proof transfers selected triples to a model with much larger generators, retaining the necessary information on numerators and on short lattice vectors.

## 1. A deletion theorem

Let $`V`$ consist of at most $`N`$ distinct positive integers. Write

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\text{ for all }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  E_+(V)&=\#\{(v,w,x,y)\in V^4:v+w=x+y\}.
\end{aligned}
```

Here $`t`$ is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer. Choose relatively prime integers $`A,B`$ and integral half-lengths $`1\le I\le J`$. Suppose every $`v\in V`$ has an integral row $`b_v=(x_v,y_v)`$ with

```math
v=A x_v+B y_v,\qquad |x_v|\le I,\qquad |y_v|\le J.
```

Put $`H=\max(|A|I,|B|J)/N`$.

**Theorem.** Fix $`\epsilon>0`$ and an integer $`k\ge3`$. There are $`c>0`$ and $`N_0`$ depending only on them such that if

```math
N\ge N_0,\qquad H\ge N^\epsilon,\qquad
IJ\le N^{1+c},\qquad p_N(V)<c,
```

at least one of the following holds.

1. At least $`cN`$ labels lie in $`|B|\{1,\ldots,J\}`$.
2. The list has $`|V|\ge(7/9+c)N`$. Every subset $`U\subseteq V`$ obtained by deleting at most $`(5/18+c)N`$ labels satisfies

```math
E_+(U)\ge cN^3.
```

It contains at least $`cN^2`$ increasing $`k`$-term arithmetic progressions. In each of these progressions the coefficient rows themselves form an arithmetic progression. Every two entries $`v,w`$ in the progression have independent rows and $`H(v,w)\ge N\sqrt H`$.

**Translated progression theorem.** For every fixed $`\epsilon>0`$ there are $`c>0,N_0`$ with the following property. If $`N\ge N_0`$,

```math
\begin{gathered}
V\subseteq A+B\{-J,\ldots,J\},\quad
\gcd(A,B)=1,\qquad 1\le J\le N^{1+c},\\
\max(|A|,|B|J)\ge N^{1+\epsilon},
\end{gathered}
```

then $`p_N(V)\ge c`$. This implies the opening assertion by dividing out any common factor and then restoring it. The [proof and planar extension](central.md) also give, in the second planar alternative, a positive-density subset whose rows, after one invertible linear transformation, satisfy a uniform bound on their proportion near each algebraic curve of prescribed degree.

## 2. Asymptotic form

Take $`N\to\infty`$, $`IJ=N^{1+o(1)}`$, $`H\ge N^\epsilon`$ and $`p_N(V)\to0`$. Assume that each first coordinate $`x_v`$ is nonzero. One may discard $`o(N)`$ exceptions. Split

```math
V=W\sqcup S
```

so that $`E_+(W)=o(N^3)`$ and for each $`\eta>0`$ all but $`\eta N`$ labels of $`S`$ belong to boundedly many bounded-rank generalized arithmetic progressions of volume $`O(N)`$, with bounds allowed to depend on $`\eta`$. Here a generalized arithmetic progression is a translate of the image of an integral box under an integer linear form, with volume equal to the number of indices. Such a split exists after extraction by [the progression decomposition](../progressions/README.md#1-separating-the-speeds). We require no regularity of the selections within the progressions.

At each rational center $`m/v`$ keep only the longest interval of radius $`1/(Nv)`$, so the least speed giving that center wins. Write $`M_V(U)`$ for the expected number of winning hits from labels in $`U`$ at uniform time, with the election in $`V`$. We prove

```math
\liminf M_V(W)>1,\qquad
  \liminf M_V(S)>5/9.
```

These inequalities also hold with separate elections within $`W,S`$. In particular the respective label proportions relative to $`N`$ have lower limits above $`1/2`$ and $`5/18`$.

If $`H=N^{o(1)}`$ then the whole list lies on a grid of length $`N^{1+o(1)}`$. A common factor of the generators can always be divided out and restored in the conclusions. The constraints on $`W`$ and $`S`$ leave open whether every almost cover in the stated boxes must have many labels on a short grid.

## 3. Proof map

* [Congruences on multipliers](residues.md) extends the estimates of [Planar boxes](../planar-boxes/README.md), including a third label on the long axis. [Transfer of nonzero levels](torus.md) compares time along a scalar flow with two independent torus coordinates and then with a scalar flow at higher polynomial height.
* [The compact cutoff](compact.md) uses the first two numerators to recognize short bases of a lattice in the third factor. [Lifting the windows](embedding.md) supplies integral rows on the full presentations needed for this calculation.
* [The mixed moment theorems](mixed.md#1-hypotheses) extend the [conditional second moment](../joint-moments/README.md#1-statement) and [both mixed third moments](../level-pairs/README.md#1-statements) to these planar hypotheses with the indicated elections and observations. They apply even without almost coverage.
* [The mass bounds and deletion theorem](consequences.md) combine those estimates with [the strict sparse mass bound](../dilation-mean/README.md) and [the two-displacement inequalities](../coupled-mass/README.md). This also proves the deletion theorem at fixed positive margins by contradiction.
* [Translated progressions and the spread of the rows](central.md) applies the argument of [Central layers](../central-layers/README.md) using the planar moment estimates. Lifting the resulting progression gives the required normalization in two dimensions.

## 4. Finite checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_residues.py
python3 -IB check_transfer.py
python3 -IB check_compact.py
```

The [residue check](check_residues.py) tests 27,426 character sums and 5,991 projected plane averages. The [transfer check](check_transfer.py) compares exact one-dimensional probabilities with 11,760 torus sections including numerator residues. The [compactness check](check_compact.py) tests 636 horizontal characters, 14,665 basis replacements and the Fourier constant terms of products of Fejér kernels. These examples supplement the asymptotic arguments.
