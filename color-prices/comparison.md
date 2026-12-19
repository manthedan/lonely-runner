# Comparing the test and extracting a plane

[Main results and proof index](README.md)

## 1. Necessity of the obstruction

Use the [endpoint counts](endpoints.md) with the same assumption that (8) is impossible on any subsequence. Choose a rectangle containing the mean parameters $`b,q`$ and use its test from [the certificate](prices.md#1-the-test-and-the-prices). Use $`\beta=\min(\beta_N,q^2/8)`$ in the price. By (13),

```math
0\le\beta_N-\beta\le s^2/(2J)+o(1).
```

All coefficient assertions have been checked on every rectangle, so the following error bounds apply even if the chosen rectangle varies.

Groups 1, 3 and 4 give at most their prices plus $`10^4\epsilon_0+o(1)`$ in expectation by (7), (12) and the sign restrictions. For group 2 use (13) and (14), recalling the positive coefficient allowed on $`C`$, all coefficients of modulus at most seven and $`m_3\le2`$. With $`p=\limsup p_N\le10^{-16}`$ this gives

```math
\limsup\mathbb E Q\le
  -10^{-4}+10^4\epsilon_0+
  7\big(5s^2/(2J)+(J+1)p+s\epsilon_0\big)<-9\cdot10^{-5}.
```

But (3) and the bound on its exceptional set give

```math
\liminf\mathbb E Q\ge-42p-28\sqrt p>-10^{-6},
```

using Cauchy–Schwarz and $`\mathbb E U^2\le2+o(1)`$ from (7). This contradiction proves that on every subsequence there is a further subsequence with the obstruction (8).

For clarity, one can use a common positive lower constant on the weight as a fraction of $`N^2`$, with the exponent errors tending to zero along the whole sequence. Indeed in the only use of (8), [the nonzero levels in case 2](levels.md#3-congruences-in-displaced-intervals), the height and individual weight losses have explicit common subpower bounds, using $`R`$ at most a constant times $`1+N\tau\max V`$. We detail this uniformity next.

Put

```math
L_N=(1+N\tau\max V)\log N=N^{o(1)}.
```

Maximize the total weight in (8) with $`w\le L_N/N`$ and $`N/L_N\le M\le N L_N`$, keeping the three pair bounds. The maximum exists by finiteness of the choices and compactness of the weight region. If the maximum divided by $`N^2`$ tends to zero on a subsequence, all preceding estimates hold on that subsequence. In fact case 2 there uses intervals inside $`[-R/N,R/N]`$ with the bound just stated. For fixed majorant tolerance, a nonzero level has $`N/(3R)\le M\le C_\delta N`$. The scaled individual weight is at most a fixed constant times $`(1+MR/N)/M=O_\delta(R/N)`$, including any fixed truncation parameters. Thus the same maximum bounds those nonzero levels for all sufficiently large $`N`$ after normalizing the pair caps. The contradiction above proves the uniform weight assertion. At least one fixed role at each $`N`$ can be required to be fast at the cost of a factor three. Its labels number $`\gg N`$, since each label carries at most $`N`$ weight.

## 2. Extraction of a plane

Use [the weighted inverse theorem](../critical-triples/inverse.md#1-statement), case 1, on the weights of §1 restricted to the chosen role. The three labels are polynomially bounded and each pair height has exponent $`\mu`$, as does their reduced triple height. The pair lower bound and the strict height gap above exponent two hold with fixed margins. Thus we get triples of weight $`\gg N^2`$ in a single rational plane. Their fast labels number $`\gg N`$ by the same weight bound.

We spell out why this use of the inverse theorem works along the whole sequence. In [its covering by boxes](../critical-triples/inverse.md#3-covering-the-triples-by-subpower-many-sets), take the fixed exponent gap smaller than $`\mu-2`$. The box decomposition with at most $`N^{o(1)}`$ boxes, uniform subpower allowances and $`o(N^2)`$ missing weight uses the uniform [dense relation theorem](../dense-planes/README.md#1-statement) at every fixed tolerance, followed by a single diagonal choice. In each assigned box at most one of the three rows can be on the axis. Choose two shifted roles carrying at least a third of this weight, allowing the choice to vary. In [the final overlap argument](../critical-triples/overlap.md#3-using-the-pair-weight-bound) we remove $`o(N)`$ labels in the two roles and then cut the low degrees in the second at $`cN`$. One may use $`c`$ a fixed small fraction of the uniform weight lower constant. A star on the first side then meets $`\gg N`$ surviving labels on the second. Their incident weight is $`\gg N^2`$, and all its triples transfer to the same box by at most two overlapping changes of basis. The uniform subpower bounds and fixed height gap therefore hold along the given sequence. This proves the [theorem](README.md#1-statement).
