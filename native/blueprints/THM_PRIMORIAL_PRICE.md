# [THM_PRIMORIAL_PRICE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement, uses THM_FINITE_FRAME]. Write $`\gamma_E`$ for Euler's constant. In almost every strict frame through $`C\le3`$, let $`f_i`$ denote the profinite activation probabilities of the primitive rows and $`\eta=\sum_i\int f_i-1`$ as there. Let $`B_i`$ be the binary masks modulo 120 in that theorem. Define

```math
D=\sum_i\Pr\{t\in B_i,\ f_i(t)<1\},\qquad
\Psi(t)=\prod_{p\ge7,\ p\mid t}(1-1/p).
```

Probabilities refer to unrestricted Haar. For $`\eta\to0`$, uniformly even with arbitrary conductors,

```math
D\le\exp\{-\exp[(e^{-\gamma_E}/5-o(1))/\eta]\}. \tag{1}
```

For almost every deleted input counted in $`D`$ one even has $`\Psi(t)\le (75/4+o(1))\eta`$. At $`\eta=0`$ no positive-measure deletions occur. These bounds apply also to abstract transverse systems of THM_FINITE_FRAME Step 2. Both constants are sharp for this latter implication. In particular no lower bound on the size of an individual decrement is needed.

Step 2 [exclusive inputs]. First consider forms $`x`$ and $`y+jx`$ for $`0\le j\le5`$, padding with zero masks. Let $`B_*`$ at $`x`$ be full, empty, odd or coprime to 6, as in THM_TRANSVERSE_MASKS. Assume the masks total 120 entries and cover every primitive pair modulo 120. For each selected input $`t`$ at one form, let $`b(t)`$ be the fraction, with denominator 120, of the free coordinate on that line yielding a primitive pair with this form the sole active one. Use free coordinate $`y`$ for the pivot and $`x`$ otherwise. We claim

```math
b(t)\ge 4/15\quad\text{on nonpivot forms},\qquad b(t)\ge2/15
  \quad\text{on the pivot}. \tag{2}
```

Step 3 [empty and odd]. For the empty pivot take $`x`$ a unit modulo 120. Every $`y`$ sees exactly one hit, by coverage and the total count. This proves (2). For the odd pivot take $`x`$ even but prime to 15. Every odd $`y`$ must see a hit among the other masks. These 60 required hits exhaust their entries, hence all their inputs are odd. This proves the nonpivot part of (2), since there are 32 such $`x`$.

Step 4 [odd pivot]. At fixed $`x`$ modulo 24 even and prime to 3, and fixed odd $`y`$ modulo 24, consider the residues $`X,Y`$ of $`x,y`$ modulo 5. Group the nonpivot indicators by $`j\bmod5`$ into $`g_j(Y+jX)`$, now indexed by $`0\le j<5`$. Each $`g_j`$ is binary since every argument occurs at $`X\ne0`$ where they sum to one. Their selected entries total five by summing at $`X=1`$. Entries in distinct groups cannot have different selected arguments as that would give a double hit at $`X\ne0`$. If more than one group were active they would therefore all select the same single argument, contradicting coverage at $`X=0,\ Y\ne0`$. Thus one group is full. In particular at $`X=0,Y\ne0`$ the sum is still one. Fixing $`x\bmod120`$ even, prime to 3 and divisible by 5, then summing over all odd $`y`$ not divisible by 5 gives 48 entries. Translation by $`jx`$ preserves this input condition. Hence at any fixed odd pivot input $`t`$ divisible by 5, at most 48 entries can contribute on primitive partners. There are at least 64 such partners, giving $`b(t)\ge16/120`$. At odd $`t`$ prime to 5 there are at least 80 primitive partners, and 60 entries suffice for the same bound.

Step 5 [units modulo 6]. Now $`B_*=\{(x,6)=1\}`$. At fixed selected $`x`$ there are at least 96 primitive partners, while the other masks total 80, giving the pivot bound. For the nonpivot claim fix any nonzero $`x\bmod5`$ and any $`y\bmod5`$. On the remaining modulus 24 each $`x=3\bmod6`$ forces at least 16 other entries, by testing all $`y`$ prime to 3. Averaging over the five choices of $`y\bmod5`$ gives exactly 16. Hence on each section every such test has exactly one hit and all other entries are at inputs prime to 3.

