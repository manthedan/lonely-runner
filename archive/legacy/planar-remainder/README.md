# Additive structure outside every two-generator box

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose an almost cover has few pairs of relatively small height. Delete any translated arithmetic progression of length $`O(N)`$, or even a whole centered two-generator box of volume $`O(N)`$. **The remaining speeds still contain a positive density of arithmetic progressions of each fixed length.** This holds for arbitrary sizes of the original speeds. The selection of speeds inside the deleted box is completely unrestricted.

## 1. Result

Let $`V`$ consist of at most $`N`$ distinct positive integers and set

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for all }v\in V),\qquad
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)}.
```

Time is uniform on the circle. Write $`E(A)`$ for the number of ordered quadruples from $`A`$ satisfying $`x+y=z+w`$. Use $`\beta=2.71397957871768\ldots`$ from [Compatible branches](../branches/README.md#1-a-bound-for-weighted-triples).

**Theorem.** For each fixed $`K\ge1`$ and integer $`k\ge3`$ there are constants $`0<\delta<1/2`$, $`C<\infty`$ and $`N_0`$ with the following property. If $`N\ge N_0`$ and $`p_N(V)<\delta`$, at least one of these conclusions holds.

1. At least $`\delta N^2`$ ordered pairs from $`V`$ have height at most $`N^{\beta-\delta}`$, and some positive integer $`g`$ satisfies

```math
\#\{v\in V:g\mid v,\ v/g\le N^{\beta-\delta}\}
\ \ge\ N\exp(-C\log N/\log\log N).
```

2. For **every** choice of integers $`u,v`$ and positive integers $`I,J`$ with $`IJ\le KN`$, put

```math
P=\{ui+vj:i,j\in\mathbb Z,\ |i|\le I,\ |j|\le J\},
  \qquad W=V\setminus P.
