# Three strict times at an arbitrary dilation with arbitrary replacements

Here $`n`$ **includes the observer**, and $`\mathbb T`$ has probability length. No bound on the heights, denominators, common divisor or additive relations of inserted speeds. The central step is to find a set of rational intervals on which almost all points clear, with a uniform Fourier estimate even when the allowed lifts are restricted. An estimate of the total length of the safe set would not suffice.

**Step 1. Statement and relation to previous work.** Let $`V`$ be a set of distinct positive integer speeds, $`g`$ any positive integer, and
$`r=|g[1,n-1]\setminus V|,\quad \ell=|V\setminus g[1,n-1]|,\qquad A=\{t\in\mathbb T:\|vt\|>1/n\ \text{for all }v\in V\}.`$
For each fixed $`0<\beta<1/10`$ and $`0<\kappa<1`$ there are ineffective constants $`c,\rho,\xi>0`$ (with $`\rho`$ shrinking as $`\beta\to 0`$) and an ineffective threshold $`n_0=n_0(\beta,\kappa)`$ such that for all $`n\ge n_0`$, if

```math
n^\kappa\le r\le \rho n,\qquad \ell\le(1+\xi)r, \tag{1}
```

there is a measurable $`S`$ with

```math
|S|\ge c(r/n)^2,\quad |S\setminus A|\le\beta|S|,\qquad \sup_{k\in\mathbb Z\setminus\{0\}}|\widehat{1_S}(k)| \le n^{o(1)}r^{3/4}/n. \tag{2}
```

The exponent error is uniform in the lists and the dilation, for the fixed parameters. In particular for each fixed $`\kappa>12/13`$, $`\kappa<1`$, (1) with suitable constants implies

```math
\inf_x(1_A*1_A*1_A)(x)\gg_\kappa (r/n)^6. \tag{3}
```

Under the hypotheses of (3) (fixed $`12/13<\kappa<1`$, $`n\ge n_0(\kappa)\ge 6`$, $`n^\kappa\le r\le\rho(\kappa)n`$), in an ordinary race of $`|V|=n-1`$ movers (where automatically $`\ell=r`$) **every** deletion rejects at six terms in `OBJ_S9_SIX_TERM_SYSTEM` ($`h=\min(6,n)=6`$). This concerns the given race. For example it includes $`r=\lfloor n/\log n\rfloor`$ with arbitrary replacements, and all $`r`$ between any fixed small positive fraction and $`\rho`$ times $`n`$.

The starting estimates and the final sieve are adapted from Quadratic isolation, Steps 2–10. That result gives length for much smaller $`r`$. Here the conclusion is a structured subset estimate followed by a sum at each individual target. We use only elementary arguments below. The inverse-residue estimate follows the earlier proof, Steps 5–7. The reduction to triple sums follows the rational interval argument, W7, whose escape assumption is absent here. Neither its outside convolution input nor a previous Lonely Runner claim is needed.

**Step 2. Intervals and their Fourier estimate.** For each missing $`q=n-d`$ choose at most one of the following families. Use integers $`d\le F<n`$ in one interval, coprime to $`q`$ and to a fixed integer $`P`$ (possibly 1). Choose $`x`$ in a common open subinterval $`I_q`$ of $`(0,1)`$ for this $`q`$. Include
$`t=(U+x/n)/(gq),\qquad U\pmod{gq},\qquad UF\equiv-1\pmod q .`$
Require also $`b\nmid U`$ for some list of restrictions, meaning this inequality holds for **every** $`b`$ on the list, where $`b>1`$ divides $`g`$ and is coprime to $`q`$. The list can depend arbitrarily on $`q`$. The intervals have disjoint interiors since different base fractions of orders $`q,q'`$ have separation at least $`1/(qq')`$ in $`gt`$, the shifts are positive and smaller than $`1/(nq)`$, and the $`F`$ give distinct residues. We use $`q\ge2`$ only.

