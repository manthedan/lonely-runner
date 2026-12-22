# Wave 60B · Singer projection ranks and common numerators

**Step 1 [scope].** Lift $`S-b`$ modulo $`M`$ to $`V_b\subset[1,M]`$, including $`M`$ for zero, for each integer $`0\le b<M`$. Put $`k=|S|`$ and $`L(V)=\max_t\min_{v\in V}\|vt\|`$ with distance to the nearest integer.
For odd extension degree, any generically finite restriction of a base-field torus homomorphism to the trace locus has just one distinct geometric point in the generic fiber over its image. A separate argument gives $`L(V_b)>C/k`$ for every fixed $`C\ge1`$ outside $`O_C(k\log k)`$ cuts at height $`M\le2k^2`$, even without Sidonicity. Both results await audit.

## BARRIER_W60B_RANK

**Step 2 [Singer coordinates].** Let $`s`$ be a prime power, $`r\ge1`$, $`q=s^r`$, $`F=\mathbb F_s`$, $`E=\mathbb F_{q^3}`$, $`K=\mathbb F_q`$. Take the algebraic torus and trace locus

```math
T=(\operatorname{Res}_{E/F}\mathbb G_m)/(\operatorname{Res}_{K/F}\mathbb G_m),\qquad
D=\{[z]\in T:\operatorname{Tr}_{E/K}(z)=0\}
```

The rational points of $`T`$ are $`E^\times/K^\times`$ by Hilbert 90. Logs relative to a generator give $`M=q^2+q+1`$ and $`D(F)`$ gives a Singer set of size $`k=q+1`$. The kernel of a nonzero trace form is a plane over $`K`$, and trace duality gives all planes by scaling. Changing generator of the cyclic quotient realizes every unit dilation.
Over the algebraic closure, the $`3r`$ embeddings indexed by powers of $`s`$ split into triples $`(i,i+r,i+2r)`$ for $`0\le i<r`$. Each triple is taken up to independent common scaling, giving a two-dimensional torus block. On $`D`$ each block has coordinates $`(1,t,-1-t)`$ with all entries nonzero. Thus $`D`$ is irreducible of dimension $`r`$.

**Step 3 [uses 2, allowed ranks].** Let $`\pi:T\to B`$ be any algebraic torus homomorphism over $`F`$, with image dimension $`d`$ and kernel dimension $`h=2r-d`$. On the rational character space of $`T`$ the cyclic Galois shift has characteristic polynomial

```math
\frac{X^{3r}-1}{X^r-1}=X^{2r}+X^r+1
```

Indeed take the regular permutation representation on embeddings and remove the permutation representation on triple sums. The image of character pullback is invariant of dimension $`d`$ by the integer exponent matrix description of torus maps. There are no real eigenvalues, so $`d`$ is even. For $`r=3`$ this polynomial is cyclotomic $`\Phi_9`$, irreducible over the rationals, so only $`0,6`$ occur.

**Step 4 [uses 2–3, support dimension].** For a subset $`J`$ of the blocks let $`H_J`$ consist of kernel elements equal to identity outside $`J`$. Then

```math
\dim H_J\le h|J|/r
```

Work geometrically with reduced groups. On the identity component of the kernel choose a transcendence basis from the two coordinate ratios per block, which generate its function field. Let $`n_i`$ count the chosen functions in block $`i`$.
Projection onto the complementary blocks has image dimension at least $`\sum_{i\notin J} n_i`$ by independence. All nonempty fibers on the full kernel are translates of $`H_J`$, so $`\dim H_J\le\sum_{i\in J}n_i`$. Galois conjugation rotates blocks transitively and preserves the kernel, so the left side is unchanged on rotating $`J`$. Average the right side over all rotations.

