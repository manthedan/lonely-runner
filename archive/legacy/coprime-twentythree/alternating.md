# Normal covers at multiples of twenty-three

**AI-assisted preprint for independent review, 16 December 2026.** This is an application of the [eight twenty-thirds theorem](README.md) to the [normal covering problem](https://arxiv.org/pdf/2410.06999#page=2). It uses the general transfer in [Part I](../coprime-seventeen/alternating.md) and the finite graph formula of [Part II](../coprime-seventeen/graphs.md).

## 1. Consequences

For every sufficiently large $`n`$ divisible by twenty-three and prime to $`5610`$,

```math
\gamma(A_n)=\frac{15n+23}{46}.
```

Here $`\gamma`$ counts the smallest number of proper subgroups whose conjugates together cover the group. As in Part I we take intransitive members to be full subset stabilizers and count up to conjugacy. Every minimum cover in this form contains one transitive member. Its omitted sizes are exactly

```math
S=\{x:1\le x<n,\ x\bmod23\in a\{8,\ldots,15\}\}
```

for some nonzero $`a`$ modulo twenty-three. Each such pattern works with any proper subgroup whose conjugates cover the full cycles.

On the other hand, for $`n`$ tending to infinity through integers prime to $`5610`$ and **without** a factor of twenty-three,

```math
\gamma(A_n)\ge (15/46+1/200000000)n-o(n).
```

To measure the cost of changing a pattern, return to the family with $`23\mid n`$. Let $`e`$ be the number of members above the minimum divided by $`n`$. If $`e=o(1)`$, the set $`X`$ of omitted sizes differs from just one pattern $`S`$ by $`o(n)`$ sizes. Call each pair $`\{x,n-x\}`$ in $`X\setminus S`$ an exception. Put

```math
d=\frac{|X\setminus S|}{n},\qquad
c_{23}=\frac{51}{512}\exp(-\gamma_E)
```

with $`\gamma_E`$ Euler's constant. For each fixed $`b\ge1`$, if there are at least $`b`$ exceptions, then

```math
\liminf e\log\log(1/d)\ge c_{23}\kappa_b.
```

The sharp factors $`\kappa_b`$ are computable rational numbers increasing weakly to one, all strictly below one. Each bound is attained as a limit with exactly $`b`$ exceptions. We have

```math
\kappa_1=\frac{21}{23},\qquad
\kappa_2=\frac{135903}{136850}.
```

If the number of exceptions tends to infinity, the sharp factor is one.

**Proof except for the two-exception calculation.** Use $`\ell=23`$, $`k=7`$, $`R=5610`$ in [Part I, Sections 2–4](../coprime-seventeen/alternating.md#2-input-and-counting). The stability input follows from the [main theorem](README.md) with symmetric difference at most eighteen times the density deficit whenever that deficit is at most $`10^{-8}`$. This gives the covering number and minimum patterns. In the absence of twenty-three the same removal argument gives $`|X|/n\le 8/23-10^{-8}+o(1)`$, proving the second bound. For the one-exception construction $`22=2\cdot11`$ has all its prime factors in $`R`$. Also $`R/\varphi(R)=561/128`$, giving the displayed value of $`c_{23}`$. The remainder follows from [Part II, Sections 5–7](../coprime-seventeen/graphs.md#5-which-exceptions-matter).

## 2. Two exceptions

Let $`K_*=135903/136850`$. The next integer after seven prime to $`R`$ is thirteen, and

```math
1-K_*>\max\{2/(13\cdot23),1/(7\cdot23)\}.
```

Thus the [order and divisibility reductions of Part II, Section 8](../coprime-seventeen/graphs.md#8-two-exceptions) apply verbatim, with $`M=161`$. Indeed, in a limiting cost at most $`K_*`$ both orders must be $`23`$ or $`161`$ and they cannot both be $`23`$. In an order-$`161`$ representative $`A_i`$, every prime in $`A_i(161-A_i)`$ must divide $`R`$, since otherwise the limiting cost is at least $`1-1/161`$. Primes below $`23`$ not dividing $`R`$ must divide $`g=n/M`$. Hence in (9) of Part II only the mandatory primes occur in $`J`$.

Enumerate $`0<A_1<A_2<161`$ congruent to the same nonzero residue modulo $`23`$ with $`\gcd(A_1,A_2,161)=1`$, subject to the factorization condition just given for each representative coprime to $`161`$. Simultaneous negation and reordering allow $`A_1+A_2\le161`$. The complete list with costs is

| $`(A_1,A_2)`$ | $`K`$ |
| ---: | ---: |
| $`(1,70)`$ | $`803/805`$ |
| $`(8,77)`$ | $`5284/5313`$ |
| $`(11,80)`$ | $`1241/1242`$ |
| $`(11,126)`$ | $`1028/1035`$ |
| $`(17,40)`$ | $`1167907/1168860`$ |
| $`(17,63)`$ | $`482/483`$ |
| $`(21,136)`$ | $`135903/136850`$ |
| $`(28,51)`$ | $`300011/301070`$ |
| $`(33,56)`$ | $`84607/85008`$ |
| $`(33,125)`$ | $`318491/318780`$ |
| $`(35,81)`$ | $`12371/12420`$ |
| $`(36,105)`$ | $`60041/60375`$ |
| $`(40,63)`$ | $`83177/83490`$ |

The minimum is exactly $`K_*`$. The [realization in Section 6](../coprime-seventeen/graphs.md#6-a-graph-for-each-residue) gives the matching upper bound.

## 3. Replaying the table

Run `python3 -IB penalties.py` in this directory. The [checker](penalties.py) evaluates (9) by partitioning residues $`\xi`$ into classes defining the same graph. Each side has seven vertices. For fixed $`\xi\bmod23`$ there are fourteen possible edges. Since $`s_i\in\{1,7\}`$, the first graph test always passes. For the second, an edge can be absent only if the divisor $`v`$ divides $`H_J`$. In that case absence is equivalent to

```math
\xi+t'\equiv0\bmod v,
```

where $`t'`$ here denotes the offset $`t`$ or $`t-M`$ in that test.

For each maximal prime power $`q\mid H_J`$, tabulate the mask of edges satisfying the congruence modulo $`\gcd(v,q)`$ among the edges eligible for absence. The mask of absent edges is the intersection of the masks for these prime powers. The Chinese remainder theorem gives exact frequencies by multiplying the counts for independent residues and summing over equal intersections. The computation covers 81,512,966 residues in 18,165 classes, giving 1,145 distinct matrices. For each matrix it certifies the minimum by exhibiting a matching and a vertex cover of equal size.

OpenAI Codex and collaborating AI agents developed the arguments under human direction. The proofs and finite arithmetic are offered for independent review.
