# Wave 43D — Sublinear order by counting relation lattices

For distinct positive integer speeds write $`L=\max_t\min_v\|vt\|`$ on the unit circle and $`p_N`$ for the measure with minimum strictly above $`1/N`$. A $`B_h`$ set has unique unordered length-$`h`$ sums with repetitions.

## 1. A power saving in the order

Put $`e=10^{-90}`$. For **all sufficiently large** $`k`$, every size-$`k`$ $`B_h`$ set with $`h\ge k^{1-e}`$ has **$`p_k>1/25`$**, hence strict LRC. The exponent saving is small. The key is to count whole rational spans of short relations, charging each by a reciprocal determinant.

Use cutoff $`T=k^{1-2e}`$. While a nonzero integer relation of support at most five and maximum absolute coefficient at most $`T`$ exists, remove its support. Orient each relation to have nonnegative coefficient total.
Among the first $`m=\lceil 10\log k\rceil`$ relations, subset totals lie in $`[0,5mT]`$. We have $`5mT\le h`$ eventually. Then $`2^m>5mT+1`$ forces a collision, impossible since subtraction gives a nonzero balanced relation by disjointness and each side pads to length $`h`$. Thus only $`O(\log k)`$ speeds are removed. Denote the remainder by $`A`$.

## 2. Counting on ordered distinct tuples

Set $`H=10^{10}k`$. On each ordered distinct $`s`$-tuple from $`A`$, $`1\le s\le5`$, count nonzero integer relations in the box $`[-H,H]^s`$. We show that their average is eventually below $`10^{-10}`$.

For positive rank $`r`$ let $`W`$ be their real span. Use a lattice basis of $`W\cap\mathbb Z^s`$ as rows and choose $`r`$ pivot columns maximizing absolute minor $`n`$. Projection to them is injective with image lattice of index $`n`$. Every other coordinate is a linear form in pivot coordinates with coefficients bounded by one by Cramer's rule. Thus the pivot speeds satisfy

```math
n v_i=\sum_{j\text{ nonpivot}} c_{ij} v_j,\qquad c_{ij}\in\mathbb Z,\quad |c_{ij}|\le n.
```

Indeed invert the pivot block in the basis equations. Independent box rows give $`n\le r!H^r=:X`$ since their minor is a nonzero multiple of $`n`$. Pivot integer points in $`[0,T/r]^r`$ are distinct modulo the image lattice by the lift bound and deletion. Hence $`n\ge (T/r)^r\ge Y=k^{r(1-3e)}`$ eventually.
The box count is at most $`(11H)^r/n`$. The projected independent rows generate a sublattice whose half-open fundamental parallelepiped lies in $`[-rH,rH]^r`$. In each coset pack translates based at the counted points in the enlarged cube and sum over cosets (index equals the ratio of covolumes).

Fix the nonpivot speeds and pivot positions. Write $`n=bd`$ with $`d\le k^{1/50}`$. For any one $`b`$, **fewer than 100** different speeds can occur as pivots over all such choices. Otherwise choose 100 and one representation each. Multiply all their equations after division by $`d`$ by the product of their 100 denominators, at most $`k^{2}`$. Thus after a common scaling the speeds have integer coefficient vectors on the fixed nonpivots of height at most $`k^{2}b\le k^{8}`$. Multisets taking each speed zero through $`\lfloor\sqrt k\rfloor`$ times yield more than $`k^{50}`$ choices but at most $`(3k^{9})^5`$ vectors. Include the length as another coordinate with at most $`k^2`$ choices. A collision contradicts padding since $`100\sqrt k\le h`$. Thus each $`b`$ costs at most $`100^r`$ ordered pivot lists.

Choose $`d`$ by stripping prime factors at most $`z=k^{1/100}`$ until their product reaches $`z`$ or no such prime remains. In the first case $`b\le X/z`$, so the sum of reciprocal determinants per fixed nonpivot list is at most $`100^r X/(zY)=o(1)`$. Otherwise $`b`$ is rough (all prime factors above $`z`$). Those below $`Y/k^e`$ cost at most $`100^r k^{-e}`$. The rest cost at most $`100^r`$ times their harmonic sum.

For $`Y/k^e\le x\le X`$, the rough count up to $`x`$ is at most $`10^6 x/\log k`$ eventually. Indeed remove a largest prime and sum the prime bound $`\pi(u)\le 10u/\log u`$ at $`u=x/m\ge z`$ over rough remainders $`m\le x/z`$, adding one for unity. The prime bound follows by bounding primes in $`(a,2a]`$ via $`\binom{2a}a\le4^a`$ and summing dyadically above $`\sqrt u`$ (round endpoints up, costing at most one per interval). The rough harmonic sum up to $`x`$ is at most $`(1+\log(xz))/\log z<800`$, by multiplying by the harmonic sum through $`z`$ and using unique factorization. Partial summation therefore bounds the required harmonic sum by