**Step 5 [uses 2–4, dimension and collisions].** In $`D\times D`$ consider pairs with equal projection, stratified by the exact support $`J`$ of their ratio in the kernel. At a prescribed ratio, each identity block leaves one free parameter. A nonidentity block allows at most one pair, since two projective lines given by the trace line and its diagonal translate meet in one point. Only scalar diagonals stabilize the line.
By the fiber dimension theorem the stratum has dimension at most

```math
r-|J|+\dim H_J\le r+(h/r-1)|J|
```

The whole incidence therefore has dimension at most $`\max(r,h)`$. If $`e=\dim\overline{\pi(D)}`$, the incidence dimension is at least $`2r-e`$ by taking the product of two generic fibers over the image. Hence $`e=\min(r,d)`$ and the generic fiber dimension is $`\max(0,r-d)`$.
For $`d>r`$ all nonempty supports give dimension strictly below $`r`$. Their images miss a dense open in the image closure. Thus the generic fiber over the image has just one geometric point, allowing inseparability. Translating $`D`$ does not affect the proof. For odd $`r`$ Step 3 excludes the only remaining rank $`d=r`$.

**Step 6 [uses 2–5, sharpness].** For even $`r`$, norm to $`\mathbb F_{s^{3r/2}}`$ modulo $`\mathbb F_{s^{r/2}}^\times`$ gives rank $`r`$. Pair embeddings differing by $`3r/2`$, thus pairing blocks with cyclically reordered entries. On each ordered pair of trace blocks the output normalizes to $`(1,tw,(1+t)(1+w))`$.
It determines the product and sum of $`t,w`$. On the open set of distinct roots the inverse has two orders, étale by Jacobian determinant $`w-t`$, also in characteristic two. Independent pairs give generic degree $`2^{r/2}`$. This establishes sharpness of the rank obstruction without importing a square-order clearance theorem.

**Step 7 [uses 2–5, odd norms].** For $`3\nmid r`$ the norm to $`\mathbb F_{s^3}`$ takes $`K^\times`$ to $`F^\times`$, since $`3j\bmod r`$ runs through all indices of the conjugates on $`K`$ for $`0\le j<r`$. It gives rank two by surjectivity of the split coordinate products. For $`r>3`$ the generic trace fiber thus has dimension $`r-2`$.
For $`3\mid r`$, $`K`$ contains $`\mathbb F_{s^3}`$. On scalars the norm is the cube of the norm from $`K`$ to that subfield, surjective as an algebraic torus map. The proposed norm modulo $`F^\times`$ does not descend, even on rational points since $`(s^3-1)/\gcd(3,s^3-1)>s-1`$. Dividing by the scalar norm image on rational points leaves only $`\gcd(3,s-1)`$ classes.
In particular for cubes the order-three field automorphism $`z\mapsto z^q`$ preserves the trace line but its norm is trivial in $`T(F)`$. No finite étale cyclic flip of degree three arises this way. The barrier concerns algebraic torus homomorphisms over $`F`$, leaving other maps and discrete exponent tests open.

**Step 7a [uses 2, sharp discrete quotient].** Let $`r`$ be odd and $`1\le j<3r`$. On logs of the canonical trace set consider $`z\mapsto s^j z`$ (conjugate this action by the translation for a cut). A cyclic quotient of order $`H\mid M`$ identifies every point with its mate exactly if $`H\mid G=\gcd(M,s^j-1)`$.
Indeed each nonzero difference occurs exactly once. Multiplying the trace plane by a nonscalar gives a distinct plane by trace duality, intersecting it in a unique projective point. Thus the differences generate the whole group, proving necessity by subtraction. Sufficiency is immediate.
Write $`d=\gcd(3r,j)`$. Since $`M\mid s^{3r}-1`$, we have $`G=\gcd(M,s^d-1)`$. If $`d\mid r`$ this equals $`\gcd(3,s^d-1)`$. Otherwise $`d=3e`$ with $`e\mid r`$ and $`3\nmid r/e`$. Now $`r/e>1`$ is odd and hence at least five. Modulo $`s^{3e}-1`$ the powers $`q,q^2`$ are $`s^e,s^{2e}`$ in some order. Thus $`G=s^{2e}+s^e+1`$, so always $`G\le3q^{2/5}`$. The exponent is attained for $`r=5,j=3`$.
For counts $`m_i`$ of trace points in these $`H`$ residue classes, the difference identity gives $`\sum_i m_i(m_i-1)=M/H-1`$, hence $`\sum_i(m_i-k/H)^2=q(1-1/H)`$. Every class therefore contains $`k/H+O(\sqrt q)\gg q^{3/5}`$ points for large $`q`$. Even a full Frobenius orbit has size at most $`3r\le3\log_2 q`$. Taking $`s`$ prime covers all nonidentity field automorphisms for nonsquare orders, including prime orders.

