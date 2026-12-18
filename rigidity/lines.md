# Short relations generate all relations on an almost cover

[Main results and proof index](README.md)

Let $`V`$ consist of at most $`N`$ distinct positive integers. For uniform time $`t`$ modulo one, write $`p_N(V)`$ for the probability that all $`\|vt\|>1/N`$. A relation on $`V`$ is an integer vector $`a`$ with $`\sum_v a_v v=0`$. Its length is $`\sum_v|a_v|`$.

**Theorem 1.** Suppose $`p_N(V)\to0`$ as $`N\to\infty`$, with no height bound. For every $`K_N\to\infty`$ there is a sublist $`W\subseteq V`$ with $`p_N(W)\to0`$ such that every relation on $`W`$ is an integer linear combination of relations **on $`W`$** of length at most $`NK_N`$.

Equivalently, given any fixed $`\alpha>0`$, some $`C,\delta>0`$ and $`N_0`$ suffice so that $`N\ge N_0`$ and $`p_N(V)<\delta`$ imply the existence of $`W`$ with $`p_N(W)<\alpha`$ and the same generation property at length $`CN`$. Failure would give a contradictory sequence with $`C=j`$, $`\delta=1/j`$ and $`N`$ strictly increasing. The converse follows by a slow diagonal choice of accuracies tending to zero.

**Theorem 2.** Suppose $`\max V/\gcd V\le N^A`$, with $`A\ge1`$ fixed. There are constants $`C_A,\delta_A>0`$ such that for sufficiently large $`N`$ and real $`K\ge1`$ with $`p_N(V)+1/K\le\delta_A`$ there is $`W\subseteq V`$ satisfying

```math
p_N(W)\le C_A(p_N(V)+1/K)
```

whose relations are generated as above by its own relations of length at most $`KN`$.

Theorem 1 follows from Theorem 2 and [Fixed height, Theorem 1](../fixed-height/README.md). That result gives sublists still almost covering to which Theorem 2 applies with a single absolute $`A`$. The original $`N`$ is preserved throughout.

## 1. A two-dimensional lift

Use the [phase approximation lemma](phases.md), with constant $`D_A`$. Let $`H\ge200N`$ be an integer, and use a length cutoff $`L=D_A H`$. Every sublist $`S\subseteq V`$ inherits the normalized height bound. Let $`U`$ be the real span of the relations on $`S`$ of length at most $`L`$, inside $`\mathbb R^S`$. The row vector $`s=(v)_{v\in S}`$ belongs to $`U^\perp`$.

Suppose $`U`$ is a proper subspace of the real kernel of $`s`$. Then $`U^\perp`$ contains some integral vector $`n=(n_v)_{v\in S}`$ independent of $`s`$, by solving the rational equations. Consider on a uniform two-torus the integral forms

```math
vt+n_v x,\qquad v\in S.
```

For each fixed $`x`$ the prescribed phases $`n_v x`$ annihilate the short relations. By the lemma they can be approximated uniformly to $`1/H`$ by $`v\theta`$, for some $`\theta`$ depending on $`x`$. The miss probability at fixed $`x`$ differs from $`p_N(S)`$ by at most $`2N/H`$, by replacing each arc and translating $`t`$. This argument only needs pointwise existence of a translation at each $`x`$.

