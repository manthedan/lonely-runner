# THM_TRANSVERSE_SAMPLE

[THM_TRANSVERSE_SAMPLE](../claims.jsonl) · AI-assisted proof for independent review.

Step 1 [uses OBJ_MARKED_PAIR_SAMPLE]. Keep the hypotheses and choice of $`g,P`$ of [Prime Normal Sample](THM_PRIME_NORMAL_SAMPLE.md), including the exclusion of a single rank-two progression. Write $`[x]=\lim\log_N x`$ and use $`\lesssim,\gtrsim,\asymp_*`$ up to $`N^{o(1)}`$. Choose fixed $`s_1,\ldots,s_k>0`$, $`k\ge1`$, $`u=\sum s_i<[P]`$. At each position prescribe a disjoint pool of $`\gtrsim N^{s_i}`$ primes of sizes $`\asymp_*N^{s_i}`$. Take

```math
0<\gamma<\min(a,s_1,\ldots,s_k),\qquad
B=N^\gamma,\quad R=P B,\quad Q=T/B.
```

Step 2 [uses Step 1]. Along a subsequence at least one holds.

* The character alternative of Prime Normal Sample Step 2, with the same $`Q`$ and conductor count of Step 15.
* Transverse records at scale $`R`$ for the prescribed pools.
* For one $`i`$, at scale $`R/N^{s_i}`$, transverse records for **every** new family of disjoint prime pools with fixed positive exponents of total $`<\gamma`$, sizes and cardinalities as in Step 1. This alternative allows further subsequences for each family.

Here transverse records at scale $`H`$ for a family mean $`\gtrsim N^2 H`$ distinct records

```math
m_x x+m_y y+m_z z=0,\quad x,y,z\in V\text{ distinct},\quad
|m_x|,|m_y|,|m_z|\asymp_*H
```

with $`(x,y,z)=gG`$ for a common $`G\lesssim1`$, at least one pair with this same gcd, and for some product $`d`$ of one prime per pool

```math
d\mid m_z,\qquad (d,m_x m_y x y)=1.
```

No primitivity of the full normal is asserted.

