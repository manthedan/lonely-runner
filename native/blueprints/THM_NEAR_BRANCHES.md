# THM_NEAR_BRANCHES

[THM_NEAR_BRANCHES](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_NEAR_CORE].** Fix $`n\ge4`$ and rational $`0<\alpha\le1/n`$, excluding $`\alpha=1/n`$ for $`n=4,6`$. Count primitive sets $`V`$ of $`n`$ distinct positive integers with $`L(V)<\alpha`$ and $`\max V\le H`$, calling the count $`N(H)`$. Primitivity means gcd one. Let $`r`$ be the smallest size at most $`n`$ attaining $`L\le\alpha`$, or infinity. At size $`r`$ let $`\mathcal S,\mathcal E`$ be respectively all primitive sets attaining $`L<\alpha,L=\alpha`$. Both are effectively finite. If $`r\ge n`$, $`N`$ is eventually constant. Otherwise put $`k=n-r`$. We obtain **all** alternatives:

```math
\begin{array}{lll}
  \mathcal S\ne\varnothing: & N(H)\sim \dfrac{H^{k+1}}{k!\zeta(k+1)}\displaystyle\sum_{B\in\mathcal S}\frac1{\max B},\\[5pt]
  \mathcal S=\varnothing,\ k\ge2: & N(H)=\dfrac{H^k\log H}{(k-1)!\zeta(k)}\displaystyle\sum_{B\in\mathcal E}\rho_B+O_{n,\alpha}(H^k),\\[5pt]
  \mathcal S=\varnothing,\ k=1: & N(H)=H\displaystyle\sum_{B\in\mathcal E}\rho_B+\Psi(H)
\end{array}
```

with eventually periodic $`\Psi`$ on integer heights. For $`B\in\mathcal E`$ take $`T_B`$ all maximizing times modulo one, finite rational by the nonzero slopes, $`Q_B`$ the lcm of their denominators, and

```math
R_B=\{c\bmod Q_B:\|ct\|<\alpha\ \text{for all }t\in T_B\},
  \qquad \rho_B=|R_B|/Q_B>0
```

since $`0\in R_B`$. The middle alternative is conditional, with no assertion it occurs.

**Step 2 [THM_PROFILE_HEIGHT].** For $`m\le n`$ write $`q=\operatorname{den}\alpha`$, $`M=(2^n q)^{2^{n-1}-1}`$. Every $`m`$-set with $`L\le\alpha`$ winds in a connected torus $`U\subseteq\mathbb T^m`$ with $`L(U)\le\alpha`$ and annihilator minor sum $`A(U)\le M`$. Start at the full torus and descend by [Profile Height](THM_PROFILE_HEIGHT.md) Steps 3–4 until $`L(U)\le\alpha`$. Before each step the gap to the given circle is at least $`1/(2qA(U))`$, whence $`A_{\mathrm{next}}\le 2^n q A(U)^2`$. At most $`n-1`$ steps suffice. A circle has $`A`$ equal to the sum of its primitive speeds by the saturated cofactor formula.

**Step 3 [2, THM_ROOT_EQUALITY].** Any attaining set has $`m>n/2`$. Otherwise the bad intervals have total measure at most one and strictly overlap at zero when there are two or more speeds, leaving strict clearance. A single speed is clear too. For such $`m`$, $`L(U)\le\alpha\le1/m`$, and the root cases in [Root Equality](THM_ROOT_EQUALITY.md) Step 15 are impossible by Step 1. Thus some rational line of coordinate characters carries a sublist of clearance $`\le\alpha`$. The original circle surjects onto its phase, since all speeds are positive. Its sublist is a dilate $`gB`$ with $`B`$ primitive, $`\max B\le M`$. Indeed choose an independent coordinate basis on $`\operatorname{Lie}U`$ containing one of these characters. Set this coordinate to one and the other basis coordinates to zero. Solve together with a basis of annihilator equations. By Cramer's rule all numerators over the common determinant have modulus at most $`A(U)`$ as complementary minors. On the line the resulting ratios recover exactly $`B`$.

**Step 4 [3].** Minimal size forces $`gB`$ to be the entire set. Thus enumerate all primitive subsets of $`[1,M]`$ up to size $`n`$ by rational breakpoints to obtain $`r,\mathcal S,\mathcal E`$. For the rest take $`r<n`$. Core choices $`gB`$ in Step 3 with $`|B|\ge r+1`$ cost $`O(H^k)`$ outputs since there are finitely many $`B`$, at most $`H`$ scales and at most $`k-1`$ free entries. For $`k=1`$ these outputs have height at most $`M`$ by primitivity.

