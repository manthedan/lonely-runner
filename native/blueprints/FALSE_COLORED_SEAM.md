# [FALSE_COLORED_SEAM](../claims.jsonl) — a single exceptional multiple

AI-assisted proof for independent review.

1. **Step 1 [object].** Fix $`D,M\ge1`$. Assign sets $`S_m\subseteq\mathbb Z/M`$ at finitely many positive integers $`m`$ and leave the others empty. For every primitive pair $`(i,j)\bmod M`$ and every real $`\theta`$ require some $`m\ge1,n\in\mathbb Z`$ with

```math
|m\theta-n|<d,\qquad mi+nj\bmod M\in S_m.
```

   Already for $`d`$ strictly less than $`1/D`$, this need not force $`\sum_m|S_m|\ge DM`$.

2. **Step 2 [uses 1].** For $`D,M\ge2`$ take $`S_m`$ full for $`m=1,\ldots,D-1`$ and $`S_{DM}=\{0\}`$. The cost is $`(D-1)M+1`$. Write $`d=1/D-\epsilon`$ with

```math
0\le\epsilon<\frac1{D(1+MD(D-1))}.
```

   If the full sets miss, the $`D`$ points $`0,\theta,\ldots,(D-1)\theta`$ have circular separation at least $`d`$. Hence $`\{\theta\}`$ is within $`(D-1)\epsilon`$ of a multiple of $`1/D`$, by summing consecutive gaps (or those on the complementary arc). Choose $`a\in\mathbb Z`$ with $`|\theta-a/D|\le(D-1)\epsilon`$. Then $`m=DM,n=Ma`$ works for **every** residue pair. In particular at $`D=2`$ the cost divided by $`DM`$ can be arbitrarily close to $`1/2`$.

3. **Step 3 [uses 1].** For $`D=1`$ and even $`M\ge4`$, take $`S_1`$ equal to the odd residues and $`S_M=\{0\}`$, of total cost $`M/2+1`$. Any $`M/(M+1)<d\le1`$ works. Subtract an integer from $`\theta`$ to put it in $`[-1/2,1/2]`$ and adjust $`i`$ by a multiple of $`j`$. If $`i`$ is odd use $`(1,0)`$. Otherwise $`j`$ is odd. For $`|\theta|>1-d`$ take $`(1,\operatorname{sgn}\theta)`$, and for $`|\theta|\le1-d`$ use $`(M,0)`$. This too has cost ratio tending to $`1/2`$.

4. **Step 4 [checks].** The [oracle](../oracle.py) function `verify_colored_seam` checks fixed radii in these ranges on the whole circle by merging exact open intervals. It tests all primitive pairs at levels through seven and includes every $`2\le D\le7`$. This counterexample concerns one horizontal spacing at a time. It does not supply a window across all spacings.
