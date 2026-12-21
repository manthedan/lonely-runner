# Raw hits after removing one center

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

A hit at an integer speed $`v`$ at time $`t`$ is an integer $`n`$ with $`|v t-n|\le r_v`$. Its center is $`n/v`$. We allow any positive radii and at most $`N`$ distinct positive integer speeds with no height bound. Use a real lift of uniform time modulo one. Let $`T`$ be the number of hits left after removing the hits at a single most populated center.

**Raw count.** If $`\mu=2\sum_v r_v>0`$ and $`K\ge\max(2,1024\mu)`$, then for every $`\epsilon>0`$,

```math
\Pr(T\ge K)\ll_\epsilon N^\epsilon\mu^2
(1+\log^+(1/\mu))K^{-3+\epsilon}.
```

The estimate counts multiplicity at every remaining center. [Theorem 1](tail.md#1-statement) uses the normalized displacement of an ordered pair of hits under prime dilation and an unrestricted-height variance bound. See also the [distinct-center estimate](../ratio-root/unequal.md), which counts each center just once.

[Theorem 2](tail.md#4-a-large-target-set-at-saturation) gives a consequence for near equality up to subpower losses. When all radii are increased by a factor of order $`K/\mu`$, a large target set must have unusually many hits near the original level $`K`$. Several lists may be kept simultaneously high. In polynomial height one can find the target times among the prime multiples of the original times when the primes have positive exponent.

**Fourier application.** For multiplier length $`H`$ and speeds comparable to $`N H`$, with $`N=H^{\nu+o(1)}`$ and $`\nu>2`$, a smooth Fourier sum after rational subtraction has absolute cubic integral at most $`H^{1+o(1)}/N`$. This requires no arithmetic separation. If simultaneous upper levels of size $`A`$ growing by a fixed power account for a contribution of this order, [Theorems 3 and 4](fourier.md) give large positive kernel sums at length $`H^{1+o(1)}/A`$ on a set of measure at least $`H^{1-o(1)}/(N A)`$. Independent speed and multiplier scales are allowed in those statements.

These results do not establish a power saving for the cubic integral or the desired single-grid reduction.

## 1. Finite checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks 644 signed displacement contributions exactly, including equal labels, 224,200 projected pairs with full preimage counts and cut-level period identities, and 30,714 ordered witnesses on 1,920 simultaneous events for three lists. It does not verify the asymptotic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
