# A quantitative speed cutoff on unrestricted lists

[Main results and proof index](README.md)

Let $`V`$ be any set of at most $`N`$ positive integer speeds, $`\|x\|`$ distance to an integer, and $`p(S)=\Pr_t(\|vt\|>1/N\text{ for all }v\in S)`$ at uniform time modulo one. Denote the final miss by $`P=p(V)`$. At each center keep the widest interval, resolving any endpoint conventions up to null sets. Let $`M_{>B}`$ be the total length kept at speeds $`v>B`$.

## 1. The estimate

For any fixed $`\delta>0`$, suppose $`M_{>B}\le1-\delta`$ for some real $`B>0`$. Then for every $`R\ge2`$,

```math
p(V\cap[1,RB])\ll_\delta P+
  \exp\big(-c_\delta\sqrt{\log R\log(2+\log R)}\big).
\tag{1}
```

This includes every cutoff with $`\#\{v>B\}\le(1-\delta)N/2`$. No sparsity condition on any sublist is needed. The estimate holds for $`N`$ larger than an absolute constant.

Take integers $`L,n\ge1`$ and scales $`B_j=2^{jL}B`$. Let $`E_j`$ be the miss event for speeds up to $`B_j`$ and $`P_j=|E_j|`$. Its boundary has at most $`2N B_j`$ points. Put $`m_j=M_{>B_j}-M_{>B_{j+1}}`$, so $`\sum_{j\ge0}m_j\le1-\delta`$. For $`j\ge1`$ compare the new hits at step $`j+1`$ with the miss event one step before $`j`$. By [the event estimate](frequency.md#4-testing-an-event) with $`\beta=1/2`$,

```math
P_j-P_{j+1}\le m_j P_{j-1} + D,\qquad D=C2^{-L/4}.
\tag{2}
```

Indeed the new hits lie in $`E_j\subset E_{j-1}`$ and are covered by centers assigned to the band $`(B_j,B_{j+1}]`$. Any wider interval at a repeated center would already have given a hit if assigned to a preceding band. The estimate applies in the same way to all speeds beyond $`B_{j+1}`$ tested against $`E_j`$, giving

```math
P_{j+1}-P\le M_{>B_{j+1}}P_j+D.
```

Combining,

```math
P_j\le \frac{P+2D}{\delta} +\frac{m_j}{\delta}P_{j-1}.
```

Any product of $`k`$ different factors $`m_j/\delta`$ is at most $`(k\delta)^{-k}`$ by the arithmetic-geometric mean inequality. Iteration yields

```math
P_n\ll_\delta P+D+(n\delta)^{-n}
```

since $`\sum_{k\ge1}(k\delta)^{-k}<\infty`$. Write $`T=\log_2 R`$. For sufficiently large $`T`$ take $`n=\lfloor\sqrt{T/\log T}\rfloor`$, $`L=\lfloor T/n\rfloor`$. Then $`nL\le T`$ and both $`L`$ and $`n\log(n\delta)`$ are at least a positive constant times $`\sqrt{T\log T}`$. This proves (1), enlarging its implicit constant for bounded $`T`$.

## 2. A count cutoff beyond half

For sufficiently large $`N`$, (1) also holds with absolute constants at any $`B`$ satisfying

```math
\#\{v>B\}\le(1/2+\kappa)N,
```

where $`\kappa`$ is the absolute constant from [Uniform turnover, Theorem A](../uniform-turnover/README.md#1-simultaneous-restrictions). This additional conclusion uses that theorem qualitatively. In fact there are absolute $`\eta>0`$ and $`R_0<\infty`$ such that, for sufficiently large $`N`$ with $`P\le\eta`$, fewer than $`.49N`$ speeds exceed $`R_0B`$. Otherwise a sequence with $`P\to0`$ and $`R_0\to\infty`$ would have at most $`.51N`$ speeds below or at this cutoff, almost covering by Theorem A. This contradicts the [uniform miss bound for $`.51N`$ labels](../uniform-turnover/transfer.md#1-a-common-comparison). Apply §1 with $`\delta=.02`$ at $`R_0B`$, increasing the absolute constants to cover $`R\le R_0^2`$ and $`P>\eta`$.

## 3. Logarithmic moments of the least hitting speed

Suppose the list covers except for a null set. At uniform time let $`T(t)`$ be the least hitting speed. At either cutoff in §§1–2 the random variable $`\log^+(T(t)/B)`$ has moments of every fixed order bounded uniformly. In fact

```math
\int \exp\!\left(c\sqrt{U(t)\log(2+U(t))}\right)\,dt\ll1,
  \qquad U(t)=\log^+(T(t)/B),
```

for sufficiently small $`c>0`$, with dependence on $`\delta`$ in §1. This follows by summing (1) on successive integer bins of $`U`$. For a nonzero miss $`P`$, set $`T=\infty`$ on the uncovered event. Discard an upper tail of measure $`\min(1,C' P)`$ of $`T`$, splitting a tie measurably as needed. Taking $`C'`$ at least one and at least the implicit constant on $`P`$ in (1) gives the same integral bound over the remaining times. These claims concern the first hit. A speed that always hits together with smaller speeds need never appear in that law.
