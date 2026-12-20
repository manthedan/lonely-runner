# THM_CONTACT_ENERGY

[THM_CONTACT_ENERGY](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_CONTACT_SPECTRUM]. Fix $`L>1`$, $`0<\epsilon<1/4`$, $`1\le H\le N^L`$, $`Y=NH`$, and at most $`N`$ distinct integer labels $`v\in[Y/2,Y]`$. Use $`\lesssim,\gtrsim,\asymp_*`$ up to uniform $`N^{o(1)}`$ factors. A sample consists of

```math
N^\epsilon\le T\le N,\qquad M=N/T,\qquad A\ge N^\epsilon,\qquad W=MA,\qquad \sigma=1/(TA^2)
```

and on a set $`E`$ modulo one of measure $`\gtrsim \sigma`$, measurable lists $`S_t`$ of $`\asymp_*T`$ hits $`(v,n)`$ with $`|vt-n|\lesssim1/W`$, distinct centers $`n/v`$, and $`(v,n)\lesssim1`$. Here and below use the same data $`V`$ of available labels on taking subsequences. Suppose a sample exists. Take one maximizing the limiting exponent of $`A`$ over all samples and subsequences. This maximum exists by a diagonal choice since two centers give $`1\lesssim Y/W`$.

Step 2 [uses Step 1]. At these maximizing data use $`B_{m,j}(t)=\#\{(v,n)\in S_t:m\mid n+jv\}`$. Suppose that for some fixed $`\delta>\epsilon`$,

```math
\int_E\sum_{m\le TN^{-\delta}}\
\sum_{\substack{j\bmod m\\ B_{m,j}\ge TN^\delta/m}} B_{m,j}^2\,dt
\gtrsim \sigma T^2. \tag{1}
```

We prove on a subsequence that at one common length

```math
N^\delta\lesssim D_*\lesssim \min(TN^{-\delta},H/A)
```

at least $`\gtrsim N`$ distinct integers $`v'\asymp_*Y`$ have a nonprincipal Dirichlet character $`\chi\bmod v'`$ with

```math
\left|\sum_{D_*\le m<2D_*}\chi(m)\right|\ge \sqrt{D_*}\,N^\xi \tag{2}
```

for a fixed $`\xi>0`$. This is an implication, with no assumption on character sums.

Step 3 [uses THM_LIFT_TAIL, Steps 1–2]. Put $`X=YW`$ and $`K=X\sigma`$. The raw bound gives $`|E|\lesssim\sigma`$. Split the circle into bins of length comparable to $`1/X`$. In each bin meeting $`E`$, the union of its lists still gives hits everywhere in the bin at subpower enlarged widths, and each center occurs at most a subpower number of times since the contents are bounded by subpowers. The number of bins with union of size at least $`T U`$, $`U\gtrsim1`$, is $`\lesssim K/U^3`$ by the same tail. Use real lifts in each bin. Consequently the sets

```math
U_v=\{n\bmod v:(v,n)\in S_t\text{ for some }t\in E\}
  \quad\text{satisfy}\quad
\sum_v |U_v|\lesssim K T,\qquad KT/N=MH/A=:J.
```

Step 4 [uses Steps 2–3, THM_LIFT_TAIL]. Each hit contributes $`\lesssim T`$ to the sum of squares in (1) in its row, charging to other hits in its branch. A pair fixes $`m`$ up to divisors of its nonzero polynomial determinant and then $`j`$ up to the contents. For any fixed $`\tau>0`$ the contribution from labels with $`|U_v|>N^\tau J`$ is power-small relative to (1). Indeed there are at most $`N^{1-\tau+o(1)}`$ such labels. More generally if any sublist of this size contributed significantly, i.e. $`\gtrsim \sigma T^2`$, it would supply $`\gtrsim T`$ hits at distinct centers on measure $`\gtrsim \sigma`$ by the row bound. This contradicts the raw tail on that sublist. Let $`\tau`$ tend slowly to zero and discard these hits, retaining the mass in (1) at thresholds divided by two. Retain $`U_v`$ from Step 3 on the remaining labels, so $`|U_v|\lesssim J`$.

Step 5 [uses Steps 2,4, THM_DENSE_CONDUCTOR]. There is a dyadic band $`D\le m<2D`$ with $`D\lesssim\min(TN^{-\delta},H/A)`$ retaining mass $`\gtrsim\sigma T^2`$ on classes with $`B_{m,j}\asymp_*TC/D`$, $`C\gtrsim N^\delta`$. Here $`B`$ now uses the remaining hits. To check the bound $`H/A`$ put $`R=\max(1,N^\theta H/A)`$ for any fixed $`0<\theta<\delta/4`$. On measure $`\gtrsim\sigma`$ the row contributes $`\gtrsim T^2`$ in a single original dyadic modulus band. As in [Renewal Steps 8–10](THM_RATIONAL_RENEWAL.md), keep a common subpower content $`g`$ and divide the points by $`g`$, the modulus by $`(m,g)`$. If the resulting band starts above $`R`$, apply THM_DENSE_CONDUCTOR at $`\theta/2`$. The ellipse area is $`\lesssim Y/W=T H/A`$, the number of points is $`\asymp_*T`$ and their first coordinate is a unit on each successful branch. The truncated divisor expansion retains the threshold up to subpowers as in Renewal Step 9, giving digit cells with $`\gtrsim TN^\delta/r`$ hits at divisors $`r\le R`$ and $`\gtrsim T^2`$ pairs. Otherwise the original moduli are already $`\lesssim R`$. Integrate, pigeonhole and take $`\theta\to0`$ slowly. The retained sizes imply $`C\lesssim D`$, so $`R=1`$ cannot supply the mass.

