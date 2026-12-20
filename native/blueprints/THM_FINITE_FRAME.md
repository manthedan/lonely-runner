# [THM_FINITE_FRAME](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement, uses THM_FRAME_MASS]. Take any actual almost-cover as there, $`C\le3`$. Let $`f_i:\widehat{\mathbb Z}\to[0,1]`$ be the profinite densities at the primitive rows of a strict frame, with all eligible multiples fused on each common input. Write

```math
\eta=\sum_i\int f_i-1
```

using ordinary unrestricted Haar means. For almost every horizontal pair simultaneously on all strict cells there are sets $`B_i\subset\mathbb Z/120`$ such that

```math
\sum_i |B_i|=120,\qquad
\sum_i\|f_i-\mathbf1_{B_i}\|_1\ll\eta, \tag{1}
```

and every primitive pair modulo 120 activates at least one row. The constant is absolute. The masks can depend on the frame. At equality the activations are therefore determined exactly by a bounded finite quotient. The modulus 120 is least possible already for the abstract transverse implication of Step 2.

Step 2 [uses THM_TRANSVERSE_MASKS, THM_ALL_RAYS]. First take the case of a transverse row. It suffices to use the forms $`x,y+jx`$ of THM_TRANSVERSE_MASKS with a.e. primitive-pair disjunction

```math
\max_i f_i(L_i)=1\quad\text{or}\quad \sum_i f_i(L_i)\ge2.
```

Write $`f_*`$ for the transverse function and $`f_j`$ for the others, $`0\le j\le5`$, setting absent terms to zero. By THM_TRANSVERSE_MASKS we can approximate $`f_*`$ within $`O(\eta)`$ in $`L^1`$ by one of its four masks. We first prove (1) with modulus 720 and then reduce it. If the chosen mask is full, all other functions have total mean $`O(\eta)`$ and (1) follows. For the empty, odd and coprime-to-6 masks, respectively, put $`p=1,2,3`$ and let

```math
U=\{y:(y,p)=1\},\qquad \gamma=|U|.
```

Thus the chosen mask has integral $`1-\gamma`$ and the other functions have total integral $`\gamma+O(\eta)`$.

Step 3 [conditional test]. At the low places $`G=\prod_{q\le7}\mathbb Z_q`$ over primes, take $`x=pz`$ with $`z`$ uniform in $`G^\times`$ and independently $`y`$ uniform on $`U`$. The pair is primitive there. At all higher primes take independently the tilted primitive-pair laws of THM_TRANSVERSE_MASKS Step 9, preserving the Haar marginal of each row. The combined law is absolutely continuous. The distinguished mask always vanishes on the chosen $`x`$, so $`\mathbb E f_*(x)\ll\eta`$ by bounded density. Each other row is uniform on $`U`$, so the total of all individual values $`S`$ has expectation at most $`1+O(\eta)`$. The disjunction gives $`S\ge1`$ and

```math
\sum_i f_i(L_i)(1-f_i(L_i))\le2(S-1).
```

Indeed when some value is one the other terms cost at most the remaining sum. Otherwise $`S\ge2`$.

Step 4 [uses 2–3]. In particular the total integral of the nondistinguished functions off $`U`$ is $`O(\eta)`$, by subtracting their total integral on $`U`$ from Step 2's budget. Now use unrestricted low $`y`$ instead. For $`y\notin U`$ all $`y+jx`$ are outside $`U`$. Combining both regions by boundedness,

```math
\mathbb E\left|\sum_{j=0}^5 f_j(y+jx)-\mathbf1_U(y)\right|^2\ll\eta,
  \qquad \sum_{j=0}^5\int f_j(1-f_j)\ll\eta. \tag{2}
```

Here integrals are again ordinary Haar, as each $`y+jx`$ is uniform on the full group. The sum over missing rows uses the zero convention.

Step 5 [uses 4, THM_TRANSVERSE_MASKS Step 9]. Write $`g_j`$ for the conditional means given the low places. In (2), condition on low $`y,z`$. The variance of the high-place sum controls the sum of the individual variances by maximal correlation at most $`1/10`$ and at most six terms. Thus

```math
\sum_j\|f_j-g_j\|_2^2\ll\eta,\qquad
\mathbb E_{y\in G,z\in G^\times}\left|\sum_j g_j(y+jpz)-\mathbf1_U(y)\right|^2\ll\eta. \tag{3}
```

Step 6 [uses 5]. Expand in characters of $`y`$ by Parseval. For a character $`\chi`$ of order $`d`$, write $`l=d/(d,p)`$. Then $`\chi(pz)`$ is uniform on primitive $`l`$th roots of unity. If $`d\nmid120p`$ we have $`\varphi(l)>5`$, since $`\varphi(l)\le5`$ gives only $`l\in\{1,2,3,4,5,6,8,10,12\}`$. The term from $`\mathbf1_U`$ is zero. For any $`c_0,\ldots,c_5\in\mathbb C`$,

```math
\frac1{\varphi(l)}\sum_{\omega\ {\mathrm{primitive}}}\left|\sum_{j=0}^5 c_j\omega^j\right|^2
  \gg \sum_{j=0}^5 |c_j|^2.
```