```math
10^6(1+\log(Xk^e/Y))/\log k < 2\cdot10^7 e
```

eventually. Summing over pivot sets and at most $`k^{s-r}`$ nonpivot lists, dividing by at least $`k^s/2`$ tuples, gives the claimed average since

```math
2\cdot32\cdot100^5(11\cdot10^{10})^5\cdot 3\cdot10^7 e <10^{-10}.
```

## 3. Conversion to circle measure

Take closed hit arcs of radius $`1/k`$ with arbitrary centers. For each tuple average the joint time probability after independently shifting centers with density
$`K(x)=|\sum_{j=0}^{H-1}\exp(2\pi i jx)|^2/H`$.
This has integral one and tail beyond $`a=10^{-5}/k`$ at most $`1/(2Ha)=5\cdot10^{-6}`$ by the sine chord. For radii $`1/k\pm a`$ the shifted joint probability averaged over tuples differs from $`(2/k\pm2a)^s`$ by at most $`10^{-10}`$ times this quantity. Expand the convolutions, whose coefficients are bounded by arc length, and use §2 for all nonconstant surviving terms.

Write $`q=2/k`$. Enlarging and restricting shifts to the good event gives an upper bound for the original tuple average of
$`q^s(1+10^{-5})^5(1+10^{-10})/(1-25\cdot10^{-6})<1.0001q^s`$.
Shrinking gives a lower bound of
$`q^s((1-10^{-5})^5(1-10^{-10})-25\cdot10^{-6}\cdot1.0001)>0.9999q^s`$
by applying the uniform upper bound to each bad shift vector (smaller arcs only decrease hits).
Odd Bonferroni through five on $`A`$ gives limiting lower bound $`\sum_{j=0}^5(-2)^j/j!-10^{-4}\exp(2)>1/25`$. Restoring deleted runners costs only $`O((\log k)/k)`$.

## 4. Cyclic translates

For a cyclic Sidon set of size $`k\ge2`$ modulo $`M`$ (distinct directed nonzero differences), take all $`M`$ translations in positive representatives through $`M`$. With circular gaps $`g_i`$, exactly $`\sum_i(g_i-D)_+`$ translations have least speed above integer $`D\ge0`$, by enumerating cuts. Each has $`L\ge (D+1)/(M+D+1)`$ at time $`1/(M+D+1)`$.
The gaps are distinct by Sidonicity. At $`D=\lfloor M/k\rfloor`$ this proves strict LRC for at least $`\lfloor k^2/4\rfloor/2`$ translations, since twice the excess dominates the sum of absolute deviations from $`D`$, minimized by consecutive integers around it. More generally increasing the cutoff by $`u`$ loses at most $`ku`$ cuts. Thus for $`M\sim k^2`$ a fraction at least $`1/8-o(1)`$ qualifies, including Singer, Bose and Ruzsa families. The same cut test applies without distinct gaps using the actual excess.

## 5. Obstructions and diagnostics

Even at prime modulus 31 the Singer translate $`\{6,8,9,14,26,30\}`$ has 12 unit dilations with one hit and 18 with two at radius $`1/7`$, no empty window. Its clearance is $`3/10`$ and $`p_7=425/3822`$. Translating back by seven gives six empty unit windows. Both have identical character magnitudes by translation (squared magnitude five off zero by summing the differences). Thus even all magnitude data cannot determine the unshifted histogram. In a Fourier second moment the cross terms count $`av=bw\pmod M`$ by orthogonality over all residues and cannot simply be discarded. For composite moduli even nonzero factors can multiply to zero.

For ordinary Sidon sets the powers of two have unique unordered pair sums by binary expansion, yet every consecutive triple satisfies $`2v-3w+z=0`$. More sharply, for speeds bounded by $`M`$ the hit count at radius $`1/(k+1)`$ has falling factorial moment of order $`j`$ at least $`2(k)_j/((k+1)M)`$ from the common arc around zero. At quadratic height the third moment contribution alone tends to two when $`M\sim k^2`$, and the fourth diverges. Thus raw Poisson approximation through five fails there.

The replay prints family, size, exact clearance, witness and exact strict measure, then unit histograms for Singer and its shift by minus one. It uses polynomial quotient power logs, projective span of one and the generator for Singer, affine line for Bose, both shifted by one, and the primitive-root congruence for Ruzsa. It checks differences directly. A maximum of the piecewise linear minimum needs opposite slopes, hence denominator dividing a sum of two speeds allowing repetition. The oracle merges forbidden intervals for the measure.
At sizes 33, 32, 30 and 25 respectively the sampled Singer, Bose, Ruzsa and greedy clearances are $`82/599,73/606,11/86,26/193`$. These data do not determine an asymptotic scale.

Strict clearance for every Singer representative, arbitrary dense Sidon sets or general Fourier-uniform sets at quadratic height, and LRC for arbitrary Sidon sets or orders as low as square root remain open here.