Step 6 [uses Step 5]. Use a fixed half-open lift for $`t`$, with digits $`0\le j<m`$. Set $`z=(t+j)/m`$. At fixed $`z`$ there is at most one return per $`m`$. Each retained branch contributes $`\asymp_*TC/D`$ contacts at $`z`$, of width $`\lesssim1/(WD)`$ and numerator $`k=(n+jv)/m`$. All contents $`(v,k)`$ divide earlier contents. Pigeonhole dyadic bands of the number $`F`$ of returns and size $`\asymp_*TCU/D`$ of the union of their contacts, where $`U\gtrsim1`$. On the selected set $`Z`$ of $`z`$, the integral and $`dt=m\,dz`$ give

```math
|Z|\gtrsim \sigma D/(C^2 F).
```

Here unions use the same lift of $`z`$ and have at most one contact per label.

Step 7 [uses Steps 1,6, THM_LIFT_TAIL]. The union loses at most subpowers in selecting distinct centers. Therefore $`|Z|\lesssim \sigma D/(C^3 U^3)`$ by the raw tail. In fact, taking limiting exponents, for some $`\rho>0`$ we have

```math
F\ge C U^3 N^\rho.
```

Otherwise $`Z`$ gives a sample at level $`T'\asymp_*TCU/D`$ and width parameter $`WD`$, with $`A'=WDT'/N\asymp_* ACU`$. We may take $`T'\le N`$ since the actual count is at most $`N`$, and $`T'\gtrsim N^{2\delta}`$. Its required measure $`1/(T'A'^2)`$ is $`\asymp_* \sigma D/(C^3U^3)`$, available by Step 6. This contradicts maximality of the original exponent of $`A`$.

Step 8 [uses Steps 4,6,7]. We may exclude any further sublist of $`\le N^{1-\tau}`$ labels for any fixed $`\tau>0`$ before counting coincidences. Its integrated pair contribution is power-small as in Step 4, so the total number of remaining contacts over returns, integrated over $`Z`$, is $`\gtrsim |Z|F TC/D`$ by the dyadic selection retaining (1). Write $`f_v(z)`$ for the number of selected returns using a remaining label $`v`$. By Cauchy–Schwarz with the union bound of Step 6,

```math
\int_Z\sum_v f_v(z)^2\,dz
\gtrsim |Z|F^2 TC/(DU)\gtrsim \sigma T F/(C U).
```

For a suitable subpower $`G\ge1`$ bounding all retained contents, define

```math
L_v(k)=\#\{m\in[D,2D): mk\bmod v\in U_v,\ (mk,v)\le G\}.
```

Every return uses such an $`m`$. For each $`k\bmod v`$ the set of possible $`z`$ has measure $`\lesssim1/(X D)`$ by Step 6. Hence

```math
\sum_v\sum_{k\bmod v} L_v(k)^2
\gtrsim KT D N^\rho=N J D N^\rho.
```

As the exclusion was arbitrary, $`\gtrsim N`$ labels have inner sum at least $`J D N^{\rho/2}`$, or those labels alone would be an allowed exclusion on a subsequence.

Step 9 [uses Step 8]. For each such label split by $`g=(k,v)`$ and $`b=(m,v/g)`$, so $`g b\le G`$. Cauchy costs subpowers. Put $`v'=v/(g b)`$ and let $`\mathcal U`$ be the unit residues obtained by dividing by $`g b`$ those members of $`U_v`$ with gcd $`gb`$ with $`v`$. Write $`\mathcal I=[D/b,2D/b)\cap\mathbb Z`$ restricted to units modulo $`v'`$. Then $`m/b\in\mathcal I`$, and $`k/g`$ maps into the units modulo $`v'`$ with multiplicity $`\le b`$. Thus for some $`g,b`$,

```math
\sum_{x\in(\mathbb Z/v')^\times}\#\{\ell\in\mathcal I:x\ell\in\mathcal U\}^2
\gtrsim J D N^{\rho/2}. \tag{3}
```

Fix common $`g,b`$ by pigeonholing, at subpower cost. The new moduli are distinct.

Step 10 [uses Steps 3–5,9]. Character orthogonality makes (3) the average over all characters of $`|\sum_{n\in\mathcal U}\chi(n)|^2|\sum_{\ell\in\mathcal I}\chi(\ell)|^2`$. The principal contribution is $`\lesssim J^2D^2/Y`$, negligible since $`J D/Y=D/(TA)\le N^{-\delta}/A`$. The first squared sum has average $`|\mathcal U|\lesssim J`$. Hence (2) holds at $`D_*=D/b`$ for any sufficiently small fixed $`\xi<\rho/4`$.