Let $`\epsilon_0>0`$ be the absolute threshold in the [common-start corollary on a torus](../torus-lines/README.md#the-direction-that-almost-covers). If $`p_N(S)+2N/H<\epsilon_0`$, then some direction accounts for a set $`T`$ of more than $`.51N`$ of the forms. Let $`R=S\setminus T`$ and $`r=|R|`$. We have $`0<r<.49N`$ by independence of $`s,n`$. Fixing $`v_0\in T`$, set

```math
b_v=v_0 n_v-v n_{v_0}.
```

This integer vector belongs to $`U^\perp`$, vanishes on $`T`$, and has nonzero entries everywhere on $`R`$.

## 2. Boundary cost proportional to the number removed

Write $`E_w=\{t:\|wt\|\le1/N\}`$ and

```math
B_v=\{t:|\|vt\|-1/N|\le1/H\}.
```

For every cross pair $`v\in T,w\in R`$, with $`g=\gcd(v,w)`$, we have

```math
\frac{\max(v,w)}g>L/2.
```

Indeed otherwise the two-term relation with coefficients $`w/g,-v/g`$ has length at most $`L`$, forcing the corresponding entry $`b_w=0`$. We obtain

```math
|B_v\cap E_w|\le\frac{24}{NH}. \tag{1}
```

For either sign of the boundary at $`v`$, the individual arc lengths are $`a=2/(Hv)`$ and $`c=2/(Nw)`$. The differences of arc centers form a translate of the grid of mesh $`1/\operatorname{lcm}(v,w)`$, each difference with multiplicity $`g`$. At most $`1+(a+c)\operatorname{lcm}(v,w)`$ grid points lie within the possible overlap arc. Thus the total for one sign is at most

```math
g\min(a,c)+vw(a+c)\min(a,c)
  \le \frac{2g}{N\max(v,w)}+\frac8{NH}
  \le\frac{12}{NH}.
```

This proves (1).

Let $`F_T`$ denote avoidance of all hits in $`T`$ and $`Y_R`$ the indicator of at least one hit in $`R`$. At each $`x\in[0,1)`$ use the phase approximation lemma on $`b_v x`$. Choose a translation $`\theta`$ satisfying

```math
\|v\theta-b_v x\|\le1/H\quad(v\in S).
```

Then

```math
\begin{aligned}
  p_N(T)-p_N(S)
  &=\int 1_{F_T(t+\theta)}Y_R(t+\theta)\,dt\\
  &\le \int 1_{F_T(t)}\sum_{w\in R}
    \mathbf1_{\{\|wt+b_w x\|\le1/N+1/H\}}\,dt
    +\sum_{v\in T,w\in R}|B_v\cap E_w|.
\end{aligned}
```

Indeed if $`F_T`$ holds at $`t+\theta`$ but fails at $`t`$, some speed $`v\in T`$ is within $`1/H`$ in phase of its boundary at $`t+\theta`$, since $`b_v=0`$. The error only matters when $`Y_R(t+\theta)=1`$, so the intersections in (1) suffice. In the first integral on the right we used the enlarged arc for each shifted hit in $`R`$.

Average the inequality in $`x`$. Each nonzero $`b_w`$ gives a uniform phase. Using (1) we obtain

```math
\big(1-2r/N-2r/H\big)p_N(T)
  \le p_N(S)+24r/H. \tag{2}
```

Only terms in the right side already independent of the chosen translation need to be averaged.

## 3. Iteration

Start with $`S=V`$. Whenever its short relations do not span its full real kernel, use §§1–2 and pass to $`T`$. At any nonempty prefix of this process the retained set has more than $`.51N`$ elements, so the removal counts $`r_i`$ up to that point sum to less than $`.49N`$. Writing $`a=2/N+2/H`$ gives

```math
\prod_i(1-a r_i)\ge 1-a\sum_i r_i
  >1-2.01\cdot .49>1/67.
```

Multiply each inequality (2) by the product of all preceding factors and telescope. At every stage we obtain

```math
p_N(S)\le 67\big(p_N(V)+12N/H\big). \tag{3}
```

For $`p_N(V)+N/H`$ sufficiently small this makes the condition $`p_N(S)+2N/H<\epsilon_0`$ hold at every stage, by induction. Every step removes at least one speed, so the process ends with a list $`W`$ whose short relations span its full real kernel. The [integral generation lemma](integral.md) gives generators of length at most $`C'_A L`$ on $`W`$ itself.

Finally take $`H=\lfloor KN/(C'_A D_A)\rfloor`$, increasing $`C'_A`$ to be at least one if necessary. For sufficiently small $`\delta_A`$ the preceding requirements hold, and (3) is the claimed estimate with an adjusted constant. This proves Theorem 2.

## 4. An equivalent rigidity statement

In particular let $`G`$ be any abelian group and label $`W`$ by elements $`z_v\in G`$. If $`\sum a_v z_v=0`$ on every defining short relation, then for some $`z\in G`$ one has

```math
z_v=\frac{v}{\gcd W}\, z\quad(v\in W).
```

Indeed the homomorphism $`e_v\mapsto z_v`$ kills the full integral kernel, so it factors through $`\sum a_v v/\gcd W\in\mathbb Z`$. This quotient is onto by the gcd identity. Conversely the assertion over all abelian groups implies integral generation by taking $`G`$ to be the free abelian group on the labels modulo the short relations.
