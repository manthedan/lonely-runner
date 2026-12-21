# Small blocks with a linear loss under deletion

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The [grid of sole winners](../all-sole/README.md#1-the-theorem) gives conditional bounds when the surviving labels keep their former election at each center. A faster label at the same center can become active after re-election. We obtain a simultaneous statement for the actual misses by grouping labels in disjoint blocks, each lying among the divisors of a short common integer after rescaling. The same statements hold if no election is made.

## 1. Statement

Take at most $`N`$ distinct positive integer speeds in $`V`$. Use uniform $`t`$ modulo one and count $`v`$ as a hit if $`\|vt\|\le1/N`$. Write

```math
\begin{aligned}
  p_N(U)&=\Pr(\text{no label of }U\text{ hits}),&
  b[L]&=\{bi:1\le i\le L,\ i\text{ integral}\},\\
  H(v,w)&=\max(v,w)/(v,w),&
  d_\xi(v)&=\#\{w\in V\setminus\{v\}:H(v,w)\le N^{1+\xi}\},\\
  a_V(v)&=\#\{(x,y,z)\in V^3:x+y=z+v\}.
\end{aligned}
```

Elect the least speed giving each center $`n/v`$. Let $`\omega_v`$ denote the fraction of centers won by $`v`$ in the original list $`V`$.

Suppose $`p_N(V)\to0`$ but for some $`H_N\to\infty`$ the quantity $`\min_{b\ge1}p_N(V\cap b[NH_N])`$ does not tend to zero. Fix any exponent $`B`$ permitted in [Residual grid](../residual-grid/README.md#1-statements), so $`B<2.702`$.

**Theorem.** On a subsequence there are constants $`c,\xi>0`$ and an almost-covering sublist $`U\subseteq V`$ on a grid of fixed polynomial length with the following properties. Fix any tolerance $`0<\eta<1`$. For all sufficiently large indices we have disjoint nonempty blocks $`R_i\subseteq U`$, union $`R`$, a set $`A\subseteq R`$ and positive integers $`d,Q,b_i`$ with

```math
\begin{gathered}
|R|\ge cN,\qquad R\subseteq d[N^B],\qquad
R_i\subseteq b_i\{a:a\mid Q\},\qquad
\log Q\le(\log N)^{1-\epsilon},\\
\max_{v\in R}a_V(v)=o(N^2),\qquad d_\xi(v)< N^{1-\xi},\
\omega_v\ge c\quad(v\in R).
\end{gathered} \tag{1}
```

Here $`\epsilon>0`$ may depend on $`\eta`$. In fact $`Q`$ can be taken to be a fixed power of $`\operatorname{lcm}(1,\ldots,\lfloor(\log N)^{1-2\epsilon}\rfloor)`$.

There are pairwise disjoint events $`E_i`$ on which **all** hits of $`U`$ lie in $`R_i`$, at one center, with their number between one and $`1/c`$. For every $`v\in R_i`$,

```math
\Pr(E_i,\ v\text{ hits})\ge 2c/N.
```

Moreover $`|A\cap R_i|\ge c|R_i|`$. For every $`v\in A\cap R_i`$ the probability on the left is still at least $`2c/N`$ if we require that $`v`$ win in $`U`$.

For every union $`S=\bigcup_{i\in I}R_i`$ simultaneously, put $`u=|S|/N`$ and $`m_i=p_N(U\setminus R_i)-p_N(U)`$. Then

```math
2cu\le \sum_{i\in I}m_i
  \le p_N(U\setminus S)-p_N(U)
  \le\min\left\{2u,\ \sum_{i\in I}m_i+2u^2+\eta u\right\}. \tag{2}
```

In particular, **re-elect within $`U\setminus S`$**. Conditional on a miss by this list, each $`v\in S`$ has raw hit probability at least

```math
\frac{2c}{N\,[p_N(U)+2u]}.
```

For $`v\in A\cap S`$ we may require election in $`U`$ in this conditional bound. The hits in $`S`$ at these times occupy exactly one center except on a set of unconditional measure at most $`p_N(U)+2u^2`$.

One may instead require $`\eta=o(1)`$ along the subsequence with $`Q=N^{o(1)}`$, by a diagonal choice. These conclusions allow several labels at the selected center. They do not assert a linear cost for deleting an arbitrary proper subset of a block.

## 2. Proof and checks

* [A partition by prime valuations](partitions.md) puts nearly all active labels in the same cell as the reduced denominator of their center. The estimate works on arbitrary polynomial lists.
* [Selection and deletion](selection.md) keeps the grid and degree bounds while passing to ordinary hits. It also proves the simultaneous inequalities.

From this directory run the following checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_cells.py
python3 -IB check_deletions.py
```

The checks illustrate the finite steps and are unnecessary for the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