Write $`S`$ for any such union. For $`k\ne0`$, reduce $`k/g=c_0/h`$ with $`h>0`$. If $`|k|/g>n^4`$, summing the bound $`1/|k|`$ per physical interval costs $`O(n^{-2})`$. Otherwise for the contribution at $`q`$ put $`D`$ equal to the lcm of the restricted divisors (1 for no restriction). Each allowed set of residues is periodic modulo $`Dq`$, so a nonzero contribution requires $`g/D\mid k`$, equivalently $`h\mid D`$. Then $`(h,q)=1`$. The character on $`U`$ has order dividing $`hq`$ and equals
$`e_q(c_0\bar h\, U)\ e_h(c_0\bar q\, U),\qquad e_m(y)=\exp(2\pi i y/m),`$
up to the sign convention for Fourier coefficients. Bars denote inverses in the indicated modulus. The two factors separate over residues modulo $`q,D`$. The normalized Fourier coefficient of the restriction on $`\mathbb Z/D`$ at this character of order $`h`$ has modulus at most $`\varphi(h)^{-1/2}`$ by Parseval. Indeed the indicator is invariant under all units, and the orbit has $`\varphi(h)`$ members by lifting units. We interpret the character at modulus 1 as constant. Thus the contribution in absolute value is at most

```math
\frac{1}{nq\sqrt{\varphi(h)}} \left|\sum_{F} e_q(-c_0\bar h\, F^{-1})\right|. \tag{4}
```

This includes the normalization of the $`g`$ lifts and the common integral in $`x`$. In particular if $`h>n^4`$ the total is $`O(n^{-2+o(1)})`$ by $`\varphi(h)=h^{1-o(1)}`$. Otherwise $`|c_0|\le n^8`$.

**Step 3. Inverse residues.** For $`K(u,v)=\sum_{a\bmod q,\ (a,q)=1}e_q(ua+v/a)`$, the fourth moment summed over both frequencies counts $`q^2`$ times the number of unit quadruples with equal sums and equal sums of inverses. On eliminating the fourth variable these conditions imply
$`(a+b)(a-c)(b-c)=0\bmod q.`$
The three linear factors define a map with fibers of size at most two, by solving for $`2c`$ then $`a,b`$. Cover a zero product by all factorizations $`q=q_1q_2q_3`$ with $`q_i`$ dividing factor $`i`$. Each gives at most $`q^2`$ triples of factor values. There are at most $`\tau(q)^2`$ such factorizations. All $`(zu,z^{-1}v)`$ for unit $`z`$ give the same sum, with orbit size $`\varphi(q/(q,u,v))`$. It follows that
$`|K(u,v)|\le q^{3/4+o(1)} (q,v)^{1/4}.`$
Here $`\tau(q)=q^{o(1)}`$ follows by bounding each exponent plus one by an arbitrarily small fixed power of the prime power for large primes, with bounded losses for the remaining primes. Also $`q/\varphi(q)\le\tau(q)`$.

Use inclusion-exclusion on the fixed divisors of $`P`$. A divisor not coprime to $`q`$ contributes nothing. For any other divisor $`l`$ put $`F=l j`$ and complete the consecutive interval of $`j`$ (of length at most $`q`$, since $`d\le F<n`$) modulo $`q`$. Its normalized Fourier coefficients have absolute sum $`O(\log(2q))`$ by geometric summation. The inverse frequency in (4) has gcd $`(q,c_0)`$ with $`q`$, unchanged by the units. Thus (4) costs at most
$`\frac{n^{o(1)}}{n}\left(\frac{(q,c_0)}q\right)^{1/4}.`$
For each exact gcd $`e\mid |c_0|`$, the distinct $`q/e`$ are positive integers, so the sum of their inverse fourth roots is at most $`\sum_{j=1}^r j^{-1/4}\ll r^{3/4}`$. There are $`n^{o(1)}`$ divisors to try. This proves the Fourier bound for every allowed union, uniformly for bounded $`P`$.