**Step 5 [4].** Distinct size-$`r`$ cores in one set overlap since $`2r>n`$. A shared entry fixes the ratio of their scales in finitely many ways, so the same $`O(H^k)`$ bound applies to this overcount. Each $`B\in\mathcal S`$ contributes all tuples $`(g,y_1,\ldots,y_k)`$ with $`g\le H/\max B`$, $`y_i\le H`$, positive and of gcd one. Remove coincidences at cost $`O(H^k)`$ and divide by $`k!`$. The primitive density is $`1/\zeta(k+1)`$ by Möbius inversion and absolute summability of $`d^{-k-1}`$.

**Step 6 [4].** Fix $`B\in\mathcal E`$. At times $`(t+j)/g`$, $`t\in T_B`$, $`j\bmod g`$, each outsider $`y`$ sees a translated uniform $`d`$-grid with $`d=g/\gcd(g,y)`$. It forbids at most fraction $`2\alpha+1/d`$. Since $`2k\alpha<1`$, some outsider must have $`d\le C=k/(1-2k\alpha)`$. When $`k=1`$, a grid of size $`d\ge2`$ has a point of distance at least $`1/4\ge\alpha`$. Thus $`d=g=1`$ by primitivity. For $`H>M`$, the sets with this equality core entering at height $`H`$ are exactly

```math
B\cup\{H\},\qquad H\bmod Q_B\in R_B.
```

This proves the third count for $`\mathcal S=\varnothing`$. In general such equality cores contribute $`O(H)`$ at $`k=1`$.

**Step 7 [6].** Let $`k\ge2`$. Unless the chosen outsider itself forbids **all** these times, restrict to a surviving $`t`$ and a residue of $`j\bmod d`$. The remaining outsiders see grids of sizes $`d'/\gcd(d',d)`$ for their own denominators $`d'`$. Another must have $`d'\le C^2`$. For fixed $`g`$, either bounded denominator allows $`O(H/g)`$ choices. The two together therefore cost $`O(H^{k-2}\sum_{g\le H}(H/g)^2)=O(H^k)`$. This also bounds any overcount from multiple individually forbidding outsiders. A single outsider forbids all iff $`d=1`$ and $`y=gc`$ with $`c\bmod Q_B\in R_B`$, by the $`1/4`$ argument.

**Step 8 [5–7].** Count this last case by Möbius inversion on the gcd of $`g`$ and the $`k-1`$ free outsiders. For common divisor $`d`$ put $`X=H/d`$. The number of pairs $`(g,c)`$ is

```math
\sum_{h\le X/\max B} \left(\rho_B X/h+O_B(1)\right)
  =\rho_B X\log X+O_B(X),\qquad g=dh.
```

Multiply by $`\lfloor X\rfloor^{k-1}`$, sum against $`\mu(d)`$ and use $`\sum_{d\ge1}d^{-k}\log d<\infty`$. Coincidences cost $`O(H^k)`$ even without the residue restrictions. Divide by $`(k-1)!`$. This gives the middle count, and $`o(H^{k+1})`$ for equality cores in the first count.

**Step 9 [THM_LINEAR_EQUIVALENCE, 1–8].** Take $`n\ge5`$, $`n\ne6`$, $`\alpha=1/n`$. The following are equivalent:
1. LRC for size $`n-1`$.
2. Every connected subtorus of $`\mathbb T^n`$ of dimension $`\ge2`$ with nonzero rows has $`L\ge1/n`$, with equality only for a tight $`(n-1)`$-speed circle times a free coordinate up to signs and permutation.
3. $`N(H)=O_n(H)`$.
4. The ratios $`\max V/\operatorname{den}L(V)`$ on these near-tight sets are bounded.

Indeed $`B=[1,n-1]`$ has $`L=1/n`$ by pigeonhole. Under 1, every smaller list has **strict** clearance above $`1/n`$, since one can append a fresh multiple of all maximizing denominators to kill equality and then pad to $`n-1`$. Hence $`r=n-1`$ and $`\mathcal S`$ is empty. Step 15 of Root Equality gives 2, including repeated rows since a line needs $`n-1`$ distinct absolute multiples. Step 6 gives 3 and Steps 10–11 give 4. If 1 fails for a primitive $`B`$ of size $`n-1`$, its product with a free coordinate contradicts 2. Each $`gB\cup\{w\}`$ with $`g\ge2`$ and $`(g,w)=1`$ retains $`L(B)`$ by the grid lift. This gives unbounded ratios and $`\gg_B H^2`$ outputs by the primitive pair density and multiplicity at most $`n`$.