## THM_W60B_NUMERATORS

**Step 8 [statement].** Fix real $`C\ge1`$. For any sufficiently large $`k`$, any $`k`$-set $`S\subset[1,M]`$ of integers, use primes $`6k/5\le P\le19k/10`$. There are $`\gg_C k`$ integers $`1\le a<2k`$ with the following property, and at least one such $`a`$ is bounded solely in terms of $`C`$.
For all but $`O_C((M+k^2)\log k/k)`$ cuts there are $`\gg_C k/\log k`$ such primes with $`a<P`$ and strict clearance above $`C/k`$ at $`a/P`$. The numerator can be fixed before choosing the cut. The exceptional set may depend on the numerator.

**Step 9 [uses 1,8, fixed lists].** Put $`w=\lceil k/10\rceil`$ and group cuts by $`\lfloor |S\cap[1,b]|/w\rfloor`$. There are $`m\le11`$ nonempty blocks. In block $`i`$ let $`Y_i`$ be the union over its cuts of the lists $`y_b(x)=x+M\mathbf1_{x\le b}`$ for $`x\in S`$. Thus $`V_b+b\subset Y_i`$.
At most $`w-1`$ entries change, so $`|Y_i|\le k+w-1\le11k/10`$. For each prime in the band the holes $`T_i=\mathbb F_P\setminus(Y_i\bmod P)`$ have density at least $`1/12`$.
Put $`R=\lfloor 19C/10\rfloor`$. If $`a<P`$ is positive and $`b+j a^{-1}\in T_i`$ for every $`|j|\le R`$, that cut succeeds. Indeed failure requires $`av\equiv j\bmod P`$ with $`|j|\le CP/k`$ for some speed, contradicting the hole condition. For the actual list and $`|j|\le\lfloor CP/k\rfloor`$ the test is exact.

**Step 10 [uses 9, INPUT_SZEMEREDI, simultaneous steps].** Set $`\gamma=12^{-11}`$. Choose fixed $`N`$ so that any subset of $`[1,N]`$ of density at least $`\gamma/2`$ contains an arithmetic progression of length $`2R+1`$ with positive step. Take $`P>N!`$.
Fix any nonzero $`u\in\mathbb F_P`$. For a uniform tuple $`x\in\mathbb F_P^m`$, the expected fraction of indices $`n\in[1,N]`$ such that $`x_i+nu\in T_i`$ simultaneously for all $`i`$ is $`\prod_i (|T_i|/P)\ge\gamma`$.
Thus at least a fraction $`\gamma/2`$ of origins have a progression of good indices. Pigeonhole its middle index and step $`d`$ among at most $`N^2`$ choices. With $`\eta=\gamma/(2N^2)`$, at least $`\eta P^m`$ origins work for one common choice. Translating to the middle points and projecting to each coordinate gives

```math
\left|\{z\in\mathbb F_P:z+jdu\in T_i\ \text{for all }|j|\le R\}\right|\ge\eta P
  \quad(1\le i\le m)
```