**Step 4. What each insertion costs.** We now construct such a union. For the retained speeds $`gw`$ it suffices that $`xF<d`$, and $`x>1/2`$ when $`q\le n/2`$. Indeed any multiple of $`q`$ still present has multiplier at least two, and its shifted distance clears for $`q\ge2`$. For a nonmultiple only residue $`-1\bmod q`$ can threaten on a positive shift, and then $`w\le F`$ by the chosen range. This proves strict clearance away from endpoints.

Write an insertion divided by $`g`$ as $`w=a/b`$ in lowest terms, $`b\mid g`$. A hit requires

```math
aU\equiv-e\bmod bq,\qquad |a x-ne|\le bq \tag{5}
```

for some integer $`e`$. In $`0<x<C\le1`$, with length summed over all eligible $`U`$ and **divided by $`g`$**, the cost from $`e\ne0`$ is at most $`6qC/n`$. Indeed $`e`$ is a multiple of $`j=(a,q)`$, with at most $`2(a C+bq)/(nj)`$ nonzero choices and at most $`gj/b`$ values of $`U`$ per choice. Each costs at most $`\min(C,2bq/a)`$. Multiply and split at $`a C=2bq`$.

For zero we need $`a=lq,\ b\mid U,\ lx\le b`$. Only use $`x>d/(2n)`$. On each order $`q`$ impose the restrictions $`b\nmid U`$ for all nonintegral insertions $`a=lq`$ with $`ld<2bn`$. They are eligible in Step 2. Let $`H_q`$ sum $`1/b`$ for these incidences. Each nonintegral insertion adds at most 2 over all $`q`$, since $`0<ln-a<2bn`$. At each eligible $`F`$ at least a fraction $`\exp(-2H_q)`$ of the lifts survive these restrictions. Indeed $`U\bmod D`$ is uniform, the prime valuations are independent and the events $`b\nmid U`$ are decreasing in them. Their joint probability dominates the product by successive conditioning, using nonnegative covariance of two decreasing functions of one variable (multiply their differences at two independent draws). Use $`1-1/b\ge\exp(-2/b)`$.

For our choices integral zero hits will be excluded separately. Let $`M_q`$ be the number of admissible $`F`$ times $`|I_q|`$. Thus the physical length contributed to $`S`$ is at least $`M_q\exp(-2H_q)/(nq)`$. If only $`R`$ insertions can interfere at nonzero $`e`$, the fraction lost there is at most

```math
\frac{6R q C}{n M_q\exp(-2H_q)}. \tag{6}
```

**Step 5. Choosing enough intervals.** Fix $`\beta,\kappa`$. Suppose there are no constants $`c,\rho,\xi`$ giving the construction with a bounded sieve parameter $`P`$. By diagonalization choose $`n\to\infty`$ with $`n^\kappa\le r=o(n)`$, $`\ell\le r+o(r)`$ on which no such construction with **any fixed** $`P`$ achieves a fixed positive multiple of $`(r/n)^2`$ and loss fraction at most $`\beta`$, even along a subsequence. Precisely, at stage $`i`$ demand failure with $`P\le i`$, $`c=\rho=\xi=1/i`$, and $`n`$ large. We can discard the single hole at $`q=1`$ from the tests.

Use $`b_*(q)=q/\varphi(q)`$. On intervals of positive integers $`q\le n`$ of length $`Y`$,
$`\sum b_*(q)^2\ll Y+n^{o(1)} .`$
Indeed expand into squarefree divisor indicators with weights $`\prod_{p\mid j}((1-1/p)^{-2}-1)`$. Their sum with factor $`1/j`$ is bounded by a convergent Euler product, and their unweighted sum over $`j\le n`$ is at most $`\prod_{p\le n}(1-1/p)^{-2}=n^{o(1)}`$. For the latter take exponent $`1+1/\log n`$ in the zeta series bounded by $`1+\log n`$ to see $`\sum_{p\le n}1/p\ll\log\log n`$. Also, for all $`q\le n`$ every interval of length $`Y`$ has $`Y/b_*(q)+O(n^{o(1)})`$ integers coprime to $`q`$ by inclusion-exclusion. This works with $`qP`$ in place of $`q`$ for fixed $`P`$.

