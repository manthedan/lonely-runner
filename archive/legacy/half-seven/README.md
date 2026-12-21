# A sharp half-density test at powers of seven

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Results

Use the [finite feasibility question](../bounded-height/README.md#a-finite-question). On a group of order $`7^j`$, $`j\ge1`$, write $`w_b`$ for the probability law of total mass $`b`$ on the multiples of seven and $`1-b`$ on the units, uniform within each part.

**Theorem 1.** If $`E`$ contains more than half the units, $`w_{2/11}`$ is feasible at $`E`$. At exactly half there is a set, even one containing every multiple of seven, at which every feasible law invariant under multiplication by two and three has mass at most $`1/7`$ on the multiples of seven.

The threshold for an improvement over $`1/7`$ is thus sharp. We make no optimality claim for the mass $`2/11`$ in the positive result. This replaces the [earlier threshold of unit density $`11/21`$](../seven-quarter/four.md) by $`1/2`$. Conditioning on a single term of an arithmetic progression supplies the four sums, at the cost of one extra configuration in the finite check.

**Theorem 2.** For every $`m`$ coprime to $`390`$, the theorem on [combining powers of seven with larger primes](../tail-seven/README.md#1-result) holds. Thus for arbitrary $`E_k\subseteq\mathbb Z/m`$ of sizes $`k`$, $`1\le k\le m`$, one can choose laws $`w_k`$ invariant under all units, feasible at the respective $`E_k`$, with $`\sum_k w_k(x)=1`$ at every $`x`$. For each $`\delta>0`$ there is a constant $`b_\delta>0`$ independent of all the data with

```math
\min_k w_k\left\{x:1-\prod_{p\mid(x,m)}(1-1/p)<\delta\right\}
\ \ge\ b_\delta.
```

Together with that theorem, the moduli now include all $`m`$ coprime to $`30`$ with $`143\nmid m`$. The case with both eleven and thirteen present at arbitrary powers, along with arbitrary powers of seven and all larger primes, remains open here.

## 2. Conditioning on the middle term

Write $`a_r`$ for the fraction of class $`r`$ modulo seven belonging to $`E`$, for the six nonzero classes, and $`T=\sum_{r\ne0}a_r>3`$. Choose $`r`$ with

```math
a_r>0,\qquad a_r+a_{2r}<T-2.
```

If all are positive, the mean of the left sum is $`T/3<T-2`$. Otherwise one of the two cycles $`(1,2,4),(3,6,5)`$ under doubling contains both a positive and a zero density. Indeed neither entire cycle can be missing. Take the predecessor of a zero density with positive predecessor density, giving $`a_r+a_{2r}\le1<T-2`$.

Put $`\beta=r/3\bmod7`$. Choose $`h`$ uniformly from class $`\beta`$ and $`t`$ independently uniformly in $`E`$ on class $`r`$. Write $`q=t-3h`$. Each of the four points

```math
q+i h,\qquad i\in\{1,2,4,5\},
```

is uniform on class $`i\beta`$ even given $`t`$, since $`i-3`$ is a unit. The expected number of these four points lying in $`E`$ is

```math
T-a_{3\beta}-a_{6\beta}=T-a_r-a_{2r}>2.
```

Consequently some choice gives $`q+i h\in E`$ for a four-element subset $`I`$ of $`\{1,2,3,4,5\}`$ containing $`3`$. All four sums are units.

Here are the certificates in the notation of [the local transfer](../seven-quarter/README.md#4-local-certificates). Use the center $`q+eh`$ of phase $`e`$ and offsets $`i-e`$ for $`i\in I`$. The weights $`v_0,v_*`$ on class zero and each other class give mass $`v_0/(v_0+6v_*)\ge2/11`$.

| $`I`$ | $`e`$ | $`v_0`$ | $`v_*`$ | Certificate |
|---|---|---|---|---|
| $`1,2,3,4`$ | 2 | 65 | 47 | [A](../seven-quarter/foura.gz) |
| $`2,3,4,5`$ | 3 | 4 | 3 | [B](../seven-quarter/fourb.gz) |
| $`1,2,3,5`$ | 3 | 728686509681 | 500000000000 | [C](../seven-quarter/fourc.gz) |
| $`1,3,4,5`$ | 3 | 1420873889111 | 1000000000000 | [D](fourd.gz) |

The first three are the earlier [four-sum certificates](../seven-quarter/four.md#2-weights-and-checks). For the fourth, at phase $`x/h\bmod 7`$ use the same five sites and retain exactly the offsets $`-2,0,1,2`$ for forcing matched projections. The remaining lists and phases are identical to those at center three in the earlier transfer. The [unchanged verifier](../bounded-height/seven-powers/check.py) checks the integer inequalities. Decrease the mass to $`2/11`$ by mixing with the uniform law from [one unit sum](../bounded-height/seven-powers/README.md#5-choosing-the-weights).

## 3. The endpoint obstruction

Write $`Z,P,R`$ for the inverse images modulo seven of $`\{0\},\{1,2,4\},\{3,5,6\}`$ respectively, and $`G`$ for the full group. Take $`E=Z\cup P`$. Let $`b`$ denote the mass on $`Z`$ and $`u=(1-b)/6`$. Invariance implies equal masses $`u`$ on the six nonzero classes since three generates the units modulo seven.

Consider these three states with their projected sets. In the last row only the differences matter.

| Bin | First input | Second input | Doubles | Differences | Loss |
|---|---|---|---|---|---|
| $`10`$ | $`G`$ | $`Z`$ | $`P`$ | $`R`$ | $`b`$ |
| $`7`$ | $`Z\cup P`$ | $`Z\cup R`$ | $`P`$ | $`P\cup R`$ | $`b`$ |
| $`12`$ | $`Z`$ | $`Z\cup R`$ | | $`\varnothing`$ | $`b-3u`$ |

All the projections follow by reduction modulo seven, excluding a pair when both classes are zero. Lifts fill each recorded class by first fixing the output and then lifting the matched pair, since the inputs and sums are unions of classes. The steps $`10\to7\to12`$ are both reversed, and each child uses the full complements in this order. The transfer inequalities give a lower bound of $`3(b-u)`$ for the last potential by adding the three losses. Its terminal ceiling is zero. Thus $`b\le u`$, or $`b\le1/7`$.

For comparison, the uniform law is feasible here by any unit sum. This proves Theorem 1.

## 4. Combining the primes

Apply [the earlier combination proof](../tail-seven/README.md#2-local-tests) with thirteen omitted and eleven included. We give all the changes.

* Enlarge to the list from seven through any sufficiently large cutoff, omitting thirteen. As there, pulling back and repeating sets and then projecting the laws permits this enlargement.
* Use the three ordinary rates at seven with the last threshold changed from $`10/21`$ to $`1/2`$ by Theorem 1. Keep the ordinary table of [Reflection](../bounded-height/reflection/ordinary.txt) on the other bases, using eleven and omitting thirteen. In particular eleven is its own base and seventeen is the next one.
* Apply the [one-step tag](../tail-seven/README.md#3-the-tag-at-seven) on this same list of other bases using [these rates](tag-rates.txt). At eleven only seven can be the earlier prime. The one-step transition table holds since seven is allowed there. The [tag checker](tag.cpp) differs only in permitting the base eleven. Its coefficient test there uses $`11^3`$, as permitted by [the ordinary coefficient bound](../bounded-height/reflection/tail.md#2-local-integer-tests).
* Use [the new allocation](allocation.txt) in the same format, with the bit positions now starting $`7,11,17,19,\ldots`$ and the same last eligible prime 41. Relative to the demands beginning at eleven in [the original summation](../bounded-height/reflection/check.py), multiply the demand at eleven by $`7/6`$ and all demands at seventeen and above by $`(7/6)(12/13)`$. This accounts for the changed preceding primes in the product of [the price inequality (2)](../tail-seven/README.md#4-assigning-shares-to-the-offers). The demand at seven stays $`1/36`$. The grouped tails still start at 67.

The capacity and delivery checks prove that inequality, so the same telescoping and convex separation arguments give the laws. All rates remain at most $`3/4`$, giving the uniform estimate by [the same avoidance calculation](../tail-seven/README.md#5-uniformity-and-the-limiting-application). This proves Theorem 2. The bounded-height application there also holds with the two sampled primes five and thirteen. Their unassigned event has probability $`(1-4/5)(1-4/13)>0`$.

## 5. Checks

Run with Python 3.9 or later, assertions enabled and a C++17 compiler.

```sh
python3 -IB check_half.py
python3 -IB check_prices.py
```

The [four-sum check](check_half.py) verifies 53,760 monotonicity tests and 86,016 inequalities per certificate, as well as the three obstruction rows. The [allocation check](check_prices.py) verifies 581 tagged thresholds, 480 allocation rows and 3,864 capacity tests. The largest charged share is $`499/500`$. Each group receives more than $`1003/1000`$ of its upward-rounded demand. The [project license](../../../LICENSE) covers code and excludes the written mathematics.
