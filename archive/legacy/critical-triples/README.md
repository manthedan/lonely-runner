# Two ranges of integer relations forced by failure of a single grid

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For at most $`N`$ distinct positive integer speeds $`V`$ put

```math
p_N(V)=\Pr_{t\bmod1}(\|vt\|>1/N\text{ for every }v\in V).
```

An almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$. We study the proposed single-grid conclusion

```math
\min_{g\ge1}p_N(V\cap g[N L_N])\longrightarrow0
  \quad\text{for every prescribed }L_N\to\infty, \tag{1}
```

where $`g`$ is an integer and $`[s]=\{1,\ldots,\lfloor s\rfloor\}`$. We restrict the triples that can obstruct (1). This leaves (1) open at unrestricted heights, as well as the exact Lonely Runner problem.

## 1. Statement

Use three roles, each a sublist of $`V`$. A list $`W`$ is sparse if its ordered additive energy satisfies

```math
E_+(W)=\#\{(x,y,z,w)\in W^4:x+y=z+w\}=o(N^3).
```

For a triple $`v=(v_1,v_2,v_3)`$ of distinct labels write

```math
\begin{aligned}
  G&=\gcd(v_1,v_2,v_3),& D&=\max_i v_i/G,\\
  u_i&=\gcd(v_j,v_k)/G,& H_{jk}&=\max(v_j,v_k)/\gcd(v_j,v_k)
  &&(\{i,j,k\}=\{1,2,3\}).
\end{aligned}
```

Write $`\lambda(v)`$ for the minimum sup norm of a nonzero integral relation on $`v`$, allowing zero coordinates. A normal is a primitive integral relation $`a`$ on $`v`$ with all coordinates nonzero. Write $`h=\max|a_i|`$.

**Theorem 1.** If an almost cover fails (1), on some subsequence there are a constant $`\delta>0`$, three roles with the first two in a common sparse list, triples with positive weights $`w(v,a)`$ on their normals, satisfying

```math
\sum_{v,a} w(v,a)\gg N^2,\qquad w(v,a)\le1/h,\qquad
\sum_{v_i,a:\ d\mid a_i/u_i} w(v,a)\le 1/d \tag{2}
```

for any fixed pair in the complementary positions and any integer $`d\ge1`$. Here $`u_i\mid a_i`$. Choose the sign by $`a_1>0`$. In addition

```math
\begin{gathered}
H_{jk}>N^{1+\delta},\qquad u_i=N^{o(1)},\qquad
  \frac{\text{largest speed}}{\text{second largest speed}}
  =N^{o(1)},\qquad H_{jk}=D N^{o(1)},\\
|a_i|=h N^{o(1)},\qquad \min_{v,a}h\to\infty.
\end{gathered} \tag{3}
```

One of the following holds uniformly.

* **Shorter relations.** We have

```math
\exp((\log N)^{1/2000})< \lambda(v)=h\le N^{1-\delta},\qquad
Nh/2\le D\le N^{2.702-\delta}. \tag{4}
```

There is no integral $`b`$ with $`a\cdot b=0`$ and $`1\le |b_i|\le\exp(\gamma\sqrt{\log h})`$ in all positions, for an absolute $`\gamma>0`$.
* **Quadratic height.** We have

```math
D=N^{2+o(1)},\qquad
h=N^{1+o(1)},\qquad\lambda(v)=N^{1+o(1)}. \tag{5}
```

No nonzero integral relation $`c`$ on $`v`$ of sup norm at most $`N^{1+\delta}`$ admits any integral $`b`$ with

```math
c\cdot b=0,\qquad 1\le |b_i|\le N^\delta\quad(1\le i\le3).
\tag{6}
```

There is one normal per triple in (4) and at most $`N^{o(1)}`$ per triple in (5). The exclusions concern each triple individually. In (5) there must be $`N^{3-o(1)}`$ distinct triples. More precisely one can take either $`\lambda(v)=o(N)`$ uniformly, with $`a`$ shortest, or $`\lambda(v)\gg N`$ uniformly with $`\gg N^3`$ triples having $`\sum_a w(v,a)\gg 1/N`$.

The weights come from actual simultaneous hits. Specifically one may use

```math
w(v,a)=c_* N^2\int S(v,a;t)\,dt
```

for a constant $`c_*>0`$ and measurable scores $`0\le S\le1`$ on uniform time modulo one. Positive scores require $`|v_i t-n_i|\le1/N`$ with distinct rational centers $`n_i/v_i`$ and $`a\cdot n=0`$ on a common real lift. At each time the sum of scores is bounded by a fixed constant. The roles lie in a single $`g[N^C]`$ for some absolute $`C`$, and all claims apply after dividing by $`g`$. When $`V`$ itself is sparse one can take all roles sparse.

**One progression position.** If any one role lies in an integer generalized arithmetic progression of bounded rank and volume $`N^{1+o(1)}`$, we can additionally require $`h\ge N^\eta`$ and $`D=Nh N^{o(1)}`$ for some fixed $`\eta>0`$. This applies in particular when the proof produces two sparse positions and one layer of a structural class. See [the one-progression argument](progression.md), which also permits one small reduced entry on the opposite pair.

## 2. Further exclusions

The same weighted family may be required to have the following additional properties on **every further subsequence**. Its weight in any of the listed configurations is $`o(N^2)`$. Use the labels after division by $`g`$.

1. Two positions are each on a union of $`N^{o(1)}`$ grids of lengths $`N^{1+o(1)}`$, with no restriction on the third.
2. All three positions are in one rational plane with at least two shifted rows. Here use the [plane conventions](../rational-planes/README.md#1-planar-data)

```math
v_i=g_0(Ax_i+By_i),\quad (A,B)=1,\quad
|x_i|\le I,\quad |y_i|\le J,\quad\operatorname{den}(x_i,y_i)=N^{o(1)},
```

```math
1\le I\le J,\quad IJ=N^{1+o(1)},\quad
H=\max(AI,BJ)/N\ge N^\epsilon
```

for any fixed $`\epsilon>0`$. Use polynomially bounded positive integers $`g_0,A,B`$. A row is shifted if $`x_i\ne0`$. The denominators are separate per label.

In fact in the second assertion the pair height condition already excludes two unshifted rows.

## 3. Inverse statements and proof guide

The [inverse results](inverse.md) hold separately for positive weight on the scale $`N^2`$ with each pair carrying bounded weight and each triple carrying at most $`N^{-1+o(1)}`$. At pair heights above $`N^{1+\delta}`$, a relation of height $`N^{1+o(1)}`$ with either $`D\ge N^{2+\epsilon}`$ or a perpendicular vector with nonzero subpower entries forces $`\gg N^2`$ weight inside one rational plane as in §2. The argument on perpendicular vectors uses translated progressions. The large-$`D`$ assertion uses [dense short relations](../dense-planes/README.md#1-statement) and upgrades the conclusion on the mass captured.

* [Short grids](local.md) extends the local centered estimate to separate radii and establishes the comparisons on the rectangles used for §2.
* [Reduction](reduction.md) obtains a positive excess on triples with large pair heights, outside every rectangle of the specified kinds in the sense of §2. It uses the [one-sided shortened interval criterion](../single-translate/criterion.md#1-sufficient-moments).
* [Removing speed and divisor ranges](cuts.md) preserves a positive excess while imposing the subpower restrictions in (3).
* [Inverse statements](inverse.md) and [overlaps of progressions](overlap.md) force a single plane in the two cases above.
* [The two ranges](finish.md) obtains actual scores and completes the proof.

[Finite checks](checks.md) use Python 3.10 or later with assertions enabled.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