For later use, for fixed $`T>0`$, $`B\ge1`$, the count of $`q`$ with $`d=n-q\le T r b_*(q)`$ and $`b_*(q)\ge B`$ is

```math
O(Tr/B)+o(r). \tag{7}
```

Indeed split $`b_*`$ into ranges $`[2^jB,2^{j+1}B)`$ and apply the local second moment in the last $`2^{j+1}BTr`$ positions. The absolute constant in $`O(Tr/B)`$ is independent of $`T,B`$. The error is harmless since $`r\ge n^\kappa`$.

**Step 6. Unpaired holes.** Pair each missing $`q`$ to the least $`k\ge2`$ for which $`gkq`$ was inserted and $`kd<n/2`$, if such a $`k`$ exists. This pairing is injective since $`(k-1/2)n<kq<kn`$. Write $`u`$ for the number unpaired. There are at most $`u+o(r)`$ nonintegral insertions, so $`\sum H_q\le2u+o(r)`$ by Step 4. If $`u\gg r`$ on a subsequence, there are $`\gg r`$ unpaired holes with $`H_q\le4`$. We may impose
$`b_*(q)\le \theta n/r,\qquad d/b_*(q)\ge c_1 r`$
for arbitrarily small fixed $`\theta>0`$ and sufficiently small fixed $`c_1>0`$. The first discards $`O_\theta(r^2/n)+o(r)`$ by Step 5. The second discards $`O(c_1r)+o(r)`$ by (7).

For $`q\le n/3`$ use $`d\le F<n`$, $`1/2<x<2/3`$. Then $`M_q=q/(6b_*(q))`$, and there is no integral zero hit since any inserted multiple has multiplier at least two. The retained chart clears, $`x>d/(2n)`$ and the length contribution is $`\gg r/n^2`$. For $`q>n/3`$ put $`Y=\max(2d,n/2)`$, take $`d\le F<3Y/4`$ and $`d/Y<x<4d/(3Y)`$. The range of $`F`$ has length at least $`n/8`$ and ends at most at $`n`$. The inequalities in Step 4 hold. Any integral multiple $`lq`$ inserted satisfies $`ld\ge Y`$ by nonpairing and $`l\ge2`$, excluding zero hits. Now $`M_q\gg d/b_*(q)`$, again giving length $`\gg r/n^2`$. In each case take $`C=\sup I_q`$ and $`R=\ell`$. The loss in (6) is $`O(r b_*(q)/n)`$ with an absolute constant. Choose $`\theta`$ small depending on $`\beta`$. The union for these holes with $`P=1`$ contradicts Step 5. Thus $`u=o(r)`$.

**Step 7. Large multipliers and distant omissions.** There are $`r-o(r)`$ paired holes with $`H_q\le1`$. For any fixed integer $`K\ge2`$, set $`m=\min(k,K)`$ and take
$`d<F<3md/4,\qquad 1/m<x<4/(3m).`$
Here $`q>3n/4`$ and $`md<n/2`$. The test lies in Step 4, and any smaller integral multiplier than $`k`$ is absent. Ignore $`d<r/K`$ for this test. With $`P=1`$, Step 5 gives $`M_q\gg d/b_*(q)`$ with an absolute lower constant for large $`n`$, since $`3md/4-d\ge md/4`$. From (6) with $`C=4/(3m)`$ and $`R=\ell`$, all holes with
$`md>A_0 r b_*(q)`$
have loss at most $`\beta`$ for sufficiently large fixed $`A_0=A_0(\beta)`$ independent of $`K`$. Each contributes length $`\gg_\beta r/(Kn^2)`$, so there are only $`o_K(r)`$ such holes.