Step 6 [finite classification, uses 5]. The singleton_costs oracle gives exactly 56 covers on modulus 24 with those conditions. Each selected nonpivot input is odd and has at least eight exclusive choices of $`x\bmod24`$. To reproduce, separate the two possible residues of $`y\bmod3`$ at $`x=3\bmod6`$. For each residue, the test array consists of 32 cells indexed by odd $`x`$ and arbitrary $`y`$ modulo 8. The entry at $`(j,t)`$ covers $`y+jx=t\bmod8`$. Enumerate disjoint partitions by assigning the first uncovered cell, giving 2,500 choices. The rows for even $`x`$ divisible by 3 and odd $`y`$ leave 475 choices. Pair two such lists, retaining those covering every even $`x`$ not divisible by 3 and every odd $`y`$. Test all 896 selected entries of the resulting lists. For the original input at row $`j`$ keep the four nonzero $`x\bmod5`$, fixing $`y=t-jx\bmod5`$ separately. Thus $`b(t)\ge32/120`$. A full pivot needs no other entries and its primitive proportion is at least $`4/15`$. This proves (2).

Step 7 [uses 2–6]. Put $`A=\sum_i\int_{B_i^c}f_i`$. By THM_FINITE_FRAME, $`A=O(\eta)`$, and by the mass identity $`A\le\eta+D`$. At a fixed deleted input $`t`$, the free coordinate has measure $`b(t)\Psi(t)`$ giving a primitive pair on which all other masks vanish. The original disjunction forces the sum of the other functions to be at least one there since the deleted value is strictly below one. By Fubini this holds for almost every such $`t`$. As a function of the free variable, each other form is affine of slope the corresponding signed determinant, so its density is bounded by the absolute determinant. Thus $`b(t)\Psi(t)\le5A`$ on nonpivots and $`\le A`$ on the pivot. In particular $`\Psi(t)\le 75 A/4`$.

Step 8 [tail]. For every $`0<c<15e^{-\gamma_E}/4`$ and all small $`u>0`$,

```math
\Pr\{\Psi\le u\}\le\exp\{-\exp(c/u)\}.
```

Choose $`c<c'<15e^{-\gamma_E}/4`$ and $`Z=\exp(c'/u)`$. By the [Mertens product formula](../../archive/legacy/primitive-matching/matching-stability.md#6-the-elementary-product-estimate) the product over all primes from 7 through $`Z`$ is asymptotic to $`15e^{-\gamma_E}/(4\log Z)`$. Hence the tested event requires $`\sum_{p>Z,\ p\mid t}1/p`$ bounded below by a fixed positive constant. The exponential moment at parameter $`Z`$ is at most $`\exp(2Z\sum_{n>Z}n^{-2})=O(1)`$ by independent Haar digits. This proves the bound.

Step 9 [uses 7–8]. Since there are at most seven rows, initially $`D=o(\eta)`$ by Step 8. Reinsert $`A\le\eta+D`$ into Step 7, giving the claimed pointwise estimate and (1). In the exceptional geometric frames use THM_FINITE_FRAME Step 11. The reduced system has excess at most $`\eta`$ and the same masks, extended by zero. An input deleted in the original system is still deleted after reduction since fused activation can only decrease. This proves the stated uniform conclusions.

Step 10 [sharpness]. Let $`M`$ be the product of all primes through $`Z\to\infty`$. Take all forms with empty pivot, use the full mask at $`y`$ and empty elsewhere. Delete $`5M\mid y`$. Mark $`y+5x`$ at residues $`5r\bmod 5M`$ for $`(r,M)=1`$. Every primitive pair still sees a hit, and the masks approximating in THM_FINITE_FRAME must be the original ones by discreteness. Now

```math
D=1/(5M),\qquad \eta=\frac{\varphi(M)-1}{5M},\qquad
\Psi(t)=(1+o(1))75\eta/4
```

on the deleted inputs outside a relative $`o(1)`$ set. The last claim follows by bounding the mean tail $`\sum_{p>Z}p^{-2}`$. Since $`\log M\asymp Z`$ by Chebyshev, Mertens gives $`\eta\log\log(1/D)\to e^{-\gamma_E}/5`$. The primorial_price replay checks 13,400 primitive pairs on the multiples of $`M`$ for $`M=30,210,2310`$, including 2,680 replacements.

Step 11 [pivot version]. In a transverse system write $`\rho=\int f_*`$ and $`\theta=1-\sum_{j\ne*}\int f_j\ge0`$. As $`\rho\to0`$ one has the sharp

```math
\theta\le\exp\{-\exp[(e^{-\gamma_E}-o(1))/\rho]\}.
```

Indeed $`0\le\eta=\rho-\theta\le\rho`$ forces the empty pivot mask. If $`\eta=0`$ the claim follows immediately. Otherwise $`\theta\le D`$. At a deleted input on another row Step 7 now gives $`4\Psi(t)/15\le\rho+5D`$ since nonpivot increases total at most $`D`$. Apply Step 8 and $`D=o(\rho)`$. For sharpness take just $`f_*(x)=\mathbf1_{(x,M)=1}`$ and $`f_0(y)=\mathbf1_{M\nmid y}`$ with $`M`$ as in Step 10.
