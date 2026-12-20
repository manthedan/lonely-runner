# [THM_PROJECTIVE_MARGINAL](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [uses OBJ_PROFINITE_LIMIT]. Fix finitely many candidate forms $`L_i(r,s)=a_i r+b_i s`$ with integer coefficients. Above a cutoff $`P`$, assume all forms nonzero mod $`p`$ and that their distinct kernel lines number $`k_p\le p`$. At $`p`$ call $`(r,s)`$ primitive if at least one coordinate is a unit.

Step 2 [uses 1]. The law in OBJ_PROJECTIVE_MARGINAL is supported on primitive pairs. A tested form has probability $`1/p`$ of reduction zero. On every other line its reduction is uniform nonzero by scaling. Higher digits are Haar since at least one coefficient is a unit.

Step 3 [uses 2]. Any primitive law with those marginals must assign $`1/p`$ to each of the $`k_p`$ disjoint punctured kernel lines. Their union has product Haar probability $`k_p(p-1)/p^2`$. Thus the total variation distance from Haar is at least $`k_p/p^2`$. The displayed law differs positively only on tested lines, so attains equality. If $`k_p=p+1`$ no such primitive law exists. With $`L_i,L_j`$ independent mod $`p`$ the same variation cost applies to the pair of outputs by invertibility.

Step 4 [uses 3]. The independent product over $`p>P`$ is absolutely continuous since changing the input law through prime $`B`$ gives densities Cauchy in $`L^1`$, by the tail bound $`\sum_{p>B}2k_p/p^2`$. Thus an a.e. primitive-pair inequality may be integrated on this law. It keeps every output marginal exactly Haar above $`P`$, and changes any $`[0,1]`$-valued joint test from unrestricted Haar by at most $`\sum_{p>P} k_p/p^2`$.

Step 5 [uses 4]. On any determinant-one real frame keep the nonzero vectors in $`[-C,C]\times[-1,1]`$. Group by primitive ray, identifying opposite signs. Record the bit on a ray that some eligible multiple occurs. The distinct primitive directions number at most $`4C`$ for $`C\ge1`$. Indeed in rank two take both signs in cyclic order. The consecutive triangles with vertex zero have disjoint interiors and each area is at least $`1/2`$ by integrality of determinants. Also every pair of different directions has absolute determinant between 1 and $`2C`$. Thus $`P=4C`$ works for *all frames*, including arbitrarily short rays and arbitrarily large multipliers.

Step 6 [uses 5]. Given primitive-pair tests almost everywhere for profiles of the ray bits, the necessary linear coverage inequalities hold exactly on averaging each ray separately over the places above $`4C`$. In a Hunter–Worsley tree test the subtracted pair products may be replaced by products of the individual averaged marginals with additive error at most $`\sum_{p>P} k_p/p^2`$ per edge for any $`P\ge4C`$. Here a profile on a ray is evaluated at its own primitive finite label, with all low places and the real frame held fixed. No approximation is made to parts of real bins. This step alone leaves unrestricted data at every height of the low places.

Step 7 [uses 2–5]. The oracle tests 336 primitive laws with 1,239 exact marginal and joint TV comparisons, 3,465 frames and 42,731 determinant tests.