Consequently, except for $`O_\beta(r/K)+o_K(r)`$ holes, we have a pair satisfying

```math
H_q\le1,\qquad k\le K,\qquad kd\le A_0Kr. \tag{8}
```

In fact $`d<r/K`$ costs at most $`r/K`$, $`b_*(q)>K`$ on the remaining range costs $`O(A_0r/K)+o(r)`$ by (7), and $`m=K`$ there forces $`d\le A_0r b_*(q)/K`$, of the same cost. The constants in the leading error do not grow with $`K`$.

**Step 8. A common sieve.** Choose a fixed $`B_0`$ large depending on $`\beta`$. Using (8) with $`K=B_0`$ gives at least $`r/2`$ holes satisfying (8) with this $`B_0`$ and also $`d\ge r/4`$, $`b_*(q)\le B_0`$, for all large $`n`$. For the last restriction use the counting argument in Step 7. On these holes take
$`d<F<5d/4,\qquad 2/3<x<3/4,\qquad P=\prod_{p\le K}p`$
for a larger fixed $`K`$. The test still lies in Step 4 with no integral zero hit. By Step 5,
$`M_q\gg_{B_0} r \prod_{p\le K}(1-1/p)\gg_{B_0} r/\sqrt K`$
for large $`n`$. The second bound follows on including 2 and all odd integers at least 3 through $`K`$ in the product and summing logarithms. Thus the lower bound on physical length per hole is $`\gg_{B_0} r/(n^2\sqrt K)`$.

No insertion of the form $`gk'(n-d')`$ from (8) with parameter $`K`$ can hit. Indeed (5) forces $`e>0`$ since $`k'\ge2,\ n-d'>3n/4`$ and $`x>2/3`$. It also forces $`e\le K+1`$ and
$`eF\equiv k'(d-d')\pmod q.`$
As $`F,d=O_{B_0}(r)`$ and $`k'd'\le A_0Kr`$, this is an equality for sufficiently large $`n`$. It implies $`0<e<k'`$ since $`F>d`$, but $`(k',F)=1`$ forces $`k'\mid e`$. This contradiction leaves only $`R=O_\beta(r/K)+o_K(r)`$ insertions by injectivity, (8) and $`\ell\le r+o(r)`$. The fraction lost in (6) is $`O_{\beta,B_0}(1/\sqrt K)+o_K(1)`$. Choose $`K`$ sufficiently large and then $`n`$ large. The union contradicts Step 5 and proves (2).

**Step 9. All targets, and a separate consequence for arbitrary observations.** Put $`s=|S|`$, $`B=S\setminus A`$, and $`E=\sup_{k\ne0}|\widehat{1_S}(k)|`$. For either $`T=S`$ or $`T=B`$,
$`\|1_T*1_S*1_S-|T|s^2\|_\infty\le E\sqrt{|T|s}\le Es`$
by factoring one nonzero Fourier coefficient and using Parseval on the other two factors. These convolutions are continuous by translation continuity in $`L^2`$, and their Fourier expansions converge absolutely, so this holds pointwise. Hence by a union bound on the three positions
$`1_A^{*3}(x)\ge(1-3\beta)s^3-4Es .`$
For $`\kappa>12/13`$ we have $`E/s^2\ll n^{3+o(1)}r^{-13/4}=o(1)`$, proving (3). The same argument works with different dilations, even three different lists obeying (1) at common $`n,r`$ and fixed constants, since the two other $`L^2`$ norms can be kept separate and for a lost position one can take the Fourier bound on either untouched factor.

