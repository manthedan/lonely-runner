# [FALSE_TRANSVERSE_BANDS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [test]. For $`N`$ distinct positive speeds $`V`$ with maximum $`H<3N`$, suppose $`K(3N)=0`$. For each missing $`1\le q<N`$ and each unit residue modulo $`q`$, suppose some speed in the residue lies in $`[(N-q)/b,(N+q)/b]`$ for every $`1/2<b<\min(1,(2N-q)/H)`$, allowing the speed to vary. Unit residues include the sole residue modulo one.

Step 2 [uses EX_TRANSVERSE_12]. These conditions allow positive strict miss measure. Take $`N=12`$ and $`V=\{2,13,14,16,17,18,19,20,22,23,29,31\}`$. The transverse check gives $`K(36)=0`$ and $`p_{12}(V)=216006907/9334424880`$ by the common exact evaluators.

Step 3 [checks]. For each residue sort the intervals $`[(N-q)/v,(N+q)/v]`$ for the speeds $`v`$ in that residue. The oracle verifies coverage by extending the covered prefix of $`b`$ from $`1/2`$, in 21 residue tests with 56 extensions.
