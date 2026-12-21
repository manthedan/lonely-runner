# Testing the times of one merged pair

[FALSE_MERGED_GRID](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_PHASE_PROJECTION].** Let $`N=2p-1`$ for any prime $`p\ge5`$. Take $`Q=p^h`$ with $`h\ge3`$, so $`Q>N^2`$ and its prime divisors exceed $`N/2`$. The following $`N-2`$ residues are distinct and nonzero even up to sign:

```math
\{Q/p\}\ \cup\ \{1+aQ/p:0\le a<p\}\ \cup\ \{2,\ldots,p-3\}.
```

Only $`Q/p`$ is a nonunit. Distinctness follows by reduction modulo $`Q/p`$, followed by inspection within the class of one. Yet every $`j\bmod Q`$ has some displayed residue $`v`$ with

```math
\|jv/Q\|\le 1/(2p)<1/N.
```

Indeed $`p\mid j`$ gives zero at $`Q/p`$. Otherwise the middle block gives all translates of $`j/Q`$ by multiples of $`1/p`$.

**Step 2 [uses 1].** One may realize this grid as all the times when the phases of one odd and one even speed sum to zero modulo one. Choose $`h\ge3`$ with $`Q\equiv1`$ modulo $`2\operatorname{lcm}(1,\ldots,p-1)`$ by finiteness of the unit group. Set $`E=Q-1`$, keep the speed one, and lift all other residues to positive integers successively. At each stage prescribe value one modulo each prime divisor of any previous speed, including $`E`$, outside $`p`$. These congruences are compatible with the prescribed residue modulo $`Q`$ by the Chinese remainder theorem. The single nonunit modulo $`Q`$ creates no shared prime.

This gives $`N-1`$ pairwise coprime speeds, all but $`E`$ odd, with $`E`$ divisible by $`2\operatorname{lcm}(1,\ldots,\lfloor N/2\rfloor)`$. At every time $`j/(E+1)`$ the merged pair has opposite phases, and Step 1 rules out clearance $`1/N`$. This tests a prescribed pair. It imposes no maximality of its odd speed and gives no obstruction to clearance at other times.

**Step 3 [checks].** Even a prime grid can fail. At $`N=6`$ take $`E=36`$ and odd speeds $`1,77,41,5`$. The grid of denominator $`37`$ has greatest clearance $`6/37<1/6`$. The script `verify_phase_projections` checks every multiplier on this grid, on the Step 1 examples with $`h=3`$ and $`p=5,7,11,13,17`$, and on the integer lift with $`p=5,h=4`$, $`E=624`$ and odd speeds $`1,751,251,2251,1751,125,1877`$.
