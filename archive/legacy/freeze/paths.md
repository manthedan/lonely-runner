# Freezing the pair gcds along paths

[Main results and proof index](README.md)

Let $`N,H\to\infty`$ with $`\log H=o(\log N)`$. Use three lists of positive integers bounded by $`N^C`$ for fixed $`C`$. Let a finite family of triples $`(x,y,z)`$ from the lists carry nonnegative weights. Put

```math
G=\gcd(x,y,z),\qquad
u_x=\gcd(y,z)/G,\quad
u_y=\gcd(x,z)/G,\quad
u_z=\gcd(x,y)/G.
```

Assume all $`u_i\le H`$, as holds for a primitive relation of height at most $`H`$ with three nonzero coefficients.

For each position and fixed value $`x`$ at that position form the bipartite graph of the triples there, with $`y,z`$ the moving labels. Write

```math
M_v=\frac{x}{\gcd(x,v)}
```

for any moving label at that anchor. Define analogous graphs at the other two positions.

**Lemma.** There is a subfamily of total weight at least

```math
H^{-O(\log\log\log H/\log\log H)}
```

times the original weight with the following property at every position and anchor. In every connected component of its graph, for every vertex $`v_0`$,

```math
\gcd_{v\text{ in the component}} M_v
\ \ge\ M_{v_0}\exp\!\left(-8\log H-
  \frac{2\log x}{\log\log H}\right)
  =M_{v_0}N^{-o(1)}. \tag{1}
```

The assertion therefore holds along paths of arbitrary length, also after further deletion or splitting vertices into copies. We do not require a bound on prime power multiplicities in $`x`$.

## 1. Random partitions at one anchor

Take $`H`$ sufficiently large and put

```math
\rho=\frac1{\log\log H},\qquad
J=\left\lceil\log_2(4\log H/\log 2)\right\rceil.
```

For $`p\mid x`$ put $`e_p=\nu_p(x)`$ and $`t_p(v)=\nu_p(\gcd(x,v))`$. Independently for each such prime, leave it active with probability $`\rho`$. At an inactive prime partition the possible valuations into singletons. At an active prime choose a length $`b_p`$ uniformly from $`2,4,\ldots,2^J`$, then partition the integers into consecutive intervals of $`b_p`$ integers with uniform offset modulo $`b_p`$. Use the restrictions to $`[0,e_p]`$.

Keep an edge provisionally if its endpoints belong to the same interval at every prime. Discard all edges at this anchor if the cost

```math
\sum_{p\mid x,\ p\ {\mathrm{active}}}
\min(e_p,b_p)\log p
```

exceeds $`8\log H+2\rho\log x`$. In any remaining connected component the valuations $`t_p(v)`$ stay in a common interval at each prime. The log of the loss from $`M_{v_0}`$ to the cumulative gcd is exactly

```math
\sum_{p\mid x}
\big(\max_v t_p(v)-t_p(v_0)\big)\log p,
```

which is at most the cost. This proves (1) at this anchor.

## 2. A lower bound for each edge

Fix a triple. At anchor $`x`$ write $`\Delta_p=|t_p(y)-t_p(z)|`$. Since $`\gcd(x,y)=G u_z`$, $`\gcd(x,z)=G u_y`$ and $`u_y,u_z`$ are coprime,

```math
\sum_{p\mid x}\Delta_p\log p=\log(u_y u_z)\le2\log H. \tag{2}
```

For each $`\Delta_p>0`$ require that $`p`$ is active and that $`b_p`$ is the smallest dyadic length at least $`2\Delta_p`$. This length is available since $`\Delta_p\le 2\log H/\log 2`$. It is strictly less than $`4\Delta_p`$. The probability that the two valuations now fall in one interval is $`1-\Delta_p/b_p\ge1/2`$. Thus these requirements, including the offsets, have probability at least

```math
\left(\frac{\rho}{2J}\right)^{\omega(u_y u_z)},
```

where $`\omega`$ counts different prime factors.

On this event the required primes have total cost at most $`8\log H`$ by (2). The remaining primes still have their original independent laws and need no restrictions for the endpoints to agree. Their expected cost is at most $`\rho\sum_{p\mid x} e_p\log p=\rho\log x`$. Hence with conditional probability at least $`1/2`$ the total cost is within the required bound, including the trivial case $`x=1`$. This handles primes for which $`e_p\log p`$ by itself is comparable to $`\log N`$.

## 3. Simultaneous choice

Make the choices independently for every position and anchor value, treating positions as distinct even if labels agree. Retain triples passing all three tests. Each triple survives with probability at least

```math
\frac18\left(\frac{\rho}{2J}\right)^{
\omega(u_yu_z)+\omega(u_xu_z)+\omega(u_xu_y)}
  \ge \exp\!\left(-O\left(
  \frac{\log H\,\log\log\log H}{\log\log H}\right)\right).
```

Indeed an integer at most $`H^2`$ with $`k`$ distinct prime factors is at least $`k!`$, giving $`k=O(\log H/\log\log H)`$. The expectation of the retained weight gives a deterministic choice. Every path in a graph after further splitting or deletion projects into one of the former connected components. This proves the lemma.

The proof works without any height bound if the loss in (1) is kept in terms of the actual anchor $`x`$ instead of replacing it by $`N^{o(1)}`$. It also permits any $`0<\rho\le1`$ in place of the displayed choice, with the same cost formula in §1 and survival probability in §3 before the last inequality.