**Step 10 [6,9].** Under 1, fix $`B\in\mathcal E`$ and $`w`$ in a class of $`R_B`$. At $`t\in T_B`$, write $`\phi_t\equiv wt\bmod1`$, $`|\phi_t|<\alpha`$. For $`\sigma=\pm1`$ put

```math
b=b(t,\sigma)=\max\{v\in B:vt\equiv-\sigma\alpha\bmod1\}.
```

Both sets are nonempty by opposite active slopes. Near $`t`$ on side $`t+\sigma u`$ with $`u\ge0`$, the base clearance is $`\alpha-bu`$. For large $`w`$ the optimum there occurs at $`u=(\alpha-\sigma\phi_t)/(w+b)`$. Indeed $`wu+\sigma\phi_t=\alpha-bu>|\phi_t|`$ there, so before then its absolute value never exceeds the candidate and afterwards the base caps the clearance. Outside fixed small such neighborhoods the base stays strictly below $`\alpha`$ by a computable rational gap. Hence eventually

```math
L(B\cup\{w\})=\alpha-\min_{t,\sigma}\frac{b(t,\sigma)(\alpha-\sigma\phi_t)}{w+b(t,\sigma)}.
```

The winner stabilizes on every class by linear comparison. All starting cutoffs are effective by the rational piecewise linear description.

**Step 11 [10].** With $`Q=Q_B`$ put $`m=nQb(\alpha-\sigma\phi_t)`$ and $`z=Q(w+b)`$ for that winner. Then $`m`$ is a fixed positive integer, $`L=(z-m)/(nz)`$, and $`g=\gcd(z-m,nm)`$ is periodic in $`w`$. On each refined progression the height ratio is

```math
\frac{g}{nQ}\frac{w}{w+b},
```

strictly increasing to $`g/(nQ)`$. Thus the sharp rational supremum, attainment, and whether finite exceptions beat every limiting constant are effectively decidable by Steps 4,6,10. Compare [Cordella, Question 6.6](https://arxiv.org/pdf/2609.03444#page=16) (which records an existence observation by Kravitz) and the critical-torus reduction and counts through eight speeds in [Yi–Gill–Kim–Bu, Theorems 11.1 and 15.7](https://arxiv.org/pdf/2610.40694v3#page=44). The cutoff $`M`$ here prioritizes uniformity over computational size.

**Step 12 [coprime variant].** At the same $`n,\alpha`$ assume instead only pairwise-coprime LRC at **all** smaller sizes. Restrict Steps 2–6 to pairwise-coprime sets. Their sublists stay coprime, so no base smaller than $`n-1`$ attains the threshold, by the smaller bounds. At a tight coprime base of size $`n-1`$, each maximizing $`t`$ has denominator exactly $`n`$. Indeed $`nt`$ is annihilated by two distinct active speeds, hence integral by coprimality, and $`n`$ divides the denominator. Thus the additional $`w`$ must be divisible by $`n`$ and coprime to $`P_B=\prod_{b\in B}b`$.

**Step 13 [12].** This requires every base speed a unit modulo $`n`$. Then $`n`$ is prime, since a proper divisor $`1<d<n`$ would clear the base at $`1/d`$. All $`j/n`$ for $`1\le j<n`$ maximize, so opposite active slopes force every nonzero residue in the base. For composite $`n`$ there are only effectively bounded exceptions. For prime $`n`$, each coprime tight base consisting of units contributes the classes $`n\mid w`$, $`\gcd(w,P_B)=1`$, of density $`\varphi(P_B)/(nP_B)`$, with the same eventual periodic correction as Step 6. Across these times the active speeds run through $`B`$ with no repeated residue, so eventually Step 10 gives $`L=w/[n(w+\min B)]`$ with reduced denominator $`w+\min B`$.

**Step 14 [checks].** The exact [oracle](../oracle.py) checks the extension criterion and arithmetic on seven tight bases (including a six-speed extension as an algebraic check only), 28 maximizing times and 48 extensions, plus 18 direct primitive tuple counts versus Möbius inversion.