For fixed $`l`$ this follows by the root count and compactness. If some $`q^a\mid l`$ has $`q^{a-1}>5`$, the left side even equals the right by averaging over lifts of each nonzero residue modulo $`q`$ in its prime-power component. The remaining list is finite since $`q\le7`$. Apply the bound to $`c_j=\widehat g_j(\chi)`$.

Step 7 [uses 3–6]. Orders dividing $`120p`$ are exactly the characters factoring through that cyclic quotient, since all its prime factors occur in $`G`$. Project $`f_j`$ to its conditional mean $`h_j`$ on this quotient. By (3) and Step 6,

```math
\sum_j\|f_j-h_j\|_2^2\ll\eta.
```

Consequently $`\sum_j\int h_j(1-h_j)\ll\eta`$ by adding the second bound of (2). Round each $`h_j`$ at $`1/2`$. The $`L^1`$ error from $`f_j`$ is $`\int\min(h_j,1-h_j)\le2\int h_j(1-h_j)`$. Together with the distinguished mask this gives approximations on the common modulus 720, with zero entries still zero.

Step 8 [uses 7]. For sufficiently small absolute $`\eta`$ the total number of selected residues must equal 720 by integrality. If some primitive pair on this quotient missed every rounded mask, then on its lifts primitive everywhere the original sum is at least one. This costs at least $`720^{-2}\prod_{q\nmid720}(1-q^{-2})>0`$ in total $`L^1`$ error by unrestricted pair integration, since each primitive form pushes product Haar to Haar. This contradicts small $`\eta`$. For larger $`\eta`$ one full row and the others empty satisfy (1) after increasing the constant.

Step 9 [removes order 16]. In the small-error case Step 8 gave exact covers on the larger modulus, with total mean one and the distinguished mask as chosen. If $`p=1`$ the other masks already factor through 120. If $`p=2`$ they factor through 240. The primitive test descends to this divisor since both moduli use the same primes. Take $`x`$ even and a unit at 3 and 5, and $`y`$ odd. Exactly one other row fires, with every other mask supported on odd inputs. Indeed for each such $`x`$ the sum over odd $`y`$ is at least 120, and 120 is the entire budget of other masks. So for all $`y`$ their sum at $`y+jx`$ is exactly $`\mathbf1_{2\nmid y}`$. For a character on this quotient whose order is divisible by 16, its values at the indicated $`x`$ include at least eight distinct roots by varying the even component modulo 16. By the degree-five argument from Step 6 this character has zero coefficient on every other mask. Hence all factor through 120.

Step 10 [removes order 9]. If $`p=3`$ the other masks factor through 360, and again the primitive test descends. Fix $`x`$ modulo 5 to be 1, and freeze $`y`$ modulo 5. On the remaining modulus 72 the pivot mask is still coprime-to-6. At $`x=3\bmod6`$ every $`y`$ prime to 3 must fire some other row. Thus the other masks have at least 48 entries in total. Their average over the five choices of the frozen $`y`$ is 48. Equality holds on every section, so all such $`x,y`$ pairs fire exactly one other row, and no input divisible by 3 is marked there.

The nine_masks oracle checks that each such section is invariant under adding 24 to any mask argument. To see the finite reduction, a failure has some $`j`$ and some marked $`t`$ with $`t+24`$ unmarked. Replace $`(x,y)`$ by $`(-x,y+5x)`$ if necessary to take $`j\le2`$ and translate $`y`$ by multiples of six to take $`t\in\{1,2,4,5\}`$. Use one positive clause for each primitive pair missed by the pivot, omitting the forbidden inputs divisible by 3. For $`x=3\bmod6`$ each pair of options on a clause is mutually exclusive. Fix the two prescribed bits. Recurse on an unmet clause, trying each still possible bit in turn as its first selected bit and forbidding all mutually exclusive bits. Every branch reaches an empty clause. Thus all masks factor through 24 on each section, giving modulus 120 overall. Each residue of each row modulo 5 occurs since the frozen $`y`$ ranges over all residues. In Steps 9–10 normalization and primitive coverage on 120 follow by lifting. For large errors just use the full row from Step 8.

Step 11 [uses Steps 2–10 and THM_FRAME_MASS Steps 6–8]. In the exceptional six-direction case the reduced cell after a shear has a subset of the rows and admits a transverse row. Use the same weak limits for all fuse lengths and extend deleted rows by zero. Its excess lies in $`[0,\eta]`$ since each activated density is monotone in the fuse length. The total $`L^1`$ difference between the original and reduced lists of densities is at most $`\eta`$. Use (1) on the reduced list and keep its masks. They still cover every primitive pair, as required.


Step 12 [sharpness and replay]. For modulus 5 take the empty pivot and mark $`y=0`$ and $`y+5x\ne0`$ on their respective forms. For modulus 8 take the odd pivot and mark $`y=1`$ and $`y+4x\in\{3,5,7\}`$. For modulus 6 mark the units on the three forms $`x,y,y+x`$. Each case obeys the disjunction and has total mass one. The displayed masks demand factors 5, 8, 6 respectively in any common period. The finite_frame oracle verifies 72 Gram matrices with integer Ramanujan sums, 63 nonsingular, the nine possible small orders, 1,331 rounding tests and all 96 primitive inputs of these examples. The nine_masks replay checks 1,728 clauses at modulus 72 in 12 branches and 3,929 recursive calls.
