# Proportional rows and common divisors

[Main results and proof index](README.md)

We prove Theorem 3. For $`0<\tau<1`$ fix parameters

```math
\gamma=\tau/100,\qquad \theta=\gamma/10,\qquad
\rho=\theta/10^4,\qquad M=N^{1+\gamma},\qquad R=N^\rho.
```

Let $`V`$ be at most $`N`$ distinct nonzero rows in $`\mathbb Z^d`$. For $`T=N^{o(1)}`$ call a triple small if it can be written $`(t_1 u,t_2 u,t_3 u)`$ with integral $`|t_i|\le T`$ and a common rational vector $`u`$. We require only

```math
\sum_{\substack{v\in V^3\ \mathrm{distinct},\ \mathrm{not\ small}\\
k\ \mathrm{normal},\ h\le M}}\frac1h
  \le N^{2-\tau+o(1)}. \tag{A}
```

We may enlarge $`T`$ to be at least $`\log N`$. All asymptotics are uniform in the dimension and the size of the rows. The [tag bound](relations.md#1-upper-bounds) supplies (A) if $`E_+(V)\le N^{3-\kappa}`$, $`\tau`$ is sufficiently small in terms of $`\kappa`$ and every normal in the sum has a tag of norm $`\le T`$. More generally untagged normals of total weight $`\le N^{2-\tau+o(1)}`$ are allowed.

## 1. Two edges give many normals

For proportional rows $`x,y`$ let $`H_{xy}`$ be the height of their reduced rational ratio. It is infinite for nonproportional rows. For pairwise distinct rows $`x,y,z`$ with $`H_{xy},H_{xz}\le M/4`$, write primitive two-entry relations

```math
a x+b y=0,\qquad c x+d z=0,\qquad a,c>0.
```

For all coprime positive $`r\le M/(4H_{xy})`$, $`s\le M/(4H_{xz})`$, reduce

```math
(ra+sc,rb,sd)
```

to a primitive vector. The normals obtained have height at most $`M`$, no zero coordinates and distinct directions since $`r/s`$ is recoverable. There are $`\gg M^2/(H_{xy}H_{xz})`$ choices, since $`\sum_{j\ge2}1/j^2<1`$ bounds the proportion lost to common factors in the integer rectangle.

For a triple that is not small, each of these normals contributes at least $`1/M`$ in (A). This gives

```math
\sum_{\substack{x,y,z\ \mathrm{distinct},\ \mathrm{not\ small}\\
H_{xy},H_{xz}\le M/4}}
  \frac{1}{H_{xy}H_{xz}}
  \ll N^{1-\gamma-\tau+o(1)}. \tag{2}
```

In particular there are $`o(N)`$ such triples with both heights at most $`N^\theta`$. Delete all their labels. This changes miss by $`o(1)`$ by the union bound.

## 2. Components and exceptional pairs

In the remaining list take the graph $`H_{xy}\le N^\theta`$. Every path of two edges with distinct endpoints is a small triple. Hence its three pair heights are at most $`T`$. Thus every connected component is a clique, and every edge with $`T<H_{xy}\le N^\theta`$ is an isolated edge. For the rest of the proof the **components** $`C`$ refer to the graph $`H_{xy}\le T`$ only. The isolated larger edges give a matching between singleton components. Call those pairs exceptional.

Each component has size $`O(T^2)`$ by counting ratios to one member. No triple from three distinct components is small. Moreover

```math
\sum_{H_{xy}>N^\theta} H_{xy}^{-1}
  \ll N^{1-\theta}. \tag{3}
```

To see this, pairs with $`H_{xy}>M/4`$ cost $`O(N^{1-\gamma})`$. At fixed $`x`$, among the remaining heights above $`N^\theta`$ set aside one largest reciprocal, costing at most $`N^{-\theta}`$. The square of the sum of the others is at most the ordered sum of cross products including that largest term, by bounding each remaining square by its product with the largest. All these products qualify for (2). Cauchy over $`x`$ proves (3).

## 3. Test events on a component

Take uniform $`s\in\mathbb T^d`$ and arbitrary initial phases. We will use the event that **some** member hits its interval of length $`2/N`$, and also the symmetric difference of two such events with arbitrary choices of phases at each time. For either test write $`S_C`$ for its indicator. The elementary tests $`A_{Ci}`$ are the raw hit indicators at the one or two times, treating the two copies of a label separately. Put

```math
m_C=\sum_i \mathbb E A_{Ci},\qquad
\sum_C m_C\le4,\qquad \max_C m_C\le N^{-1+o(1)}.
```

Empty lists can be omitted. Always $`S_C\le\sum_i A_{Ci}`$.

Choose a root row $`w_C`$ in each component. Write $`w_C=B g`$ for a primitive integer row $`g`$ and positive integer $`B`$. Every member is $`(a_i/b_i)w_C`$ in lowest terms with $`b_i>0`$, $`b_i\mid B`$ and $`|a_i|,b_i\le T`$. Under uniform $`s`$ one can write

```math
g\cdot s\bmod 1=(n+u)/B,\qquad
n\in\mathbb Z/B,\quad 0\le u<1,
```

with $`n,u`$ independent uniform. Thus a raw test at a fixed $`u`$ is membership of $`n`$ in a single residue modulo $`b_i`$, or is empty, since $`2/N<1/b_i`$. The assignment changes only at $`O(T)`$ endpoints per raw test. Indeed, as the $`b_i`$ residues vary, the allowed intervals of $`u`$ have centers at spacing $`1/|a_i|`$ on the real line and lengths $`2b_i/(N|a_i|)`$, before intersecting with $`[0,1)`$. Hence there are $`N^{o(1)}`$ active cells of $`u`$ on which all assignments are constant, each of length at most $`2T/N`$. Outside them all tests vanish. We ignore boundary sets of measure zero.