Step 3 [uses THM_PRIME_NORMAL_SAMPLE Steps 3–8]. Write $`D=N^u`$. Take a separate auxiliary pool of $`\gtrsim R/D`$ primes of size $`\asymp_*R/D`$, disjoint from all pools in use. This is possible even at coincident exponents since $`[R/D]=[P]+\gamma-u`$ and one may first retain disjoint subpools by splitting. For example, reserve half of each prescribed pool uniformly at random, independently, taking the reserved primes and all primes outside the prescribed pools in a fixed dyadic interval of size $`R/D`$ for the auxiliary role. The expected count suffices, by the elementary dyadic bound in [Cluster Planes](../../archive/legacy/cluster-planes/converse.md#1-choosing-a-scale-and-prime-denominators).

Step 4 [uses Step 3]. In Prime Normal Sample Step 5 use instead all integers $`p`$ obtained by multiplying one auxiliary prime by one prime from each prescribed pool. There are $`\gtrsim R`$ such integers. Each label and $`g`$ is coprime to all but a power-small fraction by summing over positions. Thus $`\gtrsim R`$ choices coprime to $`g`$ leave $`\gtrsim T`$ labels coprime to $`p`$. Group by $`n/v`$ modulo $`p`$ as there. Only $`p\lesssim R\ll T`$ by a power and invertibility of $`v`$ are needed. A pair takes only boundedly many marks, since every prime in use grows by a fixed power and divides the same nonzero polynomial-size determinant.

Step 5 [uses Steps 3–4, THM_PRIME_NORMAL_SAMPLE Steps 6–12]. Use the same gcd reduction $`gG`$, angular variable $`t`$, labels divided by $`gG`$, $`Y=Nh/(gG)`$ and $`X=Yh`$. Complementary division by $`q=|\Delta|/p`$ uses coprimality of the first two reduced labels, without requiring $`(p,q)=1`$. All calculations through Step 12 apply. Unless the character alternative holds, this gives

```math
L=BC,\quad C\gtrsim1,\quad W=hQ,\quad Y/W\asymp_*R,\qquad
\gtrsim N^2R/L^3
```

points separated by $`1/(YW)`$, each supplying $`\asymp_*L`$ hits at distinct centers and width $`\lesssim1/W`$. There are $`\gtrsim L^2`$ marked ordered pairs, coprime as reduced labels, with determinant $`\pm p`$. They are units modulo $`p`$ even before dividing by $`gG`$.

Step 6 [uses Step 5, THM_PRIME_NORMAL_SAMPLE Step 8]. At each separated point use the labels $`v`$ and numerator lifts $`n`$ and write $`D_{ij}=v_i n_j-v_j n_i`$. The opposite coefficient to a pair in a triple is its signed determinant. The relation on reduced labels is also one on original labels. We may take every triple of distinct hits with a marked first pair, before checking determinant sizes. The total number in which any $`|D_{ij}|`$ is smaller than $`RN^{-\eta}`$, for fixed $`\eta>0`$, is power-small compared with $`N^2R`$. Indeed otherwise the separated points with $`\gtrsim L^2`$ such pairs give the forbidden row density of Prime Normal Sample Step 8 after thickening by disjoint intervals of width $`\asymp1/(YW)`$. The level $`L`$ beats one and the mean by powers and the corresponding raw tail measure is

```math
(N/W)^2/L^3\asymp_* N^2R/(L^3 YW).
```

Step 7 [uses Step 6]. For a marked pair in positions 1,2, each prime $`e\mid d`$ divides $`D_{13}`$ exactly when it divides $`D_{23}`$, because $`v_1,v_2`$ are units and
$`v_1D_{23}-v_2D_{13}=-v_3D_{12}`$. If $`\gtrsim N^2R`$ triples have $`(d,D_{13})=1`$, retain these, omitting unequal determinant exponents by Step 6 and a slow diagonal. A specified record arises at $`\lesssim1`$ separated points since the coprime first pair with fixed signed determinant fixes its two numerators up to common translation by its labels. The centers must then be within $`\lesssim1/(YW)`$ of the point modulo one. This proves the second alternative.

Step 8 [uses Steps 5–7]. Otherwise, at $`\gtrsim N^2R/L^3`$ points, $`\gtrsim L^3`$ triples have one tag prime $`e`$ at a fixed position $`i`$ dividing all determinants. At each point some such $`e`$ works on $`\gtrsim L^3`$ triples. To see this, for each $`e`$ let $`M_e`$ count marked pairs with that prime in position $`i`$. Then $`\sum_e M_e\lesssim L^2`$, and triples using $`e`$ contribute at most $`L M_e`$ up to subpowers. A point could have many such $`e`$, but each contributing triple requires the three hits in a common class $`e\mid n+jv`$. Every hit in that class has $`e\nmid v`$ since all contents are $`\lesssim1`$ by Prime Normal Sample Steps 4,6,7,10, and $`e`$ is a fixed power. Across all $`e,j`$ here there are $`\lesssim L^2`$ ordered pairs of distinct hits in these classes since each pair fixes the prime up to divisors and then fixes its digit. Thus classes of size $`\le L N^{-\eta}`$ for any fixed $`\eta>0`$ contribute only $`\lesssim L^3 N^{-\eta}`$ triples. Taking $`\eta\to0`$ slowly leaves $`\lesssim1`$ classes of size $`\gtrsim L`$. One of them has $`\gtrsim L^2`$ marked pairs.

Step 9 [uses Step 8]. Put $`E=N^{s_i}`$. From each retained point $`\theta`$ and its class form

```math
\theta'=(\theta+j)/e,\qquad n'=(n+jv)/e.
```

The new width is $`\lesssim1/(WE)`$ and the selected hits still have distinct centers. For each $`e`$, any interval of length $`1/(YWE)`$ contains $`\lesssim1`$ images, since multiplication by $`e`$ returns to the old separated points. Over all $`e`$ it contains $`\lesssim E`$. Select $`\gtrsim N^2 H/L^3`$ new points with this separation, where $`H=R/E`$. At each point we have $`\asymp_*L`$ hits and a directed graph of $`\gtrsim L^2`$ ordered pairs of coprime reduced labels. Content does not increase. Step 6 applies with $`R,W`$ replaced by $`H,WE`$ because $`Y/(WE)\asymp_* H`$.

Step 10 [uses Step 9]. Fix new pools as in Step 2, products denoted $`b`$ and $`[b]<\gamma`$. At one point retain a set $`S`$ of $`\gtrsim L`$ vertices, each with $`\gtrsim L`$ outgoing graph neighbors. For all but a power-small fraction of products, $`\gtrsim L`$ members $`x`$ of $`S`$ have unit original label modulo $`b`$ and $`\gtrsim L`$ outgoing neighbors $`z`$ with $`(D_{xz},b)=1`$, now using the new determinants. Indeed every label and every nonzero determinant loses only a power-small fraction of products by divisors and the pool sizes. Apply averaging first to vertices and to outgoing pairs, deleting vertices losing half their neighbors.

Step 11 [uses Step 10]. Group these retained $`x`$ by $`n'_x/v_x`$ modulo $`b`$. By Cauchy there are $`\gtrsim L^2/b`$ ordered pairs $`x,y`$ of different retained vertices with $`b\mid D_{xy}`$, since $`L/b`$ grows by a power. For each, keep the $`\gtrsim L`$ neighbors $`z`$ just established for $`x`$. They differ from $`y`$, and $`(D_{yz},b)=1`$ by the identity in Step 7. There are $`\asymp_*N^{[b]}`$ products, and each triple identifies its product up to divisors. Thus there are $`\gtrsim L^3`$ distinct triples at this point.

Step 12 [uses Steps 7,9,11]. Over all the new points discard the negligible triples with unequal determinant exponents as in Step 6, again by a slow diagonal. The coprime pair $`x,z`$ ensures record multiplicity $`\lesssim1`$ exactly as in Step 7. This gives the third alternative. The strict drop of scale is $`s_i-\gamma>0`$. No new distribution hypothesis is needed on the shorter records.
