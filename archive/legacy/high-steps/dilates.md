# A set of small doubling containing many multiples

[Results](README.md) · [Short relations on the steps](relations.md)

Write $`a[S]=\{a,2a,\ldots,\lfloor S\rfloor a\}`$ for a positive integer $`a`$, and use $`a[-S,S]`$ for the symmetric version including zero. All subpower bounds are uniform on the specified families. No height bound is needed here.

## 1. Many rich steps

Fix $`\beta,\sigma>0`$. Put $`K=N^{\beta+o(1)}`$, $`S=N^{\sigma+o(1)}`$, using integer parts. Suppose a set $`B\subset\mathbb Z`$ has

```math
|B|=KS N^{o(1)},\qquad |B+B|\le KS N^{o(1)}.
```

Call $`K N^{o(1)}`$ distinct positive integers $`a`$ rich steps if for each of them

```math
|B\cap a[-S,S]|\ge S N^{-o(1)}.
```

Here the number of rich steps is required to have exponent $`\beta`$.

**Lemma.** For every fixed $`\epsilon>0`$, eventually there is one nonzero integer $`b`$ such that every rich step has

```math
k_a a=m_a b,\qquad
1\le k_a\le N^\epsilon,\qquad 1\le |m_a|\le K N^\epsilon.
\tag{1}
```

In particular the reduced height $`\max(a,a')/\gcd(a,a')`$ of every two rich steps is at most $`K N^{o(1)}`$. In (1) the two bounds may use subpower losses by diagonal choice.

### Maximal progressions

For any fixed $`d`$ and any $`d`$ rich steps, allowing repetitions,

```math
P=a_1[-S,S]+\cdots+a_d[-S,S]
  \quad\text{satisfies}\quad |P|\le KS N^{o(1)}.
\tag{2}
```

Indeed for each $`a`$ write $`E_a=\{j:|j|\le S,\ aj\in B\}`$. Take a maximal disjoint family of translates of $`E_a`$ by integers in $`[-S,S]`$. These translates lie in $`[-2S,2S]`$, so there are only $`N^{o(1)}`$ of them. By maximality the same translates of $`E_a-E_a`$ cover $`[-S,S]`$ in the integers. This covers $`P`$ by $`N^{o(1)}`$ translates of $`dB-dB`$, where $`dB`$ means repeated addition. Apply the [Plünnecke–Ruzsa inequality](../common-residues/tools.md#2-small-sumsets).

Pass on any subsequence to limits $`u_d`$ of the logarithms to base $`N`$ of the maximum sizes in (2), for every positive integer $`d`$. This is a nondecreasing sequence bounded above by $`\beta+\sigma`$. Fix $`0<\eta<\min(\epsilon,\sigma)/50`$. Some fixed $`d`$ satisfies $`u_{d+1}-u_d<\eta/d`$, by divergence of the harmonic series. Put $`M=\lceil N^{2\eta/d}\rceil`$ and take a maximizing $`P`$ for this $`d`$. Hence for **every** rich $`a`$,

```math
|P+a[-S,S]|\le M |P|.
\tag{3}
```

Use [Tao and Vu, Corollary 1.11](https://arxiv.org/pdf/math/0701005#page=5) on this symmetric progression in the integers, with $`t=1000M`$. It gives a symmetric progression

```math
Q=\Big\{\sum_{i=1}^r n_i b_i: n_i\in\mathbb Z,\ |n_i|\le L_i\Big\}
  \supseteq P,\qquad r\le d,\qquad
\prod_i(2L_i+1)\ll_d t^d |P|.
\tag{4}
```

We use the integer parts of the lengths, deleting zero directions. Its coordinate map is injective even when the lengths are multiplied by $`t`$. In particular the size bound uses the cardinality of $`P`$, regardless of collisions in its original presentation.

### A one-dimensional section

Fix a rich $`a`$. The sum $`p+ja`$, with $`p\in P`$ and $`1\le j\le S`$, has some value with at least $`S/M`$ representations by (3). Subtract one representation from all the others and itself. This supplies a set $`E`$ of at least $`S/M`$ vectors, including zero, of the form

```math
(n,\mathbf z),\quad |n|\le S,\quad |z_i|\le2 L_i,\quad
n a=\sum_i z_i b_i.
```

The vectors lie on a line. Indeed, for $`m=100M`$ the first coordinate is injective on the sumset $`mE`$ by (4) and properness, so $`|mE|\le 2mS+1`$. If $`E`$ is noncollinear, project linearly into the plane preserving distinctness and one noncollinear triple. Triangulate the convex hull using all projected points as vertices. There are at least $`|E|-2`$ triangles, by Euler's formula or by inserting the points successively. Each triangle gives $`\binom{m-1}{2}`$ distinct points of the projected $`mE`$ in its dilated interior by positive integer barycentric weights summing to $`m`$. These interiors are disjoint, contradicting the upper bound for large $`N`$.

Thus the primitive integer direction $`(k,\mathbf z)`$ of the line, with $`k>0`$, satisfies

```math
k a=\sum_i z_i b_i,\qquad
k\le 4M,\qquad |z_i|\le 8M L_i/S.
\tag{5}
```

In fact every vector in $`E`$ is an integer multiple of the primitive direction, and one multiplier has absolute value at least $`S/(4M)`$.

### Counting steps

Only directions with $`8M L_i\ge S`$ can occur. If at least two directions pass this test, (4) and (5) give at most

```math
4M\prod_{8M L_i\ge S} (24M L_i/S)
  \ll_d M(M/S)^2 M^d KS N^{o(1)}
  \le K N^{-\sigma+8\eta+o(1)}
```

possible positive $`a`$, fewer than the given number. If none pass there is no rich step. Thus exactly one passes, independently of $`a`$. Its generator $`b`$ gives (1), since $`8M L_i/S\ll_d M^{d+1} K N^{o(1)}`$. This proves the lemma along a further subsequence of every subsequence.

## 2. The energy consequence

Let $`0<\rho<1`$ be fixed. Assign at most $`N`$ distinct positive integers to at most $`N^{\rho+o(1)}`$ grids of length $`N^{1-\rho+o(1)}`$. Suppose their additive energy, the number of ordered solutions to $`v_1+v_2=v_3+v_4`$, is $`N^{3-o(1)}`$. Then $`N^{1-o(1)}`$ of the assigned integers lie in one grid of length $`N^{1+o(1)}`$.

Indeed take $`B`$ of size $`N^{1-o(1)}`$ with $`|B+B|\le N^{1+o(1)}`$ by the [additive energy lemma](../common-residues/tools.md#3-additive-energy). Combine identical steps. Discard the portion of $`B`$ assigned to steps with fewer than $`N^{1-\rho-o(1)}`$ of its elements, choosing a sufficiently slow subpower loss that this costs $`o(|B|)`$. The remaining steps are rich in the sense of Section 1 with $`\beta=\rho`$, $`\sigma=1-\rho`$.

Apply (1) and retain a common value of $`k_a=k`$ by pigeonholing, losing only a subpower factor in the number of elements. These elements are multiples of $`g=|b|/\gcd(k,b)`$. Each has quotient by $`g`$ at most $`|m_a|S\le N^{1+o(1)}`$. This proves the assertion. The same proof applies to energy of an ambient list with $`o(N)`$ exceptions if the energy on the assigned part itself has the stated lower bound.
