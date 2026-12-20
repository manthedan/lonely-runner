# Paths with a bounded ratio at the anchor

[Main results and proof index](README.md)

## 1. Amplification

On every large restriction from [Preparation](preparation.md) and at every fixed scale $`Y=N^\gamma`$ with $`0<\gamma<1/2`$, we claim the [amplification conclusion](../strong-bands/amplification.md#2-statement-of-amplification). On a further subsequence there are $`N^{2-o(1)}`$ distinct starting pairs $`x,y`$ in two fixed roles of the restriction. Each starting pair allows $`Y^{1-o(1)}`$ distinct positive values $`|c|`$ in equations

```math
\begin{gathered}
ax+by+cz=0,\qquad 0<|a|,|b|,|c|\le Y N^{o(1)},\\
|b|,|c|\ge Y N^{-o(1)},\qquad (b,c)\le N^{o(1)}.
\end{gathered} \tag{9}
```

The endpoint $`z`$ here is a neighbor of $`x`$ from the same role as $`y`$. We can require

```math
\frac{(x,y)}{(x,y,z)}\le N^{o(1)}. \tag{10}
```

First find one ordered pair of roles $`x,y`$ and a large restriction such that the load of $`a_y/u_y`$ at $`x,y`$ is below $`H^{-\zeta}`$, $`\zeta=10^{-9}`$, on every record. Indeed [the low load argument](../strong-bands/amplification.md#3-finding-a-coefficient-of-low-load) applies using (6) for the unknown normalized coefficient. If all six loads were at least $`H^{-\zeta}`$ throughout a large portion, at each pair there would be at most $`H^{2\zeta+o(1)}`$ choices for the record given $`u`$. The conditional entropy of the record given the pair is at least $`\mathbb E\log h-o(S)`$ by $`w\le1/h`$ and largeness. Summing contradicts (8).

## 2. Keeping a common modulus

Use the bipartite graph at each fixed $`x`$ joining its other two positions. Write

```math
M_v=x/(x,v),\qquad n_v=v/(x,v)
```

for every moving vertex. Both integers are $`\le N^C`$ by the pair hypothesis on the original edges. We retain a large subfamily with $`M_v/M_*\le N^{o(1)}`$ throughout each component, where $`M_*`$ is the gcd of its $`M_v`$.

Here is the modification of [freezing the valuations](../freeze/paths.md#1-random-partitions-at-one-anchor). Partition the valuations $`\nu_p(M_v)`$ at the primes dividing any $`M_v`$ at the anchor. Use independent activation with probability $`\sigma=1/\log\log H`$, singleton cells at inactive primes and intervals with uniform offsets at active primes. Their lengths $`b_p`$ are chosen independently and uniformly among $`2,4,\ldots,2^J`$ where $`J=\lceil\log_2(4\log H/\log 2)\rceil`$. Require the endpoints on a retained edge to belong to the same cells. In addition require **at each of its vertices** that

```math
\sum_{p\ {\mathrm{active}}}
\min(\nu_p(M_v),b_p)\log p
  \le 8\log H+4\sigma C\log N. \tag{11}
```

The left hand side bounds the loss $`\log(M_v/M_*)`$, since a decrease at any active prime costs at most the smaller of the length and the starting valuation, and the other valuations are fixed.

On an edge between $`v,w`$ let $`\Delta_p=|\nu_p(M_v)-\nu_p(M_w)|`$. Then $`\sum_p\Delta_p\log p=\log(u_vu_w)\le2\log H`$. Where $`\Delta_p>0`$ require activation, the smallest possible length at least $`2\Delta_p`$, and a common interval. These requirements have probability at least

```math
(\sigma/(2J))^{\omega(u_vu_w)}=H^{-o(1)}
```

where $`\omega(n)`$ counts distinct prime factors, using $`\omega(n)!\le n`$. They cost at most $`8\log H`$ in (11). All other primes retain the original laws, with expected cost at most $`\sigma C\log N`$ at each endpoint. By Markov and the union bound, both pass (11) with conditional probability at least $`1/2`$. Take a realization retaining at least the expected weight. These component estimates persist on deletion and splitting vertices into copies.

## 3. Returning to the endpoints

We can now follow [the path construction §§4–5](../strong-bands/amplification.md#4-paths-at-one-anchor). For clarity, the [copy construction](../freeze/recovery.md#2-divisors-and-the-choice-of-local-factors) uses the degree and opposite divisor bounds in (1), the admissible divisor counts of Preparation §2, the low loads and the within-edge gcd bound (5). The prime products on earlier path steps are at most $`N^{2\gamma+o(1)}`$. These are all the divisor estimates required for that construction. Thus with $`F`$ the fixed factors on the copies and $`P,R`$ the signed products of departing and arriving residuals, it gives from each of $`N^{2-o(1)}`$ starting pairs

```math
|P|,|R|=Y N^{o(1)},\qquad (P,R)=N^{o(1)}
```

on paths of total product weight $`\ge N^{-o(1)}`$, with weight at most $`Y^{-1}N^{o(1)}`$ at each prescribed $`R`$.

The calculation with $`M_*`$ at the end of that argument gives

```math
P F_y n_y-R F_z n_z=-a M_*,\qquad
b=P F_y M_y/M_*,\qquad c=-R F_z M_z/M_*.
```

It uses only the component estimate and $`H^{-4}\le n_v/M_v\le H^4`$. Hence (9) holds except possibly $`a=0`$. Also

```math
(x,y)/(x,y,z)=M_z/(M_y,M_z)\le M_z/M_*
```

gives (10). For $`a=0`$, divide $`by+cz=0`$ by $`(x,y,z)`$. Then

```math
|c|/(b,c)\mid n_y\frac{(x,y)}{(x,y,z)}.
```

The factor multiplying $`n_y`$ and the gcd $`(b,c)`$ have only $`N^{o(1)}`$ choices by (9)–(10). This gives $`N^{o(1)}`$ possible $`|c|`$ by the polynomial divisor bound. At each prescribed $`|c|`$ the weight is $`\le Y^{-1}N^{o(1)}`$ since $`R\mid c`$. Discarding $`a=0`$ proves §1.
