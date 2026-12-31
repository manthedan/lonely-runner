# A sharp limit to sharing one runner among many missing orders

Further draft after [A](blueprint.md). The calculation uses [E2](../interval/blueprint.md) for prime estimates. The only prime asymptotics needed here are the bounded-error reciprocal sum and upper and lower Chebyshev bounds. This version does not require the integral approximation of A9–10.

**D1.** Keep A1, the missing orders $`E_\epsilon`$ of A3, and fixed $`0<\epsilon<1,\ 0<\delta\le1`$. Let $`k=|E_\epsilon|\ge\delta m`$. Then

```math
p_N(V)\gg_{\epsilon,\delta}
  \frac{m^2\log(N/m)}{N^2}(\log\log N)^{-1/k}. \tag{6}
```

The dependence on k in the exponent is sharp on genuine races, including sequences with $`m\to\infty`$. The scale at which the extra factor can disappear is $`m\asymp\log\log\log N`$. More precisely, for $`m\gg\log\log\log N`$ with a fixed positive lower constant, the counting version of A3 holds. Below this scale even $`k=m`$ can coexist with $`p_N(V)=o(B_N)`$. A constant fraction of missing orders gives strict clearance at all growth rates under this prefix hypothesis.

**D2. The available arithmetic budget.** Write $`H=\log\log\log N`$. For the whole interval of m orders,

```math
\sum_{N-m\le s<N}\log(s/\varphi(s))\le H+O(m).
```

Indeed a prime through $`\log N`$ divides at most $`m/p+1`$ orders. Sum with weights $`-\log(1-1/p)=1/p+O(1/p^2)`$. The rounded part costs at most $`H+O(1)`$, with leading coefficient one. For larger primes, each s has at most $`\log N/\log\log N`$ such factors, so their total charge is $`O(m)`$. Consequently for any set of j orders the product of their $`\varphi(s)/s`$ is at least $`\exp(-H-O(m))`$. For $`m\gg H`$, applying arithmetic-geometric mean to any fixed positive fraction of the orders, using distinct positive $`D=N-s`$ with product at least $`j!`$, proves the strengthened A3 count criterion and (6) by A11. Concretely, if (6) failed along $`m\ge H`$, the extra factor is at most one, so a subsequence would satisfy $`p_N=o(B_N)`$, contradicting A11 and this product estimate.

**D3. Smaller m.** Suppose $`m<H`$. On each exceptional s keep $`N^{\epsilon/4}\le u\le N^{\epsilon/2}`$, $`v=s-u`$, $`(u,s)=1`$, and the part of the negative wing $`z=-yD/(Nu)`$, $`1/2\le y\le1`$. These cells satisfy A5. Since $`u/(Dy)\le2N^{\epsilon/2}<(N/m)^\epsilon`$, no assigned integral multiplier can contribute the zero residual of A8. If $`n_s`$ rows were assigned in A7, the avoidance probability for the remaining central contacts is at least $`2^{-n_s}`$ by selecting at most one prime divisor per row, as in A11. The reciprocal sum over u in this range is at least $`c_\epsilon R\varphi(s)/s`$ uniformly. Apply A9's partial summation with error $`O(\tau(s)N^{-\epsilon/4})`$ and use $`s/\varphi(s)\ll\log\log N`$. Thus A6–7 give

```math
p_N(V)\ \ge\ \frac{c'_\epsilon R}{N^2}
\sum_{s\in E_\epsilon}D\,2^{-n_s}\frac{\varphi(s)}s
  -43m^2/N^2.
```

Arithmetic-geometric mean, $`\sum n_s\le m`$ and D2 bound the sum below by $`k(k!)^{1/k}\exp((-H-O(m))/k)\gg_\delta m^2 e^{-H/k}`$. Since $`R e^{-H/k}\ge R/\log\log N\to\infty`$ here, the error is negligible.

**D4. Attainment.** Fix m and any $`1\le k\le m`$, or let them vary with $`k\ge\delta m`$. Choose $`Y\ge\max(10,m^2)`$ tending to infinity, as large as desired, and $`P=\prod_{p\le Y}p`$. Divide primes $`m<p\le Y`$ into k batches with log charges $`-\log(1-1/p)`$ equal up to $`\log2`$, always adding to the lightest. Choose $`N\in[P,2P)`$ with $`N\equiv D\bmod p`$ in batch $`D=1,\ldots,k`$, and zero at primes through m. By Chebyshev $`\log N\asymp Y`$, so $`H=\log\log Y+o(1)`$. Every batch has charge at least $`H/k-O_\delta(1)`$, by subtracting the charges through m before dividing. It follows that $`\varphi(N-D)/(N-D)\ll_\delta e^{-H/k}`$ for $`1\le D\le k`$.

Use $`Q=2`$, the prescribed even prefix and the even labels $`2(N-D)`$ for $`k<D\le m`$. Complete with the k odd speeds $`1,3,\ldots,2k-1`$. This primitive list has exactly $`N-1`$ labels. The exceptional orders are exactly $`N-1,\ldots,N-k`$, for every $`\epsilon`$ in D1. All other cells are killed already by their order s since $`u,v\ge m`$ implies $`|z|\le1/N`$. The cells with a smaller denominator cost $`O(m^2/N^2)`$ by A5. For any s the whole length at that order is at most

```math
\frac{2D}{Ns}\sum_{u\le N,\ (u,s)=1}\frac1u
  \le \frac{2D}{Ns}\prod_{p\le N,\ p\nmid s}(1-1/p)^{-1}
  \ll \frac{D\log N}{N^2}\frac{\varphi(s)}s.
```

Here $`R\sim\log N`$. Summing proves the matching upper bound. Taking $`\log\log Y`$ much larger than m exhibits the breakdown of unweighted counting. For example $`Y=\lceil\exp(\exp(m^2))\rceil`$ suffices as m grows. Every such list succeeds strictly at $`t=(1+1/(N-1))/2`$ for all sufficiently large N. The even indices are at most $`N-2`$, and the odd speeds have distance at least $`1/2-(2k-1)/(2(N-1))`$. These are counterexamples to an overstrong length bound, never to ordinary loneliness.
