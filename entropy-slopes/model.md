# Modeling frequent differences at one prime

[Main results and proof index](README.md)

Let $`W`$ consist of $`N`$ distinct integers, $`\mathcal E=\{(x,y)\in W^2:x>y\}`$, $`d_e=x-y`$ for $`e=(x,y)`$, and $`r(d)=\#\{e:d_e=d\}`$. Write $`E`$ for its additive energy and $`\zeta=E/N^3`$. The heights of the integers are unrestricted.

**Lemma 2.** Fix $`0<\eta<1/2`$ and $`G\ge2`$. Put

```math
B=\eta^{-1}\log(2N),\qquad
P=B\log(2 B G).
```

We can retain a family $`\mathcal H\subseteq\mathcal E`$ so that the multiplicity $`f`$ of the omitted edges satisfies

```math
\sum_{d>0} f(d)^2\le 4\eta N^3. \tag{8}
```

For any $`U\ge1`$ there are a prime $`q`$ and an assignment $`\omega:W\to\mathbb F_q`$ such that

```math
\begin{aligned}
  q&\asymp \frac{N}{\zeta}\max(U,P),\\
  \#\{(x,y)\in W^2:\omega(x)=\omega(y)\}&\ll N,\\
  \#\{(x,y,z,w)\in W^4:\omega(x)-\omega(y)=
  \omega(z)-\omega(w)\}&\ll E.
\end{aligned} \tag{9}
```

For every two retained edges $`e,e'`$ and every $`1\le a,b\le G`$ with $`b d_e=a d_{e'}`$, the associated differences of $`\omega`$ satisfy the same equation modulo $`q`$. The assignment may depend on $`U`$.

## 1. A set of generators

Call a positive difference frequent when $`r(d)\ge\eta N`$. Choose a maximal subset $`d_1,\ldots,d_D`$ of the frequent differences with no nonzero relation $`\sum_i c_i d_i=0`$ with integer $`|c_i|\le2`$. Then

```math
D\ll B.
```

Indeed join points of $`W`$ at the selected differences, coloring by the positive difference. This simple undirected graph has at least $`D\eta N`$ edges, with at most two incident edges per color at each vertex. For $`D>0`$, pruning low-degree vertices leaves a nonempty subgraph of minimum degree at least $`D\eta`$. Take $`k=\lceil\log(2N)\rceil`$. If $`D\eta>6k`$, from any start in the subgraph there are at least $`(4k)^k`$ walks of length $`k`$ using distinct colors, since the used colors forbid at most $`2k`$ choices at a step. For a fixed start and end, every such walk uses the same signed set of colors by the defining independence, so there are at most $`k!`$ walks. This contradicts $`(4k)^k>N k!`$.

By maximality, twice every frequent difference is an integer combination of the $`d_i`$ with coefficients of absolute value at most four. Indeed a relation involving the new difference has coefficient of absolute value one or two there.

## 2. Short descriptions of vertices

Start with the bipartite graph of all frequent edges between two copies of $`W`$, oriented as in $`\mathcal E`$. Delete vertices of current degree below $`\eta N`$ until none remain, keeping the surviving edges as $`\mathcal H`$. The initial omitted multiplicity has squared sum at most $`\eta N^3`$, and the pruning removes at most $`2\eta N^2`$ edges of multiplicity at most $`N`$. More precisely, these two sources use disjoint differences, since pruning takes place only among the frequent ones. Thus (8) holds.

Identify the two copies of any repeated label and forget the orientations. The resulting graph on the incident labels has minimum degree at least $`\eta N`$. Its number of components and the diameter of each component are $`O(1/\eta)`$. For the diameter use the disjoint neighborhoods of vertices spaced three steps apart on a shortest path.

Use one root in each component. Form an integer vector $`z`$ consisting of the $`D`$ selected differences and twice each root. For every incident label $`x`$ choose a shortest path from its root. Summing the descriptions of twice the differences along that path gives an integer vector $`v_x`$ of length $`O(B)`$ with

```math
v_x\cdot z=2x,\qquad \|v_x\|_\infty\ll1/\eta.
```

## 3. Preserving equations

For each required relation $`b(x-y)=a(x'-y')`$ on retained edges, take the integer row $`b(v_x-v_y)-a(v_{x'}-v_{y'})`$. Let $`M`$ consist of a basis over $`\mathbb Q`$ drawn from these rows. They annihilate $`z`$. All entries have size $`O(G/\eta)`$.

Sample a prime $`q`$ uniformly from $`[Y,2Y]`$ for $`Y=C(N/\zeta)\max(U,P)`$ with $`C`$ a sufficiently large absolute constant, restricting to primes for which one fixed nonzero rank minor of $`M`$ stays nonzero. At rank zero use determinant one. All integer minors, including those obtained after adjoining one row $`v_x-v_y`$ or $`v_x-v_y-v_w+v_u`$ on incident labels, have absolute value at most $`\exp(O(P))`$ by the determinant expansion. Hence each nonzero one rules out at most $`O(P/\log Y)`$ primes in this interval. By the prime number theorem $`\gg Y/\log Y`$ choices remain. Every required relation is still in the row span of $`M`$ modulo such a prime, since the enlarged rank cannot exceed its value over $`\mathbb Q`$.

Take a uniform vector $`z'`$ in the kernel of $`M`$ modulo $`q`$ and put $`\omega(x)=v_x\cdot z'`$ for the incident labels. Assign all other labels independent uniform values in $`\mathbb F_q`$. This guarantees the required relations.

For a pair or quadruple equality false in the original integers and involving only incident labels, the corresponding row has nonzero dot product with $`z`$. Appending it to $`M`$ therefore raises the rational rank. Using a nonzero minor of the increased rank shows that except with probability $`O(P/Y)`$ the rank also increases modulo $`q`$. In that case the conditional probability of the equality on the sampled vector is $`1/q`$. If a nonincident label survives cancellation in the proposed equality, its coefficient has size one or two, giving probability $`1/q`$ directly. If all such labels cancel, apply the previous argument to the remaining row.

Consequently the expected counts on the left in (9) are at most

```math
N+O(N^2P/Y),\qquad E+O(N^4P/Y).
```

These are $`O(N)`$ and $`O(E)`$ by the choice of $`Y`$. Markov's inequality gives a simultaneous choice, proving Lemma 2.
