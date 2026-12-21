# A sharp threshold with a missing unit class

**AI-assisted computational preprint for independent review, 17 December 2026.**

**Theorem.** On a cyclic group of order a positive power of five, suppose the allowed sums miss a nonzero class modulo five. Above density $`3/5`$ we can put a quarter of the probability on the multiples of five, uniformly on each side of the partition. The strict inequality is necessary for any uniform improvement on a fifth.

The proof combines a finite count with two [seven-point windows](windows/). A polynomial over the field of five elements and a finite calculation on its coefficients force at least one window in all eight exceptional cases. The [averaging result](#averaging) also uses the [matching bound on right steps](../five-ring/).

## Reduction to eight words

We use the [finite question](../README.md) and the [count transfer](../five-counts/). Let $`G`$ be a cyclic group of order a positive power of five. Suppose $`|E|/|G|>3/5`$ and $`E`$ misses a nonzero class modulo five. Write $`t_i`$ for the proportion of class $`i`$ omitted from $`E`$, multiplied by five.

Exactly one class is missing. Scale the labels by a unit so the missing class is four. Write $`t_i=f_i+\phi_i`$, with $`f_i`$ an integer and $`0\le\phi_i<1`$. For brevity write $`f`$ as a four-digit word omitting $`f_4=5`$.

**Claim.** The law uniform separately within $`5G`$ and within its complement, of total mass $`1/4`$ on $`5G`$, is feasible except possibly at the eight floor words

    0030 0031 0040 0130 1030 0111 0121 1111.

The [window lemma and its density test](windows/) give the same conclusion for all eight words. This proves the theorem once we check the claim.

## The finite cases

One may assume $`|G|=25M`$ by lifting to preimages if necessary, as in the count transfer. Use its price units $`(4,3)`$, so a whole multiple-of-five class costs 20 and the total is 80. On the finer grid a count word always lists all **five** digits.

The four omissions at the represented digits have sum less than five. Thus the four-digit floor sum is at most four, giving 70 possibilities. The [checker](check.py) uses three lists of words.

* For a stationary strict bound $`p`$, require $`f_i+1\le p_i`$ at each represented digit. Thus the actual omitted size is strictly below $`p_i`$ there, and the rounded bound is at most $`p_i`$. At the missing digit use the ordinary bound five.
* For a stationary ordinary bound $`p`$, both rounded words must be at most $`p`$.
* For an alternating bound $`p,q`$, the words for offsets $`s,1-s`$ respectively must be at most $`p,q`$, where $`0<s<1/2`$. In the phase of $`p`$ the actual omissions at digits with $`p_i>q_i`$ are strictly below $`p_i`$.

The first list covers every floor word outside the eight above and the two words $`0112,0211`$. For these last two the fractional parts sum to less than one. Hence the rule of [Section 5 of the count proof](../five-counts/#5-coverage-of-the-theorem) applies. Each digit uses its floor on both words, is increased on the first only, or is increased on both. If any digit is increased on both, there is only one such digit and at most one further increase. The two remaining lists cover the resulting word pairs.

## Checking the counts

Run

    python3 -IB check.py

with Python 3 and a C++20 compiler. The options `--only coverage`, `--only strict`, `--only loose` and `--only alternating` permit separate checks. The script uses a temporary copy of [count5.cpp](../five-counts/count5.cpp) with two edits.

1. The stationary strict test excludes the missing digit from the strict improvement.
2. For a represented sum digit with omission bound five the doubled count may use $`(a+b-6)_+`$, where $`a,b`$ are the rounded inputs. This is the fixed-sum bound of [Section 2](../five-counts/#2-two-rounding-rules). Indeed every such digit contains an allowed sum, and the eligible pair of first classes excludes the pair of zeros.

The five-group test of [Section 4](../five-counts/#4-integer-verification) checks nonpositive upper bounds for the path scores at 27 strict stationary words, nine ordinary stationary words and two alternating pairs of words starting in either phase. All the steps of a path at a fixed starting offset use the same chosen bound or pair. Integrating the rounded scores proves the claim by the path criterion.

## Sharpness at three fifths

The endpoint obstruction works at every power of five, even for the more general invariant laws of the finite question. Pull back $`E=\{0,1,4\}`$ from the first digit. If a law puts mass $`\lambda`$ on the multiples of five, each other digit has mass $`v=(1-\lambda)/4`$ since doubling permutes the four nonzero digits in one cycle. In the following path every displayed set is the full preimage of its digits.

| Bin | First input | Second input | Gain |
| --- | --- | --- | --- |
| 6 | All | $`\{0\}`$ | $`\lambda`$ |
| 12 | $`\{0\}`$ | $`\{0,2,3\}`$ | $`2\lambda+2v-1`$ |

In bin 6 the doubles are in digits 2 and 3 and the differences in digits 1 and 4, so the step is allowed. Bin 12 has no eligible pairs. The sum of gains is $`(5\lambda-1)/2`$ and the terminal difference price is zero. Thus $`\lambda\le1/5`$. Taking subsets of this $`E`$ keeps the obstruction. For any density strictly above $`1/5`$ the presence of a unit gives the [uniform law](../five-counts/README.md#6-averaging-across-ranks). Thus throughout $`(1/5,3/5]`$ the largest guaranteed mass is exactly $`1/5`$.

## Averaging

Let $`m=5^j`$ with $`j\ge1`$, choose arbitrary $`E_k\subseteq\mathbb Z/m`$ of size $`k`$ for $`1\le k\le m`$, and put $`x=k/m`$. Let $`r`$ be the fraction of all ranks with no unit in $`E_k`$. Both requirements of the [finite question](../README.md#a-finite-question) hold if

```math
r\le\frac{73489}{371250}.
```

More generally let $`f,g`$ be fractions of **all** ranks which miss a nonzero digit and lie, respectively, in

```math
(78/125,16/25],\qquad (16/25,33/50].
```

It suffices that

```math
\frac{f}{60}+\frac{g}{135}
  \le\frac{1/5-r}{5}+\frac1{206250}. \tag{1}
```

Indeed use the [baseline laws](../five-counts/README.md#6-averaging-across-ranks), uniform when a unit occurs and uniform on units otherwise. Their average mass on the multiples of five is $`(1-r)/5`$. Above $`376/625`$ increase the mass according to this table, with all laws uniform on each of the two parts.

| Range of $`x`$ | Mass | Proof |
| --- | --- | --- |
| $`376/625<x\le16/25`$ | $`1/4`$ | This theorem or [four unit sums](../five-four/) |
| $`16/25<x\le33/50`$ | $`7/27`$ | [Coupled rounding](../five-paired/) |
| $`33/50<x\le18/25`$ | $`4/15`$ | [Matching on right steps](../five-ring/) or [progressions](../five-progressions/) |
| $`18/25<x\le4/5`$ | $`3/11`$ | [Matched steps](../five-matches/) |
| $`4/5<x\le1`$ | $`1/3`$ | [Matched steps](../five-matches/) |

For the first row, if no nonzero digit is missing, the fraction of units present exceeds $`(376/625-1/5)/(4/5)=251/500`$. For any $`x>78/125`$ with all nonzero digits present, the progression tests give $`4/15`$ when digit zero occurs and $`3/11`$ when it does not. We may reduce the latter value to $`4/15`$ by interpolation. The table thus applies with no class assumptions.

The gain over the baseline is a nondecreasing step function. Its right endpoint sum divided by $`m`$ dominates its integral,

```math
\frac{16/25-376/625}{20}
  +\frac1{50}\left(\frac7{27}-\frac15\right)
  +\frac{3}{50}\frac1{15}
  +\frac2{25}\left(\frac3{11}-\frac15\right)
  +\frac15\left(\frac13-\frac15\right)
  =\frac{73489}{1856250}.
```

This covers the shortfall $`r/5`$ in the first assertion. For (1), start with the stronger table giving $`4/15`$ throughout $`(78/125,18/25]`$. Its gain integrates to $`1/25+1/206250`$ as in the [four-sum calculation](../five-four/#averaging). The ranks counted by $`f,g`$ need reductions of $`1/60,1/135`$ respectively. Subtracting these losses proves the assertion. In both cases interpolate with the baseline laws to make the average exactly uniform. Each law gives at least $`2/3`$ to the units, so one can take $`b_\delta=2\delta/3`$.

For $`r=1/5`$ with no information on the other ranks, the first calculation still falls short by $`761/1856250`$. This is a gap in the estimate. It gives no example of an infeasible average. The simultaneous problem at different primes also remains open here.

Run `python3 -IB averaging.py` for the [endpoint and arithmetic checks](averaging.py) using Python 3.10 or later. The two [window verifiers](windows/) and the count verifier above are separate.

OpenAI Codex and collaborating AI agents developed the argument and certificates under human direction. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
