# A single grid in a rational two-generator progression

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove that almost coverage at the Lonely Runner radius in a rational two-generator progression of volume at most $`N^{1+\xi}`$ passes to a single grid of length $`N L_N`$, for some absolute $`\xi>0`$ and **every** prescribed $`L_N\to\infty`$. The denominators of the rows may vary up to $`N^\xi`$. There is no upper bound on the speeds. At large generator heights, the long axis by itself must supply such a grid.

The earlier [integral axis theorem](../planar-axis/README.md) and [rational axis theorem](../rational-planes/axis.md) gave positive density on that axis in the large-height range. We allow arbitrary concentrations of axis labels on shorter grids in both cubic estimates. In particular no sparsity assumption is made on the original list.

## 1. Statements

Write $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$. A grid is $`b[x]`$ with $`b`$ a positive integer. For a list $`V`$ of at most $`N`$ distinct positive integer speeds and a sublist $`E`$ put

```math
p_N(E)=\Pr_t(\|vt\|>1/N\text{ for every }v\in E)
```

at uniform time modulo one. A sequence with $`p_N(E)\to0`$ is an almost cover. We keep the original $`N`$ on all sublists.

Take

```math
V=\mathcal B\sqcup U\sqcup R.
```

In $`\mathcal B`$ require a representation

```math
\begin{gathered}
v=g(Ax_v+By_v),\qquad
g\in\mathbb Q_{>0},\quad A,B\in\mathbb Z,\quad \gcd(A,B)=1,\\
|x_v|\le I,\quad |y_v|\le J,\quad
1\le I\le J,\quad \operatorname{den}(x_v,y_v)\le D,\qquad D\ge1.
\end{gathered} \tag{1}
```

Here the denominator is the least positive integer clearing both coordinates. Let

```math
\mathcal B_0=\{v\in\mathcal B:x_v=0\},\quad
\mathcal B_1=\mathcal B\setminus\mathcal B_0,\qquad
H=\frac{\max(|A|I,|B|J)}{N},\quad
\rho=\frac{NH}{IJ D^2}.
```

Use the specified rows even when representations are not unique. We call $`\mathcal B_0`$ the axis and the rows in $`\mathcal B_1`$ shifted. The extra list $`U`$ is a union of selections from translated progressions. An exceptional set $`R`$ is unrestricted.

**Theorem 1.** Fix a nonnegative integer $`K`$. There exist $`\xi,\eta,c>0`$, $`C\ge1`$ such that the following holds for all sufficiently large $`N`$. Assume (1) with

```math
IJ\le N^{1+\xi},\qquad D\le N^\xi,\qquad |R|\le\eta N,
```

and take $`U`$ contained in at most $`K`$ translated progressions of length at most $`KN`$, allowing arbitrary integer translates and positive integer steps.

1. If $`p_N(V)<c`$ then for some $`b\ge1`$,

```math
|(\mathcal B\cup U)\cap b[CN]|>.51N. \tag{2}
```

If $`\rho\ge C`$ then $`\mathcal B`$ in (2) can be replaced by $`\mathcal B_0`$.
2. For every prescribed $`L_N\to\infty`$ there are steps $`b_N\ge1`$ such that **simultaneously for every almost-covering sublist** $`E\subseteq V`$,

```math
p_N(E\cap b_N[N L_N])\longrightarrow0. \tag{3}
```

If $`\rho\to\infty`$ one may delete $`\mathcal B_1`$ in (3), retaining the same simultaneous conclusion.

In particular use $`U=R=\varnothing`$ for the two-generator theorem. A centered ordinary integral progression is the case $`D=1`$. Under the displayed size assumptions $`H\ge C N^{3\xi}`$ suffices for the axis conclusion in (2).

**Theorem 2.** Take $`IJ\le N^{1+o(1)}`$, $`D=N^{o(1)}`$, $`|R|=o(N)`$ and let $`U`$ be tight in translated progressions. This means that for every $`\epsilon>0`$ some fixed $`K`$ as in Theorem 1 suffices after omitting at most $`\epsilon N`$ members of $`U`$ for all large $`N`$. If $`p_N(V)\to0`$ then for every $`L_N\to\infty`$,

```math
\min_b p_N(V\cap b[N L_N])\to0. \tag{4}
```

If $`\rho\to\infty`$ one may use just $`\mathcal B_0\cup U`$ in (4).

## 2. Proof and checks

1. [Reduction and conclusion](cover.md) counts the shifted rows on a grid, handles the change to polynomial height and shows how the two cubic estimates give the results.
2. [Two sparse winners and an arbitrary structural selection](mixed.md) proves the mixed estimate. On the auxiliary plane we replace the conditional calculation by [the unrestricted sparse pair theorem](../slope-colors/README.md#1-statement).
3. [The corrected sparse cube](cubic.md) restores lost hits on products with two or more shifted labels. With one shifted label and two on the axis we use the [localization by pair heights](../grid-blocks/local.md). The entire contribution from three axis labels uses the same localization and the correction on a single block.

Run the [finite checks](checks.md) using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

These theorems concern almost coverage and leave both the unrestricted single-grid question and the Lonely Runner Conjecture open.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