```

Then $`E(W)\ge\delta N^3`$ and $`W`$ contains at least $`\delta N^2`$ distinct increasing $`k`$-term arithmetic progressions, each having **all** pair heights greater than $`N^{\beta-\delta}`$.

Here a translated progression is included by taking $`I=1`$ and $`u`$ equal to its first term. No bound on the translation or common difference is needed. Conclusion 2 permits much more structure elsewhere, so this result does not exclude almost covers with few small pairs.

## 2. A separated presentation comes for free

First suppose that $`V\subset [1,N^A]`$ for fixed $`A`$, $`p_N(V)\to0`$ and, with $`\eta_N\downarrow0`$,

```math
\#\{(x,y)\in V^2:H(x,y)\le N^{\beta-\eta_N}\}=o(N^2). \tag{1}
```

We claim that for any sequence of the boxes in the theorem,

```math
\liminf E(V\setminus P)/N^3>0. \tag{2}
```

Suppose otherwise, passing to a subsequence on which the ratio tends to zero. Write $`S=V\cap P`$. By [Dense equations](../dense-equations/README.md#3-additive-consequences) we have $`E(V)\gg N^3`$. Removing one speed destroys at most $`4N^2`$ quadruples, so $`|S|\gg N`$.

Choose one pair of indices for each label in $`S`$. Two of the rows are linearly independent. Otherwise the rows are all integral multiples of a single primitive vector, with multipliers of absolute value at most $`\max(I,J)\le KN`$. Their speeds would all have pair heights at most $`KN`$, contrary to (1). Solving the two independent equations by determinants shows that both $`|u|`$ and $`|v|`$ are polynomially bounded.

The substantial intersection also gives $`IJ\asymp N`$. With $`g=\gcd(|u|,|v|)`$ we have

```math
\frac{|u|I+|v|J}{g}>N^{\beta-\eta_N}
```

because there is a pair in $`S`$ above this height. Every nonzero integral relation $`um+vn=0`$ is a nonzero integral multiple of $`(v/g,-u/g)`$. Hence

```math
\max\left(\frac{|m|}{I},\frac{|n|}{J}\right)
\ \ge\ \frac{\max(|v|J,|u|I)}{g I J}
\ >\ \frac{N^{\beta-\eta_N}}{2 K N}. \tag{3}
```

The right side divided by $`N`$ tends to infinity. This is where the pair-height assumption gives the needed separation without an extra hypothesis on the progression.

Arrange $`I\le J`$ and pass to a further subsequence. If $`I\to\infty`$, take the diagonal horizontal basis with entries $`\sqrt{IJ/N}/I`$ and $`\sqrt{IJ/N}/J`$, and take step row $`(u,v)`$. Its determinant is $`1/N`$ and the two side parameters are comparable to $`I,J`$. If $`I`$ stays bounded, take horizontal basis $`1/N`$, step $`v`$ and one offset $`u`$, with layer $`i`$ and horizontal index $`j`$. Here $`J\asymp N`$. In both cases all chosen indices occur in a bounded window, every fixed window has polynomially bounded speeds, and (3) implies [the relation condition for arbitrary colors](../ray-colors/README.md#1-setup).

Color the chosen indices by membership in $`S`$, using zero elsewhere. We have a single presentation with an exact selection. The [application of the two conditional moments](../shorter-colors/README.md#6-application-to-almost-covers) now gives $`\liminf p_N(V)>0`$, a contradiction. Indeed the hypotheses on $`W`$ are exactly (1) restricted to $`W`$ and $`E(W)=o(N^3)`$, and (1) holds on the whole list as required. The observation can register speed cutoffs and bins for the displaced time by additional bits on the same indices. This proves (2).

## 3. Counting progressions

If $`|W|\le N`$ and $`E(W)\gg N^3`$, then $`W`$ contains $`\gg_k N^2`$ increasing $`k`$-term progressions, where constants may also depend on the energy lower bound. We give the short counting argument because the size of the largest speed can be arbitrary.

By [the energy and progression criterion](../progressions/README.md#1-separating-the-speeds), a bounded-rank progression of volume $`O(N)`$ contains $`\gg N`$ labels from $`W`$. Choose a single preimage of each such label in its integer box $`B=\prod_{i=1}^d[0,L_i)`$, giving a set $`T`$ with $`|T|\ge \rho|B|`$ for some fixed $`\rho>0`$. Thus $`|B|\asymp N`$ and the affine map to the labels is injective on $`T`$.

Choose $`m`$ so that any subset of $`[0,m)\cap\mathbb Z`$ of density at least $`\rho/2`$ contains a nonconstant $`k`$-term progression, by [Szemerédi's theorem, Theorem 9.1.1 in Zhao's notes](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=301). Fix $`0<\epsilon\le\rho/(4d)`$. Take any nonzero step $`y\in\mathbb Z^d`$ with

```math
0\le y_i\le\epsilon L_i/m.
```

There are $`\gg N`$ choices, since the count including zero is at least $`(\epsilon/m)^d |B|`$. For uniform $`x\in B`$, each $`x+\ell y`$ with $`0\le\ell<m`$ belongs to $`T`$ with probability at least $`\rho-d\epsilon`$, by counting lost slices at the boundary. For a positive fraction of $`x`$ the proportion of such $`\ell`$ belonging to the index set of hits is at least $`\rho/2`$. Thus $`\gg N^2`$ pairs $`(x,y)`$ give a $`k`$-term progression in $`T`$. It maps to a nonconstant progression, which we orient increasingly.

An increasing image progression has at most $`m^2`$ such witnesses. For its first two terms the chosen preimages are fixed. The two distinct positions $`\ell_1,\ell_2`$ in the sampled line determine $`x,y`$ uniquely, also when the order has been reversed. This proves the asserted count. Any $`o(N^2)`$ exceptional ordered pairs can spoil only $`o_k(N^2)`$ progressions, since two entries and their positions determine a progression.

## 4. Restoring arbitrary heights

Suppose the theorem fails. Choose counterexamples for $`\delta=1/j`$, $`C=j`$ with $`N`$ strictly increasing and tending to infinity. Write $`\eta_N=1/j`$ along this sequence. For each counterexample take a box $`P`$ witnessing failure of conclusion 2.

By [Fixed height, Theorem 1](../fixed-height/README.md), take sublists $`U\subset V`$ still satisfying $`p_N(U)\to0`$ and with $`A=U/q\subset [1,N^{C_*}]`$, where $`q=\gcd U`$ and $`C_*`$ is absolute. The same $`N`$ is used. Common scaling preserves $`p_N`$, pair heights, energy and counts of progressions.

The pair estimate (1) holds on $`U`$. Otherwise on a subsequence some $`x\in A`$ has $`\gg N`$ partners of height at most $`N^{\beta-\eta_N}`$. The [divisor bound at polynomial height](../dense-equations/README.md#2-proof) gives one gcd $`g`$ with at least $`N\exp(-O(\log N/\log\log N))`$ such partners. Each partner is at most $`g N^{\beta-\eta_N}`$ and divisible by $`g`$. Returning to $`V`$ gives both parts of conclusion 1, with step $`qg`$ and with the asserted constants for large $`j`$.

We show $`E(U\setminus P)\gg N^3`$. It suffices to contradict any subsequence on which the ratio tends to zero. Since $`E(A)\gg N^3`$ by [Dense equations](../dense-equations/README.md#3-additive-consequences), the same deletion bound as in §2 gives $`|U\cap P|\gg N`$. Again choose independent representing rows in this intersection and let $`D`$ be the absolute value of their determinant. The two values represented are multiples of $`q`$, so

```math
1\le D\le2IJ,\qquad u'=Du/q,\quad v'=Dv/q
  \quad\text{are integral}.
```

Consequently $`DA`$ has polynomial height, and deleting the box with steps $`u',v'`$ and the original sides gives exactly $`(D/q)(U\setminus P)`$. Apply (2) to $`DA`$. This contradicts the supposed energy ratio.

Now §3 gives $`\gg N^2`$ progressions in $`U\setminus P`$ even after discarding those containing any pair from (1). Both the energy and these counts persist in $`V\setminus P`$, contradicting the choice of $`P`$ for large $`j`$.

## 5. Finite checks

The [checks](check_transfer.py) test the relation length, transfer by determinants and multiplicity of line witnesses, including noninjective box maps. Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_transfer.py
```
