# Two lower bounds on the remaining weight

[Theorems](README.md) · [Minimization](minimum.md)

## 1. Intervals

Apply Theorem 3 with $`k=1`$. The output laws use singleton marks. Their mean coverage averaged over the mixture is at most $`\int\ell\,d\beta=z`$. Thus some law with the required emptiness has mean at most $`z`$. For any such component of finite mean $`m'`$ restrict to the finite cell $`K`$ and forget the finite labels.

The resulting stationary interval cover satisfies $`m'>1.504`$ by [the endpoint and packing proof](../prime-removal/consequences.md#2-an-endpoint-inequality). We verify that the argument needs no compact length range. The point rate and mean length integral are finite. Hence the expected number of intervals meeting a fixed compact interval is finite, so we have local finiteness of the covering and coverage everywhere almost surely. Moving each point to its left endpoint preserves product factorial pairs including lengths by translation of the two time variables separately. Distinct points have no coinciding endpoints almost surely. The function

```math
B(t)=\int\min(\ell,t)\,d\gamma
```

is continuous from zero to the limiting value $`m'`$. The same endpoint integration as in (14) there, using Tonelli for the length integrals, gives

```math
m'-1\ge B(t)-B(t)^2/2+e_t
  \qquad (B(t)\le1),
```

where $`e_t`$ is the expected excess of the count after shortening on the right by $`t`$, with nonpositive lengths discarded. Thus $`m'\ge1.5`$, allowing a limit at $`B(t)=1`$ if needed. For $`m'\le1.504`$ choose the shortened mean $`53/100`$. The displayed inequality gives $`e_t\le0.00445`$. The [packing input](../prime-removal/consequences.md#3-the-packing-input) gives $`e_t>0.00461`$. Indeed the further shortening to mean $`53/250`$ is available by continuity, and all translated piece counts used there have finite second moments by product pairs and integrability of the original lengths. This proves (1).

For lengths restricted to a compact subset of $`(0,\infty)`$, the infimum equals the one after taking reciprocal speed marks $`2/\ell`$ in [Prime Removal](../prime-removal/README.md#1-result). Indeed restriction to $`K`$ gives the all-prime projections by affine invariance. Conversely a common independent Haar translation of the finite labels followed by [the consistent extension](../prime-peaks/coefficients.md#1-the-finite-coordinates) gives the full affine law with product pairs. The infimum is attained by [the compactness argument](../prime-removal/consequences.md#1-a-minimizing-process) there. We may use all lengths in the allowed compact set as marks. The output of Theorem 3 respects the same length restriction, so $`z\ge m_*`$ almost surely. At a minimum $`w(Y)=m_*-z=0`$, and positivity of lengths and stationarity imply that $`Y`$ is empty almost surely. This proves Theorem 1.

## 2. General sets and multiplicities

In each conditional law of Theorem 3 put

```math
U_C(g)=\min\left(k,\sum_{x\in C}1_{D_x}(g)\right),
  \qquad b=\int\int U_C(g)\,dg\,d\eta(C).
```

Work on a component with finite mean cost in individual marks. Truncating the contribution of a single position at $`k`$ preserves coverage at level $`k`$. Thus $`k\le b\le\int |D_x|\,d\gamma(x)`$. For a time displacement $`t`$ define

```math
d(t)=\frac12\int\int |U_C(g)-U_C(g+(t,0))|\,dg\,d\eta(C).
```

This is continuous by translation continuity in $`L^1`$ and domination. It vanishes at zero and tends to $`b`$ at infinity by approximation with bounded time support. Take $`d(t)=1/2`$.

Let $`N_0,N_t`$ be the total contributions at the two positions. At each center subtract its contribution at the second position from that at the first. Write $`L`$ for the sum of the positive parts and $`R`$ for the sum of the negative parts taken positively. By translation invariance of Haar measure and the product pair law,

```math
\mathbb E L=\mathbb E R=d(t),\qquad
\mathbb E LR=d(t)^2.
```

Indeed a single center cannot supply both signs. Set $`A=N_0-k`$ and $`B=N_t-k`$. These are nonnegative integers and $`A-B=L-R`$. Thus

```math
A\ge L-LR+\min(A,B).
```

If $`R=0`$ this is equality. Otherwise $`L-LR\le0`$. Taking expectations gives $`b-k\ge1/4+\mathbb E\min(A,B)`$. In fact the last expectation is strictly positive. The pair law gives

```math
\mathbb E[AB]=(b-k)^2+
  \int\int U_C(g)U_C(g+(t,0))\,dg\,d\eta(C)\ \ge\ 1/16.
```

The integral is finite since each function is bounded by $`k`$. Thus $`A,B`$ are both positive with positive probability. We have proved $`\int |D_x|\,d\gamma(x)>k+1/4`$ in almost every law. Average over the mixture and use (3) to prove (2).
