# Powers of five with one missing digit and bounded omissions

**AI-assisted computational preprint for independent review, 17 December 2026.** Use the [finite question](../README.md#a-finite-question) on a cyclic group $`G`$ of order $`5^d`$, $`d\ge1`$. Put $`x=|E|/|G|`$ and let $`t_i`$ be five times the proportion missing from $`E`$ in first digit $`i\bmod5`$. Suppose $`x>78/125`$ and $`E`$ misses some nonzero digit. Multiply by a unit so that digit four is missing. Then $`t_4=5`$ and

```math
\sum_{i=0}^3 t_i<22/5.
```

**Theorem.** Assume $`t_i<3`$ for $`i=1,2,3`$, and exclude the nineteen cases in which the four integer parts of $`t_0,t_1,t_2,t_3`$ sum to four with each at most two. Those cases have a [separate progression argument](../five-tiers/). For a law constant on $`5G`$ and its complement, let $`z,v`$ be the relative point weights in these two classes. The law putting mass $`z/(z+4v)`$ on $`5G`$ is feasible at the following ratios.

| Range | $`z/v`$ |
|---|---|
| $`78/125<x\le16/25`$ | $`10/7`$ |
| $`16/25<x\le4/5`$ | $`13/9`$ |

For the higher range $`16/11`$ works too, except possibly at the floor word $`0101`$. Above $`33/50`$ the [matching bound](../five-ring/) gives $`16/11`$ without the additional condition. We use the uniform law at the level of the **original** problem to reduce the ratio after integration. A unit $`q\in E`$ exists, so the [uniform matching argument](../five-counts/) applies.

## 1. Rounding and omissions

Use the path formulation, groups, and two rounding rules in [five-counts](../five-counts/) and [five-paired](../five-paired/). By lifting to a larger power assume $`|G|=25M`$, where $`M`$ is a power of five. Measure sets in units of $`M`$, so one first class has mass five.

For each row take inputs $`A,B`$. The differences $`D`$ and doubles $`U`$ come from pairs $`a\in A,b\in B`$ whose sum is in $`E`$ and with at least one unit, using $`b-a`$ and $`2a`$ respectively. Replace $`U`$ by $`2A`$ in a pure step. On a left step the child inputs are subsets of $`U^c,D^c`$ respectively, and the order is reversed on a right step. For each generic offset $`0<s<1/2`$ the paired count of mass $`X`$ is

```math
[X]_s=\lfloor X+1-s\rfloor+\lfloor X+s\rfloor.
```

The summands are the larger and smaller components. The paired count integrates to $`X`$, and a complement has paired count $`10-[X]_s`$. With $`w_0=z,w_i=v`$ otherwise, use gain

```math
L=\sum_i w_i([A_i]_s+[B_i]_s-10).
```

A paired path has score the sum of its gains less the weighted paired count of the final $`D`$. It suffices to prove nonpositive score at every generic offset at a fixed price ratio and then integrate.

Write $`t_i=f_i+\phi_i`$ with $`f_i`$ integral, $`0\le\phi_i<1`$. A four-digit floor word lists $`f_0,\ldots,f_3`$. The omission bounds used in the paired proof are five-digit words. Let $`\kappa(s)`$ be the largest number at most $`s`$ admitting an expansion in even digits in base five. Set $`u=\kappa(s)`$ and $`v'=\kappa(1-s)`$. The words

```math
P_i=f_i+\mathbf1_{\phi_i\ge u},\qquad
Q_i=f_i+\mathbf1_{\phi_i\ge v'}
```

are valid upper bounds on omissions for the two components. They may be increased.

Let $`a`$ be the number of digits increased once, meaning $`P_i>Q_i=f_i`$, and $`b`$ the number increased twice, meaning $`P_i=Q_i>f_i`$. We have

```math
\sum_{i<4} f_i+\min\{b,(a+b)/2,(a+3b)/5\}\le
  \sum_{i<4} f_i+au+bv'\le\sum_{i<4} t_i<22/5. \tag{1}
```

Indeed $`0\le u\le1/2`$, $`2u+v'\ge1`$ and $`u+3v'\ge2`$. For a gap of the even-digit set below $`1/2`$, the endpoints are $`c/5^j,(c+1)/5^j`$ with $`c\ge1`$ and $`2c+3\le5^j`$. In the gap, $`u`$ is the left endpoint and $`1-v'`$ the right endpoint, which proves both inequalities. Outside gaps $`u=s,v'=1-s`$. Minimizing the linear function gives (1).

## 2. Local bounds for paired counts

We will use special upper words $`p_i=q_i+1`$ for $`i<4`$, with $`p_4=q_4=5`$. Each $`q_i`$ for $`i<4`$ is at most two. The following hypotheses suffice at the given offset:

```math
t_i<q_i+\theta\quad(i<4),\qquad
\theta=\begin{cases}3/5,&s<2/5,\\1/2,&2/5<s<1/2.\end{cases} \tag{2}
```

They imply $`P\le p,Q\le q`$, since $`v'\ge\theta`$.

For a pair of first classes with at least one unit, fix their sum digit $`i`$. Write $`x,y`$ for the two input counts. Take the paired projection bounds from both ordinary rules as in [five-paired, Section 3](../five-paired/). First strengthen the difference bound by also using it with $`x,y`$ exchanged. Interchanging the two classes and negating the resulting difference preserves the number of distinct differences.

For the doubles, suppose $`i<4`$, $`x=2r`$, $`y=2l+1`$, $`l\le q_i`$. Then

```math
[U]_s\ge2(r+l-q_i)-1 \tag{3}
```

in the output class. Indeed the inputs have mass greater than $`r-s,l+s`$ respectively. If (3) failed then the contributing first coordinates would have mass less than $`r+l-q_i-1+s`$. Thus a set of first coordinates of mass greater than $`q_i-l+1-2s`$ forms only omitted sums with every second coordinate.

Apply Kneser's sumset theorem inside the classes, identified by translation with a cyclic group of order $`5M`$. The stabilizer is proper since the sumset has mass at most $`t_i<5`$. Its order is $`M/n`$ for a power of five $`n\ge1`$. Counting the occupied stabilizer cosets gives

```math
nt_i\ge nq_i+\lfloor n(1-2s)\rfloor+\lfloor ns\rfloor+1
  =nq_i+n-\lfloor ns+1/2\rfloor.
```

For $`s<2/5`$, the last floor is zero at $`n=1`$ and at most $`2n/5`$ at every larger power. For $`s<1/2`$ it is at most $`(n-1)/2`$ since $`n`$ is odd. In either case this contradicts (2).

## 3. Coverage of the floor words

The [finite enumeration](check.py) lists all 55 possible floor words and sets aside the nineteen covered by the separate progression argument. These exceptions can occur only at $`x\le16/25`$ since the omissions in the represented digits sum to at least four. For $`f=0101`$ use a strict stationary count verification on $`12125`$ at $`13/9`$.

There are 2,116 cases left by (1), each specifying a floor word and which digits receive one or two increments. We use the following tests.

**Ordinary tests at $`16/11`$.** Reuse the ordinary stationary and alternating tests of [five-ring](../five-ring/) at their original ratio, including rotations. For the new jobs use the [count verifier](../five-counts/) with five groups. The new stationary test on $`03025`$ is ordinary. In the strict stationary tests, the strict improvement of that verifier applies at every positive upper digit except four. The checker requires $`f_i`$ below the upper digit wherever it does this. In alternating tests use strict improvement in the first phase where its upper digit exceeds the second's. In addition one may apply it in either phase whenever the current upper digit equals three at one of the positions $`1,2,3`$, by the hypotheses of the theorem.

As in [five-quarter](../five-quarter/), the omitted-size bound five in a represented position permits a double bound $`(a+b-6)_+`$ for component counts $`a,b`$. Indeed take one allowed sum there. The mass of the matched first coordinates exceeds $`a+b-7`$ plus the two rounding thresholds. Rounding by the first threshold gives at least $`a+b-6`$.

**Additional use of paired tests at $`16/11`$.** Suppose $`\sum_{i<4}f_i=3`$, $`b=1`$, $`a\ge2`$ and $`Q`$ is $`00225`$ or $`02025`$. Then $`2u+v'<7/5`$, hence $`s<2/5`$. To see this, when $`s>2/5`$ put $`r=5s-2`$. Removing the initial digit two from $`s`$ and $`1-s`$ gives

```math
2u+v'=(6+2\kappa(r)+\kappa(1-r))/5\ge7/5.
```

For any digit increased once, the other increments cost at least $`u+v'\ge4/5`$. Its fractional omission is therefore below $`3/5`$. Untouched digits have fractional omission below $`u`$, and at the twice-increased digit the actual omission is below $`Q_i`$. So (2) holds with $`q=Q`$.

**The last floor word $`0021`$.** Only two increment patterns survive. In both, one may use strict stationary $`00325`$ at $`10/7`$, since its positive represented digits strictly bound the actual omissions and it bounds $`P`$. At density $`x\le16/25`$ use this ratio throughout the floor word. The strict stationary check on $`11325`$ at $`1/1`$ works for every offset of this floor word, in both starting phases. Where a test above supplied $`16/11`$, apply both proofs to the same actual path at that offset. After summing the starting phases, each controls the paired score using the actual paired counts and actual final differences. The score is linear in the prices. With unit price one, take coefficients $`33/35`$ on $`16/11`$ and $`2/35`$ on $`1`$, obtaining $`10/7`$. This gives a single price ratio to integrate.

Above density $`16/25`$ the fractional omissions total less than one, leaving just the pattern with $`b=1,Q=00225`$. Every position other than the twice-increased one has fractional omission below $`1/2`$ because the increase there costs at least $`1/2`$. Thus (2) holds with $`q=Q`$. This gives $`16/11`$ at every offset.

## 4. Paired verification

Run the [checker](check.py) with Python 3.10 or later and a C++20 compiler.

    python3 -IB check.py

The option `--only cover` checks the enumeration, `--only ordinary` replays the new single-component jobs, and `--only 0022` or `--only 0202` selects one paired calculation. Compilation and tables use a temporary directory. All comparisons use integer arithmetic. Leave assertions enabled.

The [base tables](single.hpp) and [paired verifier](balanced.cpp) use the same induction as in [five-ring, Section 6](../five-ring/). Use both starting phases in each of the alternating and opposite component calculations, with strict improvement on the larger difference word in the represented positions. For each group, take the smaller of the two sums of component prices. This gives a nonpositive candidate upper bound on the score of a fresh path under the given cap. We justify it simultaneously with the obligations below. Rows where the minimizing table has no recorded exception follow from its last pass and induction on path length. For all other rows test the transitions explicitly using the paired [projection bounds](projections.py) of Section 2.

An obligation is a cap $`C`$ on the ten paired counts, a group and a positive demand $`n`$. It asserts score at most $`-n`$ for every path from a first row under the cap in the given group. A row $`X`$ under this cap requires $`r=n+L(X)`$ from each continuation and from the terminal difference price whenever stopping is permitted. A continuation with positive $`r`$ uses the next cap from the projections. Keep a new obligation there only if the fresh bound does not suffice. These appeals involve shorter paths. When checking obligations one may use the fresh bound at the same length. This proves the two assertions together by induction on length.

Within a group, an obligation of demand $`n`$ at $`C`$ follows from one of demand $`m`$ at $`F`$ whenever

```math
m\ge n+\sum_k w_k(C_k-F_k)_+,
```

where the sum runs over both input words. Indeed, restrict the first row to its coordinatewise minimum with $`F`$, lifting to a larger power if necessary to attain the desired counts. The group is preserved, all later rows remain compatible, and a terminal difference price cannot increase. The reduction in gain is bounded by the sum displayed. This is the [restriction argument](../five-paired/) applied at the same length.

The verifier keeps the largest demand at identical caps and searches a tree for earlier retained obligations satisfying the displayed comparison. Before scanning each retained box it checks slabs obtained by decreasing just one of its cap coordinates. When an earlier obligation covers the slab, the remaining scan may impose the complementary lower bound in that coordinate. The scan descends from the cap, pruning when $`r\le0`$ or the fresh bound suffices, since these conditions persist under further decreases. Closing the queue thus proves the paired bounds.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The finite checks use exact arithmetic. The mathematical reductions have no formal verification. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