To see directly why every deletion $`v\in V`$ rejects (for $`|V|=n-1`$ and $`n\ge 6`$, so $`h=\min(6,n)=6`$ and $`V\setminus\{v\}\ne\emptyset`$), suppose its component labels exist on the closed set $`K_v=\{t\in[0,1]:\|wt\|\ge 1/n\ \forall w\in V\setminus\{v\}\}`$. Thus $`A\subset K_v\subset(0,1)`$ and $`K_v+K_v+K_v=\mathbb T`$. Since $`K_v`$ has finitely many closed connected components (including any zero-width singleton components) and misses the seam, each component is clopen in $`K_v`$, so $`f(t)=t-a_{C(t)}`$ ($`0<t<1`$) is continuous on $`K_v`$. Reflection gives $`f(1-t)=-f(t)`$. The sum of $`f`$ on triples depends only on their sum modulo one by six terms. It therefore descends to a continuous real function on the circle, since the continuous surjection $`K_v^3\to\mathbb T`$ is closed by compactness. The identity modulo one minus this function takes only finitely many values, the sums of three labels modulo one, and is constant by connectedness. This would give a continuous lift of the identity to the real line, contradicted by following one period. This uses the exact rows, with repetitions and singleton components as in Sprint 9, Steps 1–3.

A second threshold uses (2) directly. For each fixed $`\kappa>4/5`$ and $`\epsilon>0`$, choose $`\beta<\min(1/10,\epsilon/4)`$. For every integer $`u\ge1`$ and every circular arc $`J`$ of length $`\ge\epsilon`$,
$`|\{t\in A:ut\in J\}|\gg_{\epsilon,\kappa}(r/n)^2 .`$
Indeed $`E/s\ll n^{1+o(1)}r^{-5/4}=o(1)`$. Place a translate of a triangular function of base $`\epsilon`$ and height 1 inside $`J`$, ignoring the vacuous case $`\epsilon>1`$. Its Fourier series has absolute sum 1 since the centered triangle is a normalized self-convolution of an interval and has nonnegative coefficients. Integrating against $`1_S`$ at frequency $`u`$ gives at least $`s\epsilon/2-E`$. Subtract $`|B|`$. This permits a prescribed target arc of positive length for an additional speed, with all original speeds retained. The constants in (1) can depend on the target arc length, but not on the speed or location of the arc.

**Step 10. A genuine obstruction for sparse changes.** For $`1\le r<n/4`$ take $`g=1`$ and
$`V=[1,n-1-r]\cup\{2q:n-r\le q<n\}.`$
For any $`t\in A`$ two of $`0,t,\ldots,(n-1)t`$ are at distance at most $`1/n`$ by summing gaps. Their index difference must be a missing $`q=n-d`$. Reduce the nearest fraction first. Its reduced denominator is still missing and hence exceeds $`n/2`$, so no reduction was possible. Up to reflection $`t=(U+x/n)/q`$ with $`(U,q)=1`$ and $`1/2<x\le1`$, by speed $`2q`$. Take $`1\le F<q`$ with $`UF=-1\bmod q`$. If $`F`$ is retained then its strict clearance implies $`xF<d`$ and $`F<2r`$. Otherwise $`F`$ is one of the $`r`$ holes. There are at most $`3r`$ possible numerators per $`q`$ up to reflection. Thus $`A`$ is covered by at most $`6r^2`$ intervals of length at most $`1/(n(n-r))`$, and
$`|A+A+A|\le 648r^6/(n(n-r)).`$
In particular $`r\to\infty`$ with $`r=o(n^{1/3})`$ does not suffice for the strict conclusion. This is an obstruction to the triple-sum route. It says nothing adverse about rejection of a deletion on its **closed** set. It leaves the range between these powers unresolved.

The same cover shows (2) has the right scale of length in general. The lower bound (3) has the corresponding order because the integral of the triple convolution is $`|A|^3`$. For this last observation about the upper bound $`O((r/n)^6)`$ on the infimum, take the same lists in the range of (3). No claim of sharpness is made about the exponent $`12/13`$.
