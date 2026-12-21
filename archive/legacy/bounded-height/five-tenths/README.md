# The sharp mass above seven tenths at powers of five

**AI-assisted computational preprint for independent review, 17 December 2026.** Use the fourteen-bin [finite question](../README.md) on $`G=\mathbb Z/5^j`$, $`j\ge1`$. Put $`x=|E|/|G|`$.

**Theorem.** If $`x>7/10`$, the law uniform within $`5G`$ and within its complement, with total mass $`3/11`$ on $`5G`$, is feasible. This is the largest guaranteed mass for $`7/10<x\le4/5`$, by the four-digit path in the [upper bounds on all powers of five](../five-matches/). In fact the path there uses full first classes as each input and works for all $`j`$. One can take any $`E`$ of the required size inside the four first classes $`0,1,2,3`$ or their common multiple by any unit.

When all four nonzero digits occur, the proportion of units present exceeds $`(5\cdot7/10-1)/4=5/8`$, so the [unit progression theorem](../five-progressions/unit-history.md) applies. We prove the missing-digit case.

## Ten profiles

Take $`|G|=25M`$ with $`25\mid M`$ by pulling back to a larger order as in the [paired-count proof](../five-paired/). The input laws lift under this operation, and any path violating the bound before lifting would still violate it afterwards. A first class has size five in units of $`M`$. Let $`t_i=f_i+\phi_i`$ be its omitted size, with $`f_i`$ integral and $`0\le\phi_i<1`$.

After multiplication by a unit, digit 4 is absent. Then $`t_4=5`$ and the other four $`t_i`$ sum to less than $`5/2`$. If $`\sum_i f_i\le6`$, the stationary tests of the [count transfer](../five-counts/) already give mass $`3/11`$. Otherwise $`\sum_i f_i=7`$ and $`\sum_i\phi_i<1/2`$. In the two complementary phases of that proof, the larger and smaller counts therefore admit the following respective upper bounds on their omission words

```math
P_i=\min(5,f_i+1),\qquad Q_i=f_i.
```

Indeed, for $`0<s<1/2`$, the complementary threshold $`\kappa(1-s)`$ of the count transfer is at least $`1/2=0.222\ldots{}_5`$, so $`\phi_i<1/2`$ suffices for the smaller bound.

There are ten ways to distribute the two remaining integral omissions. The following table gives the tests up to multiplication of all indices by a common unit. The price of one count in class zero is three, and in the other classes it is two.

| Test | Omission words |
|---|---|
| Existing stationary | 11225, 31115, 21125, 21152, 21251 |
| Alternating | 11252/00151, 11522/00511 |
| Paired | 15113/05002, 11513/00502, 11153/00052 |

The [coverage check](coverage.py) verifies these inclusions. The alternating tests use the five groups and mode a of the count transfer. For the last three profiles, digit four after rotation has $`Q_4=2`$, and each other represented digit has $`Q_i=0`$.

## A half-unit bound for omissions

Use the [paired-count argument](../five-paired/) of Sections 1, 3, 4 and 7 there. No compensating marks are used. The paired count for $`X`$ in units of $`M`$ is

```math
\lfloor X+s\rfloor+\lfloor X+1-s\rfloor,\qquad 0<s<1/2.
```

It integrates to $`X`$ on that interval. All ordinary one-row bounds and the scalar two-row bounds apply. In the two-row argument on digit four one may use the weaker omission bound $`4M-1`$ because $`t_4<5/2`$.

Here is the improvement. For the single-row digit calculation in every represented class use

```math
H_0=Q_i M+(M-1)/2.
```

For the two-row calculation in digit four use $`H_0=2M+(M-1)/2`$. These are valid integer upper bounds on the number of missing sums because $`t_i<Q_i+1/2`$. In particular their low base-five digits are all two and the remaining digit is $`Q_i`$.

Explicitly, the monic calculation of Section 4 propagates polynomial coefficients over $`\mathbb F_5`$ and the two carries for the grid capacities. Its sum-line factor at each low digit becomes $`(1+T)^2`$ and the second capacity carry subtracts two for that digit. At the top digit use $`(1+T)^{Q_i}`$ and subtract $`Q_i`$ instead. All other terms, including the borrow test for $`\lfloor Ms\rfloor\le(M-1)/2`$, are unchanged. The [finite calculation](half.py) takes the worst required second capacity over all reachable final states. It appends the highest two low digits explicitly since $`25\mid M`$, with their value at most twelve. It gives uniform lower bounds at all generic offsets. Take the maximum of each with the corresponding ordinary bounds.

Use these strengthened tables in the paired tests of Section 7 with no surcharges, using the same weights throughout both component tables and the dominance test. Every paired score is then nonpositive. Integration proves the theorem.

## Integer verification

Run the [checker](check.py) with Python 3.10 or later and a C++20 compiler supporting `__int128` and `__builtin_popcount`, such as GCC.

    python3 -IB check.py

It verifies coverage, replays the two alternating tables, computes the new projection bounds, and reuses the paired verifier with the stated weights. The three paired profiles can be replayed separately using the option --case followed by the first word of the pair. The existing stationary tables are covered by the count transfer.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The finite checks use exact arithmetic. The mathematical reductions have no formal verification. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