**Step 11 [uses 10, bounded choice].** Take $`a=(du)^{-1}`$ represented in $`[1,P-1]`$. Varying $`u`$ gives at least $`(P-1)/N`$ different working numerators since each has at most $`N`$ preimages. Taking $`u=(N!)^{-1}`$ gives a working integer $`a=N!/d\le N!`$.
There are $`\asymp k/\log k`$ primes in the band by the prime number theorem. Pigeonholing the bounded choices gives one bounded numerator working for $`\gg_C k/\log k`$ primes. Summing all incidences gives $`\gg_C k^2/\log k`$ pairs. Since each numerator works for at most the number of primes, $`\gg_C k`$ numerators work for $`\gg_C k/\log k`$ primes each.

**Step 12 [uses 9–11, large sieve].** Fix any such numerator, its working primes $`\mathcal P`$ and a block $`i`$. For each prime use the center set $`Z_P`$ in Step 10 for that numerator. Let $`A`$ consist of the $`t`$ cuts of this block succeeding for fewer than $`\eta|\mathcal P|/2`$ working primes. Put $`N_P(z)=|\{b\in A:b\equiv z\bmod P\}|`$.
By Step 9 the total deficit $`\sum_{P\in\mathcal P}\sum_{z\in Z_P}(t/P-N_P(z))`$ is at least $`\eta t|\mathcal P|/2`$. By Cauchy–Schwarz with weights $`1/P`$ and orthogonality, writing $`f(x)=\sum_{b\in A}e^{2\pi ibx}`$,

```math
\eta^2 t^2|\mathcal P|/4
  \le\sum_{P\in\mathcal P} P\sum_{z\bmod P}(N_P(z)-t/P)^2
  =\sum_{P\in\mathcal P}\sum_{j=1}^{P-1}|f(j/P)|^2
  \le (4k^2+4\pi M)t
```

Indeed the distinct reduced fractions are separated on the circle by at least $`1/(4k^2)`$. On the centered interval of this length each sampled square is bounded by its average plus the integral of $`2|ff'|`$. Sum over disjoint interiors and use Parseval with $`\|f'\|_2\le2\pi M\sqrt t`$. This bounds $`t`$ as in Step 8. Sum over the at most eleven blocks.

**Step 13 [uses 2,8–12, consequences and limits].** At $`M\le2k^2`$ this gives $`O_C(k\log k)`$ exceptions for any set, hence for ordinary dense Sidon sets and every unit dilation of every Singer order. The estimate allows a choice of numerator and does not bound failures of reciprocals alone.
For arbitrary sets the exponent one is necessary in this band, up to the logarithm. Take $`10\mid k`$, $`M=k^2`$, $`S=[6k/5,6k/5+k-1]`$ in integers. For sufficiently large such $`k`$, every $`0\le b<k/4`$ has speed $`P`$ for every prime in the band since $`P+b\in S`$. These sets are not Sidon. Uniform clearance on individual nonsquare Singer cuts and general Sidon LRC remain open.

**Step 14 [finite replay only].** Construct fields by checking a full nonzero power cycle. For $`q=8,27`$ the projective moduli are $`73,757`$. The trace points have respectively three and nine orbits of length three, with respectively zero and one fixed point. Scalar norms exhaust the subfield units in both cases.
For each unit dilation normalize by the lexicographically least translate containing zero, then take every cut per distinct key. A nonzero period would repeat a difference, impossible by the checked difference counts. Test all numerators up to sign by the exact inverse criterion of Step 9 with $`C=1`$.
Among $`584,63588`$ respective distinct lifts, $`104,1246`$ fail the band. Every lift at both orders and at every prime order from $`7`$ through $`31`$ succeeds for some prime $`P<4k`$. At order $`5`$ exactly three of $`310`$ fail that cutoff and all three succeed at $`29`$ or $`31`$. At order $`32`$ the seven classes fixed by the quotient action of $`z\mapsto8z`$ have counts $`0,5,5,6,5,6,6`$ in residue order for the chosen generator. The replay also checks block ratios, square flips, support counting, simultaneous progression steps, rank partitions and integer variance identities. These checks do not prove the asymptotic statements.
