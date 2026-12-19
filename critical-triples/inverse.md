# An inverse theorem for triples of small individual weight

[Theorems](README.md) · [Overlaps and the weight argument](overlap.md)

## 1. Statement

Take three lists of at most $`N`$ distinct positive integer labels each, all at most $`N^{C_0}`$ for fixed $`C_0`$. Use a family of triples with nonnegative weights of total $`\gg N^2`$, each at most $`N^{-1+o(1)}`$, and total at most one through any pair of fixed labels in specified roles. Suppose all three pair heights on these triples exceed $`N^{1+\beta}`$ for fixed $`\beta>0`$. Use the definitions in [the main statement](README.md#1-statement).

**Theorem 2.** Suppose one of the following on the whole family.

1. For some fixed $`\epsilon>0`$ one has $`D\ge N^{2+\epsilon}`$ and a relation of height at most $`N^{1+o(1)}`$.
2. There are integral $`c,b`$ on each triple $`v`$, with

```math
c\cdot v=c\cdot b=0,\qquad 0<\|c\|_\infty\le N^{1+o(1)},
  \qquad 1\le |b_i|\le N^{o(1)}. \tag{18}
```

Then on a further subsequence a single rational plane of the type in [the second exclusion](README.md#2-further-exclusions) contains triples of weight $`\gg N^2`$ on all three lists, with at least two specified roles shifted. In the second case we can take $`I=N^{o(1)}`$ and all roles shifted. Every relation occurring in either hypothesis has all entries nonzero for large $`N`$, by the pair heights. The vectors in (18) can vary from triple to triple.

## 2. A translated progression on a family of full exponent

First consider the unweighted problem with $`N^{3-o(1)}`$ triples satisfying (18). We show that $`N^{3-o(1)}`$ of them lie in one set of the form

```math
v=r x_0+s g,\qquad 0<|r|\le N^{o(1)},\quad |s|\le N^{1+o(1)},
  \qquad\operatorname{den}(r,s)\le N^{o(1)}, \tag{19}
```

where $`x_0`$ is a first-role label and $`g`$ a positive integer of polynomial size. In particular all three rows of those triples are shifted.

By pigeonholing $`b`$ at subpower cost assume it is fixed. Write the labels as $`x,y,z`$. There are $`N^{1-o(1)}`$ choices of $`x`$ with $`N^{2-o(1)}`$ triples each. Indeed those with fewer than half the total number of triples divided by $`N`$ cannot account for half the triples. Fix such an $`x`$. Put

```math
Y=b_1y-b_2x,\qquad Z=b_1z-b_3x.
```

These integers are nonzero by the pair heights and have polynomial size. By (18), $`c_2Y+c_3Z=0`$. Thus each occurring ratio $`Y/Z`$ has reduced height at most $`N^{1+o(1)}`$, using absolute values for the height. The vertices $`Y`$ are distinct among themselves, as are the $`Z`$.

View these pairs as a bipartite graph. Discard vertices $`Z`$ of degree less than half the edge count divided by $`N`$. Some $`Y_0`$ then has $`N^{1-o(1)}`$ neighbors left. Pigeonhole $`g_x=\gcd(Y_0,Z)`$ on these neighbors, using the divisor bound on $`Y_0`$. This leaves $`N^{1-o(1)}`$ neighbors

```math
Z=g_x k,\qquad 0<|k|\le N^{1+o(1)}.
```

They still support $`N^{2-o(1)}`$ edges with unrestricted $`Y`$.

On all but a negligible fraction of those edges, $`Y/g_x=m/d`$ in lowest terms has $`d\le N^{o(1)}`$ and $`|m|\le N^{1+o(1)}`$. To see the denominator assertion, fix any small $`\xi>0`$. Values $`|k|<N^{1-\xi/2}`$ supply $`O(N^{2-\xi/2})`$ edges. Else if $`d>N^\xi`$, the reduced denominator $`d|k|/\gcd(k,m)`$ of $`Y/Z`$ forces $`\gcd(k,m)\ge N^{\xi/2-o(1)}`$. For fixed $`Y`$ the number of such $`k`$ is $`O(N^{1-\xi/2+o(1)})`$ by divisors of $`m`$. Likewise for any fixed small $`\xi>0`$, $`|m|>N^{1+\xi}`$ forces $`\gcd(k,m)\ge N^{\xi-o(1)}`$ by the reduced numerator. Use these bounds with $`\xi`$ tending to zero sufficiently slowly. All estimates are uniform in the chosen $`x`$ by using the common lower bound on its initial number of edges.

Now $`x,y,z`$ on these $`N^{2-o(1)}`$ edges all have form (19) relative to $`x,g_x`$, by the formulas for $`Y,Z`$. For each such $`x`$ let $`S_x`$ be the participating $`y`$-labels, numbering $`N^{1-o(1)}`$. By Cauchy–Schwarz

```math
\sum_{x,x'} |S_x\cap S_{x'}|
  \ge N^{-1}\left(\sum_x |S_x|\right)^2
  =N^{3-o(1)}.
```

Some $`x_0`$ therefore has $`N^{1-o(1)}`$ neighbors $`x`$ with intersection $`N^{1-o(1)}`$ each. By [the translated overlap calculation](overlap.md#1-translated-sets) every such representation transfers to $`x_0,g_{x_0}`$ with the same type of bounds, uniformly. This proves (19) for $`N^{3-o(1)}`$ distinct triples, adding the contributions from different $`x`$.

## 3. Covering the triples by subpower many sets

In case 1 of Theorem 2 use [dense short relations, Theorems 1–2](../dense-planes/README.md#1-statement). For a family of $`N^{3-o(1)}`$ triples we obtain a box

```math
ia+jb,\quad |i|\le I,\quad |j|\le J,\quad i,j\in\mathbb Z,
  \quad 1\le I\le J,\quad IJ=N^{1+o(1)}, \tag{20}
```

containing $`N^{3-o(1)}`$ triples, with positive integral generators after reflections and permutation. Its parametrization is injective through enlargement of both sides by $`N^{1+\epsilon/2}`$. For every captured triple at most one position can be on the axis $`i=0`$, by the pair heights. In fact any two of its rows are independent, since for dependent nonzero rows the speed ratio has height at most $`\max(I,J)`$. Solving at two such rows shows the generators have polynomial size. Writing $`a=g_0A,b=g_0B`$ with $`A,B`$ coprime gives

```math
\max(AI,BJ)/N\ge N^{1+\epsilon/2-o(1)}
```

by the kernel vector $`(B,-A)`$ and the lower bound on $`IJ`$.

In case 2 use (19). For the pair $`x_0,g`$ divide by its gcd $`g_0`$ to get positive coprime $`A,B`$. Set $`I`$ to a subpower upper bound on $`|r|`$, at least one, and $`J`$ to an upper bound $`N^{1+o(1)}`$ on $`|s|`$, at least $`N`$. Then $`\max(AI,BJ)/N\ge N^{\beta-o(1)}`$. Indeed after clearing any two row denominators the pair's reduced entries are bounded by $`N^{o(1)}\max(AI,BJ)`$. This argument applies to any two labels in the set having the required pair height.

For clarity, the conclusions above give a subpower covering in **both** cases. For each fixed $`\theta>0`$ sufficiently small there is $`\sigma>0`$ such that if any subfamily has more than $`N^{3-\sigma}`$ triples, it has at least $`N^{3-\theta}`$ triples in one box of the appropriate type, for all sufficiently large $`N`$ on the sequence. For (20) require $`N^{1-\theta}\le IJ\le N^{1+\theta}`$ and the stated enlargement. For (19) use $`N^\theta,N^{1+\theta}`$ in the coordinate and denominator bounds. The generators can all be required to have size at most $`N^{2C_0+10}`$, by the displayed constructions. Failure with $`\sigma\to0`$ gives a sequence contradicting the appropriate full-exponent result. Repeatedly remove such groups until at most $`N^{3-\sigma}`$ triples remain. At most $`N^\theta`$ sets have been used.

At fixed $`\theta`$ the leftover weight is $`o(1)`$ in units of $`N^2`$. Let $`\theta`$ decrease to zero sufficiently slowly, using the stated individual weight bound. This gives $`N^{o(1)}`$ sets with uniform subpower allowances, with all but $`o(N^2)`$ weight assigned to them. The [overlap argument](overlap.md) now gives a single plane containing positive weight on this scale.
