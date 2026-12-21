# Sweeping the nonzero levels

[Main results and proof index](README.md)

Use the assumptions on $`G`$ from [the theorem](README.md#1-a-positive-miss-probability), allowing any fixed finite $`\mu>2`$. In particular the speeds used here are in normalized units after any common division.

## 1. A uniform choice of displacement

For each label $`v\in G`$ allow a fixed bounded number of real offsets

```math
d_{v,i}=O(N^{-1+o(1)})
```

uniformly. They may vary with $`N`$. Write $`r`$ for a multiplier between one and two. In each of three roles allow a bounded number of disjoint interval tests at each label, each interval contained in a window

```math
-r d_{v,i}+[-K/N,K/N] \tag{1}
```

for a fixed $`K>0`$, with the index $`i`$ of any allowed offset. Test the errors $`vt-n_v`$ using integer numerators on a common time lift. The tests may depend on $`r`$.

Give each ordered distinct triple a measurable periodic score $`0\le S\le1`$ supported on the three hits. At every time, after fixing any two of the three labels, require the sum of scores over the remaining label to be bounded by a constant. Auxiliary randomness is allowed by taking conditional means.

**Displacement lemma.** There are $`r_N\in[1,2]`$ tending to one, chosen from the offset lists and $`K`$ alone for the given $`G`$, for which the following holds for all such tests and scores at $`r=r_N`$. With $`M_i`$ the sum of the test lengths in role $`i`$,

```math
\sum_{\text{ordered distinct triples}}\int S\,dt
  \le M_1 M_2 M_3+o(1). \tag{2}
```

We may apply this simultaneously to finitely many test sequences with the same offset lists.

## 2. Levels of a short relation

For any fixed $`B>0`$, the number of ordered distinct triples $`x,y,z\in G`$ with an integral relation of height $`M\le BN`$ is $`o(N^3)`$. Indeed the pair heights and reduced triple heights have exponent $`\mu>2`$, so [the linear-size progression inverse](../planar-density/README.md#1-integer-labels) applies with $`E(G)=o(N^3)`$. Use a shortest nonzero relation $`(a,b,c)`$ with this height $`M`$, taken primitive. It has all entries nonzero and is unique up to sign for large $`N`$. Otherwise the cross product of independent short relations would contradict the reduced triple height.

For such a triple and one choice of offsets from the three lists put

```math
D=a d_{x,i}+b d_{y,j}+c d_{z,k}.
```

On hits the integer level satisfies

```math
|\ell-rD|\le 3KM/N,\qquad \ell=a n_x+b n_y+c n_z. \tag{3}
```

For uniform $`r\in[1,1+\eta]`$ with fixed $`0<\eta\le1`$, the expected number of nonzero integers in (3) is

```math
O_K(M/(\eta N)). \tag{4}
```

Indeed write $`w=3KM/N`$. If $`w\ge1/2`$ use $`1+2w`$. If $`w<1/2`$, existence of a nonzero integer requires $`|D|\ge1/4`$. There are at most $`2+\eta|D|`$ possible integers as $`r`$ varies and each costs probability at most $`2w/(\eta|D|)`$.

At fixed $`r`$ and one fixed level, the probability of all three window hits there is $`O_{B,K}(1/(M N^2))`$. Apply [the pair congruence bound (10)](../color-prices/levels.md#3-congruences-in-displaced-intervals) to the other two labels modulo a largest absolute coefficient $`M`$. The congruence is primitive, and the pair height exponent strictly above two absorbs its error. The test with fixed level is periodic on ordinary time since $`(a,b,c)`$ is a relation, so a period divisible by $`M`$ can be used in that bound.

Consequently for these triples the sum of full window hit probabilities at nonzero levels, summed also over all offset choices, averages to $`o(1)`$ for fixed $`B,\eta`$. This follows from (4) and the $`o(N^3)`$ count. Choose one $`r_N\to1`$ so the same sum is $`o(1)`$ for every fixed $`B`$. For instance first set $`B=j,\eta=1/j`$ for each fixed positive integer $`j`$, then increase $`j`$ sufficiently slowly. All shortest relations can use a common tie rule, and the sums increase with $`B`$. The choice uses only the full windows.

## 3. Completing the product bound

Fix $`r=r_N`$. Given tolerance $`\xi>0`$, on triples with no relation of height at most $`B_\xi N`$, for a sufficiently large fixed $`B_\xi`$, bound the integrals by the products of the actual test lengths plus $`O(\xi/N^3)`$ per triple. This is the translated majorant argument of [the product bound](../color-prices/levels.md#2-a-product-bound), using the bounded number of component intervals. Its hypotheses for these labels use only the lengths and absence of a short relation.

On the other triples nonzero levels cost $`o(1)`$ by §2. The zero-level scores have total integral $`o(1)`$ by [the central score argument](../color-prices/levels.md#4-central-scores). To make the scope clear, the tests have widths $`O(1/N)`$ and lie in $`[-R/N,R/N]`$ with $`R=N^{o(1)}`$. For several intervals split into boundedly many choices of one component index per role, retaining the score on that part of its support. The zero-level equation holds for the original numerators, and all completion caps persist. The positive-exponent contradiction there is $`\mu\le1+h`$ for $`h\le1`$, so $`\mu>2`$ suffices. The subpower part uses $`E(G)=o(N^3)`$, the pair congruences and the same bounds on heights.

Finally the sum of the length products on the triples with no short relation is at most $`M_1 M_2 M_3`$. Send $`\xi`$ to zero to prove (2).
