# The remaining triples

[Statement](README.md#1-statement) · [Comparisons](reference.md)

## 1. A union of rectangles

Begin on the reference rectangle with a fixed excess $`\eta_1>0`$. Remove the three [rectangles of large denominators](branches.md) in any order, each time taking only what remains. Their union has the upper bound (4) by subdividing into finitely many rectangles. Each label left thus has the stated bound on the part of $`B_v`$ off $`\mathcal F`$.

Continue removing the rectangles in [the two comparisons](reference.md#3-two-comparisons) as follows, always allowing any of the three orientations. At each fixed stage take the supremum of limiting score masses that such sequences of rectangles can capture **in the remaining region**, passing to any further subsequence. Allow any fixed positive exponent in the first comparison and any sequence satisfying the vanishing probability condition in the second. If the supremum is positive, take a subsequence and remove the intersection with a rectangle sequence attaining at least half the supremum in the limit. If zero do nothing. Each removed intersection splits into finitely many subrectangles at each fixed stage, from the individual label membership decisions. By (4), at each fixed stage the lower limit of the excess on the remainder is at least $`\eta_1`$. The suprema tend to zero, because all earlier limits hold along the later subsequences and the removed masses are summable.

As in [the rectangle removal argument](../critical-triples/reduction.md#3-removing-all-rectangles-of-the-two-kinds), choose one sufficiently late index on each successive subsequence, in increasing order, so that the remaining excess is at least $`\eta_1/2`$ and the number of disjoint rectangles in the remainder $`\mathcal U`$ is $`N^{o(1)}`$. Every further subsequence now has

```math
\mu(\mathcal U\cap A)=o(1) \tag{12}
```

for any sequence of rectangles $`A`$ of the two comparison types. Indeed a positive upper limit would be bounded by every earlier supremum, since the later regions lie inside all the earlier remainders.

## 2. The size and gcd restrictions

For any fixed $`\delta>0`$, the triples in $`\mathcal U`$ with largest label more than $`N^\delta`$ times the second largest have score $`o(1)`$. Otherwise one of boundedly many first-type rectangles would contradict (12). Use thresholds $`B=v_0 N^{j\delta/3}`$ with $`|j|\le 3C/\delta+2`$, choosing the first threshold at least the second largest label, and outside test $`x>N^{\delta/3}B`$.

By the [random level lemma](levels.md) and (12), the part of any $`u_i`$ on $`\mathcal F`$ exceeds $`N^\delta`$ only at score cost $`o(1)`$. Off $`\mathcal F`$, drop triples with any shared valuation change as in [the branch argument](branches.md#1-eligible-centers). The remaining part there of $`u_i`$ equals $`b_{x_i}`$ since at most one valuation changes. It is subpower by §1.

Take $`\delta`$ tending to zero sufficiently slowly and omit these triples, keeping the full product charge. This proves property 2 since for each $`i`$

```math
\frac{D_0}{H(x_j,x_k)}=u_i\,\frac{\max_l x_l}{\max(x_j,x_k)}.
```

## 3. Few possible divisors

Apply [the common divisor argument](../relative-primes/transfer.md) on the reference rectangle to the $`A_v`$ and separately the $`B_v`$, counting multiplicities. More explicitly, let $`T=N^{o(1)}`$ bound the divisor counts through $`N^C`$. If $`n_d`$ entries are divisible by $`d`$, then $`\sum_d n_d\le 3NT`$. Those $`d`$ with $`n_d<N/(T\log N)`$ have $`\sum n_d^2=o(N^2)`$, and only $`N^{o(1)}`$ others occur. By the pair bound we can omit $`o(1)`$ score to put the three pair gcds of the numerators and the three pair gcds of the denominators in sets of subpower size.

Prime exponents give

```math
\begin{aligned}
  B_x&\mid \operatorname{lcm}\big((B_x,B_y),(B_x,B_z)\big)\,u_x,\\
  (x,y)&=v_0\,\frac{(A_x,A_y)}{\operatorname{lcm}(B_x,B_y)},
\end{aligned}
```

where $`u_x=(y,z)/(x,y,z)`$. In the first line the excess exponent needed at a prime is at most $`(\min(f_p(y),f_p(z))-f_p(x))_+`$. Thus $`B_x`$ has subpower many choices, since $`u_x=N^{o(1)}`$ and the possible right sides are polynomial. This applies in each orientation. The second line now proves property 3. With $`\mu'`$ the final restriction, (2) holds with $`\eta'=\eta_1/4`$ eventually. This proves Theorem 1.
