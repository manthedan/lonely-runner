# Minimizing carries in every integer base

**AI-assisted preprint for independent review, 17 December 2026.** In base $`m`$ choose any representatives of the residues modulo $`m`$ in $`\mathbb Z/m^2`$. The least possible probability of a carry when adding two independent uniform digits is

```math
\frac{\lfloor m^2/4\rfloor}{m^2}.
```

We prove the result with three independently chosen systems of digits, determine all cases of equality, and extend it to every cyclic group with this quotient. The argument for odd $`m`$ works because the centers of optimal smaller addition tables must add exactly. Counting errors in the table of centers gives precisely the extra term needed for the next base.

## 1. The result and its context

Let $`m\mid q`$, $`m\ge2`$, $`G=\mathbb Z/q`$. Call a complete set of representatives of the classes modulo $`m`$ in $`G`$ a digit set. For three digit sets put

```math
L(A,B;C)=\#\{(a,b)\in A\times B:a+b\notin C\},
  \qquad f(m)=\lfloor m^2/4\rfloor.
```

In the usual modular problem $`q=m^2`$ and $`A=B=C`$. A carry is needed exactly when the sum in $`G`$ differs from the chosen digit of its residue. We count ordered pairs, including repetitions.

**Theorem 1.** Suppose $`m\operatorname{rad}(m)\mid q`$, where $`\operatorname{rad}(m)`$ is the product of the distinct prime divisors of $`m`$. Then

```math
L(A,B;C)\ge f(m). \tag{1}
```

Equality holds exactly for the following sets, using integer index intervals and arithmetic in $`G`$:

```math
\begin{aligned}
  A&=a_0+e[0,m-1],                 & B&=b_0+e[0,m-1],\\
  C&=a_0+b_0+e[s,s+m-1],          &
  s&\in\{\lfloor(m-1)/2\rfloor,\lceil(m-1)/2\rceil\},
\end{aligned}
```

where $`\gcd(e,m)=1`$. For odd $`m`$ this says that all three progressions have a common step and the input centers sum to the output center.

For a single digit system modulo $`m^2`$, take $`A=B=C`$. At odd $`m`$ the minimizers are exactly the unit multiples of $`[-(m-1)/2,(m-1)/2]`$. At even $`m`$ they are the unit multiples of $`[-m/2+1,m/2]`$, allowing negation. Indeed the start of a length-$`m`$ interval in a fixed direction is unique since the order of the step exceeds $`m`$. Equality of the three sets in the displayed description therefore gives $`a_0=b_0=-es`$.

**Theorem 2.** For any $`m\mid q`$ write

```math
d=\prod_{\substack{p\mid m\\v_p(q)>v_p(m)}}p^{v_p(m)},\qquad h=m/d.
```

Then the minimum of $`L`$ is $`h^2 f(d)`$, also when one requires a single digit system. The equality cases are given in Section 6.

[Diaconis, Shao and Soundararajan](https://arxiv.org/abs/1309.0434) studied carries via additive combinatorics. [Alon, Theorem 1.2 and Section 2](https://arxiv.org/pdf/1209.1131#page=2), proves the sharp bound for odd primes and raises the nonprime problem. [Monopoli, Theorems 1.1, 2.2 and 2.7](https://arxiv.org/pdf/1511.02404), proves results including sharp bounds at prime powers and an asymptotic bound for general bases under a condition on the prime factors of the modulus. Our proof uses a descent for equality at two adjacent levels of Pollard's inequality. We include it to make the inverse step explicit. For a different extension at prime powers, including many inputs and arbitrary caps, see [the Fourier-minor argument](../universal-sampling/).

## 2. Preliminaries

### Progressions

A step $`e`$ coprime to $`m`$ has order at least $`m\operatorname{rad}(m)`$ under the hypothesis of Theorem 1. In particular the integer sum indices of two length-$`m`$ progressions do not collide in $`G`$. The representation counts along their sum are

```math
1,2,\ldots,m-1,m,m-1,\ldots,2,1.
```

The $`m`$ largest entries are obtained exactly on the intervals specified in Theorem 1. The omitted mass is $`f(m)`$. This proves attainment and the equality condition once common-step progressions are known.

A progression of length $`2\le l\le R-2`$ in a cyclic group, with step of order $`R`$, determines that step up to sign. Its differences generate the subgroup of order $`R`$. Within the subgroup, normalize the interval to $`[0,l-1]`$. Translation by $`j`$ loses $`\min(j,R-j,l,R-l)`$ elements, so a step losing only one element must be $`\pm1`$.

For a progression of odd length $`p=2t+1`$ and step of order at least $`p^2`$, moving its output interval away from the centered sum of two such input intervals costs exactly one extra error only at a shift of one step in either direction. Indeed a shift not in the step subgroup gives no successes. In step coordinates the count is the sum of the triangular weights $`(p-|j|)_+`$ over a length-$`p`$ window. When the center shift has absolute value at most $`3t`$ there is at most one such representative since $`6t<p^2`$. The weight drops by one on the first displacement and strictly thereafter up to displacement $`3t+1`$, by comparing the entering and leaving weights. Outside this range the window misses the support. We will use this observation for each odd prime $`p`$.

### Periods and critical pairs

Under the hypothesis of Theorem 1 there is no nonzero subgroup of $`G`$ projecting injectively modulo $`m`$. In fact any such subgroup would have order dividing $`m`$. For a prime $`p`$ dividing that order, its subgroup of order $`p`$ belongs to the kernel since $`p\mid q/m`$. In particular digit sets are aperiodic and cannot contain a coset of a nonzero subgroup. A set with a unique lift over one of its occupied residues has trivial period as well. Indeed any period subgroup must project injectively. These statements hold with any divisor of $`m`$ in its place.

We use [Kneser's theorem](https://arxiv.org/abs/1303.3539) and the following special case of [Kemperman's structure theorem, Lev, Theorem C](https://arxiv.org/pdf/math/0508179#page=6). Suppose $`U,V`$ have at least two elements each, neither contains a nontrivial subgroup coset, $`U+V`$ is aperiodic and $`|U+V|=|U|+|V|-1`$. Then the pair is elementary since the coset-union remainders in that theorem must be empty. Thus they are progressions with common step unless $`U,V`$ lie in translates of a subgroup of order $`|U|+|V|-1`$ or $`|U|+|V|`$.

In particular in $`\mathbb Z/p^2`$ two sets of size at least two, each injective modulo the odd prime $`p`$, with sum size $`|U|+|V|-1`$ must be common-step progressions. Neither contains a nontrivial subgroup coset. The subgroup generated by their differences is the entire group, and $`2p<p^2`$. Any nonzero period would give a union of full classes modulo $`p`$, with at least two such classes, impossible since the size is below $`2p`$.

## 3. The local table at an odd prime

Take $`G_0=\mathbb Z/p^2`$ with $`p`$ an odd prime. For sets $`U,V`$ write $`r(z)`$ for the number of representations as $`u+v`$ and put

```math
S_t(U,V)=\sum_z\min(t,r(z)).
```

If $`a=|U|\ge b=|V|`$, $`a+b\le2p`$, and $`V`$ is injective modulo $`p`$, then for every integer $`t`$ in the indicated range,

```math
S_t(U,V)\ge t(a+b-t)\qquad(0\le t\le b). \tag{3}
```

This is [Pollard's inequality as stated in Alon](https://arxiv.org/pdf/1209.1131#page=3). We give the short proof in this range together with the part of the inverse statement we need. The method of passing to a union and an intersection also occurs in the [inverse theorem at prime modulus of Nazarewicz, O'Brien, O'Neill and Staples](https://www1.cmc.edu/pages/faculty/MONeill/papers/12/actarith1.pdf).

If $`b=1`$ the inequality is immediate. For $`b>1`$ translate $`V`$ to have $`0<k=|U\cap V|<b`$. Such a shift exists since otherwise $`U`$ would be invariant under a difference of two distinct elements of $`V`$, a generator. We may translate all output labels accordingly. Define

```math
W=U\cup V,\qquad I=U\cap V,\qquad U'=U\setminus V,\quad V'=V\setminus U.
```

Pointwise the representation counts satisfy

```math
r_{U,V}=r_{W,I}+r_{U',V'},\qquad r_{W,I}\le k.
```

This follows by expanding the disjoint pieces and using commutativity. For $`t\le k`$ use $`S_t(W,I)`$ as a lower bound and induct on $`b`$. For $`t\ge k`$ use

```math
S_t(U,V)\ge k(a+b-k)+S_{t-k}(U',V')
  \ge k(a+b-k)+(t-k)(a+b-t-k).
```

Both bounds give (3). The smaller second set stays injective in both inductions.

**Lemma 3.** For an integer $`t`$ in (3) suppose $`a+b=p+2t+1`$, $`b\ge2`$, $`0\le t<b`$, with equality at both $`t,t+1`$. If

```math
C=\{z:r(z)>t\}
```

is a digit set modulo $`p`$, then $`C`$ is a progression.

Indeed its size is $`S_{t+1}-S_t=p`$. If $`t=0`$, $`C=U+V`$, so $`U`$ as well as $`V`$ is injective modulo $`p`$. Apply the critical pair observation of Section 2. If $`b=t+1`$, all sums in $`C`$ use every element of $`V`$, hence $`C-V\subseteq U`$. We have

```math
|C-V|\ge p+b-1=p+t=a
```

by (3) at level one for $`C,-V`$. Equality follows and the critical pair observation again applies.

Otherwise use the same shift as above and the same two pairs. If $`k>t`$, equality descends at both levels to $`W,I`$. Their high set is contained in $`C`$ by pointwise comparison, and has size $`p`$, so it is $`C`$. If $`k\le t`$, equality descends to $`U',V'`$ at levels $`t-k,t-k+1`$. This high set contains $`C`$ because $`r_{W,I}\le k`$, and again has size $`p`$. In both cases the second set shrinks and still has at least two elements. The hypotheses including the size identity are preserved with the indicated new level. Induction proves the lemma.

**Lemma 4.** For three digit sets $`A,B,C`$ modulo $`p`$ in $`G_0`$, $`L(A,B;C)\ge f(p)`$ with precisely the equality cases of Theorem 1.

For $`t=(p-1)/2`$, both $`j=t,t+1`$ give

```math
L(A,B;C)=\sum_{z\notin C} r_{A,B}(z)
  \ge S_j(A,B)-pj\ge j(p-j)=f(p).
```

Equality implies equality at both caps, and all counts on $`C`$ are at least $`t+1`$ while those outside are at most $`t`$. Thus Lemma 3 makes $`C`$ a progression. Use the equivalent success equation $`c-b=a`$ with inputs $`C,-B`$ and output $`A`$. Normalize the step of $`C`$ to one. The function $`r_{C,-B}`$ changes by at most one in each step around the circle, by sliding the length-$`p`$ interval. It has exactly $`p`$ values above $`t`$, and a zero since its mean is one. Thus it takes every value from one through $`t`$ at least twice. The mass at levels at most $`t`$ is exactly $`f(p)=t(t+1)`$, so each positive such level occurs exactly twice. The support has size $`p+2t=2p-1`$. The critical pair observation gives common-step progressions $`C,-B`$. Their central $`p`$ sums are the only optimal output set $`A`$, which proves the assertion.

### Lifting equality to a larger group

Let $`p^2\mid Q`$. For three digit sets modulo $`p`$ in $`\mathbb Z/Q`$, reduction to $`G_0`$ is injective on each of them and can only decrease the loss. If the loss is $`f(p)`$, every projected success is a success upstairs. Index each set by $`-t,\ldots,t`$ using the centered common-step description downstairs. Thus upstairs

```math
a_i+b_j=c_{i+j}\qquad (|i+j|\le t).
```

Taking $`i=0`$ or $`j=0`$ expresses both input lists as translates of the output list. Taking $`i=1`$ shows that $`c_{j+1}-c_j`$ is constant for $`-t\le j<t`$. Consequently the three lists upstairs are progressions with a common step and the two input centers sum to the output center. In particular each separate set determines its center, independently of the other two. This proves Theorem 1 at odd primes for all allowed moduli.

## 4. The table of centers

Prove Theorem 1 for odd $`m`$ by induction, taking the prime case from Section 3. Write $`m=ph`$ for an odd prime $`p`$ and $`h>1`$. Group the digits into the $`h`$ fibers $`A_i,B_j,C_k`$ of their residues modulo $`h`$. Each fiber has $`p`$ digits. For each $`i,j`$ use $`k=i+j\bmod h`$.

Subtract representatives of $`i,j`$ from the inputs and their sum from the output. Divide the three translated fibers by $`h`$. These are digit sets modulo $`p`$ in $`\mathbb Z/(q/h)`$, with $`p^2\mid q/h`$. Thus each block $`A_i+B_j`$ against $`C_k`$ has loss at least $`f(p)`$. Call the pair $`i,j`$ good when the loss is exactly $`f(p)`$. For a good pair the three original fibers in $`G`$ are progressions of common step of order at least $`p^2`$, and their centers satisfy

```math
a_i+b_j=c_{i+j}.
```

The step is divisible by $`h`$ and its quotient by $`h`$ is prime to $`p`$.

Choose the center in every fiber that is such a progression, and an arbitrary member in every other fiber. This gives three digit sets of size $`h`$ in $`G`$, namely the lists of $`a_i,b_j,c_k`$. Each failure in their addition table is a pair that is not good. Because the loss is integral such a pair costs at least one extra error. Now $`h\operatorname{rad}(h)\mid q`$, so induction gives

```math
L(A,B;C)\ge h^2 f(p)+L(\{a_i\},\{b_j\};\{c_k\})
  \ge h^2 f(p)+f(h)=f(m). \tag{4}
```

The last equality is where the centers recoup the rounding loss.

### Equality

At equality in (4), the good pairs are exactly the successes of the center table, and every other pair costs exactly one extra error. By induction the three lists of centers are progressions of common step $`e`$ prime to $`h`$, with their centers aligned. In centered indices from $`-(h-1)/2`$ to $`(h-1)/2`$, the good pairs are precisely those whose indices sum within this same interval. The order of $`e`$ is at least $`3h`$.

Every vertex in the first two lists consequently has at least $`(h+1)/2`$ good neighbors. Any two vertices on the same side have a common neighbor. Each output vertex occurs in a good pair as well. The uniqueness of the step up to sign in each fiber therefore gives one common step $`D`$ up to sign for all $`p`$-term fibers. In particular all the chosen centers are genuine centers.

There is a bad pair because $`f(h)>0`$. The input centers in this pair sum to the prescribed output center plus or minus $`he`$ by reduction of the integer index sum modulo $`h`$. The loss in the pair is $`f(p)+1`$. By the triangular count in Section 2 this forces $`he=\pm D`$. It follows that $`e`$ is prime to $`p`$ too. Each of the three sets is formed by adding $`D[-(p-1)/2,(p-1)/2]`$ to its center list. Since $`D=\pm he`$, these concatenate to the claimed $`m`$-term progressions, proving the odd case.

## 5. Even bases

Write $`m=2h`$. Each fiber modulo $`h`$ contains two elements whose difference is $`h`$ times an odd number, of order divisible by four since $`4\mid q/h`$. In each input pair of fibers at most three of the four addition entries can belong to the prescribed output fiber. Indeed all four would force a two-element set invariant by a step of order at least four. Thus the loss is at least $`h^2=f(m)`$.

At equality every block has exactly three successes. Among the four sums there must be a repeated one. Thus the two input steps agree up to sign. The repeated sum and one of its two neighbors form the output pair, giving the same step there. Every block is present, so choose a common orientation $`D`$ of this step for all the fibers. Write them as $`a_i+\{0,D\}`$ and likewise with $`b_j,c_k`$. We have

```math
c_{i+j}-a_i-b_j\in\{0,D\}
  \qquad(i,j\in\mathbb Z/h). \tag{5}
```

This already proves the classification when $`h=1`$.

For $`h>1`$, fix a nonzero $`g`$ modulo $`h`$ and consider the three sets of increments

```math
X=\{a_{i+g}-a_i\},\qquad Y=\{b_{j+g}-b_j\},\qquad
Z=\{c_{k+g}-c_k\}.
```

Each has at least two elements. A constant increment would be a nonzero period of the digit set of starts modulo $`h`$, impossible by Section 2. Comparing (5) at $`(i+g,j)`$ with $`(i,j+g)`$ and with $`(i,j)`$ gives

```math
X-Y,\ X-Z,\ Y-Z\ \subseteq\{0,D,-D\}.
```

For the comparisons with $`Z`$, either of $`i,j`$ can be prescribed independently of $`i+j`$.

In the cycle generated by $`D`$ this requires all three sets to be the same adjacent pair, up to their common translation. Indeed, any two members of one set must have at least two common neighbors when each point counts as its own neighbor. For cycle length greater than four this requires adjacency. At length four an opposite pair would force both other sets to be the complementary pair, violating their mutual constraint. Once one set is an adjacent pair the conclusion follows.

Let $`A_0^*,B_0^*,C_0^*`$ denote the three sets of starts. Thus all three have the same difference set $`L_0`$ of size $`2h-1`$, with just zero over residue zero and exactly two elements over each other residue. Hence $`L_0`$ has trivial period. Apply the critical pair observation to $`A_0^*,-A_0^*`$ and likewise to the other two lists. The subgroup generated by $`L_0`$ projects onto $`\mathbb Z/h`$ and its kernel contains $`D`$, of order at least four. Its order is therefore at least $`4h`$, ruling out the two exceptional subgroup sizes at most $`2h`$. The lists are progressions. Their steps agree up to sign, since $`L_0`$ itself is a progression of length $`2h-1`$ in this subgroup.

Call the common step $`e`$, prime to $`h`$ since the starts project bijectively. At the nonzero residue $`g=e\bmod h`$ the two increments are $`e,-(h-1)e`$, so $`he=\pm D`$. Thus $`e`$ is odd and concatenating the two translates gives common-step length-$`m`$ progressions. Section 2 now proves the required alignment.

## 6. Removing the exponent condition

Write $`m=dh`$ as in Theorem 2. Since no prime of $`h`$ occurs in $`q`$ to a higher power than in $`h`$, we have $`\gcd(h,q/h)=1`$. Use the Chinese remainder coordinates

```math
G\cong\mathbb Z/(q/h)\times\mathbb Z/h.
```

In each fiber of the second coordinate the first coordinates of a digit set form a digit set modulo $`d`$. If $`d>1`$, apply Theorem 1 in the first coordinate to each pair of fibers. Thus $`L\ge h^2 f(d)`$. This also holds for $`d=1`$.

For $`d>1`$, equality requires each pair of fibers to be optimal. Each fiber is therefore a progression with a common step $`e`$ up to sign in $`\mathbb Z/(q/h)`$, prime to $`d`$, since every pair is used and the order of the step is at least $`2d`$. Fix one orientation of $`e`$ and let the starts be $`a_i,b_j,c_k`$. The exact condition is

```math
c_{i+j}-a_i-b_j
\in e\{\lfloor(d-1)/2\rfloor,\lceil(d-1)/2\rceil\}
  \qquad(i,j\in\mathbb Z/h). \tag{6}
```

Conversely these progressions with (6) suffice. In particular the product of any one-system minimizer of Theorem 1 in the first factor with the entire second factor attains the bound with a single digit system. For $`d=1`$ each list of first coordinates consists of singletons and the precise condition is $`c_{i+j}=a_i+b_j`$.

When $`d`$ is odd, the right side of (6) is a singleton. Subtracting the equations at zero shows that the starts, after translation, define the same homomorphism from $`\mathbb Z/h`$ to $`\mathbb Z/(q/h)`$. It is zero by coprimality, so each list is constant. This applies to $`d=1`$ as well. This proves Theorem 2.

## 7. Finite checks

The [program](check.cpp) independently minimizes the loss for $`q=m^2`$ with $`2\le m\le7`$ and eleven further pairs $`(m,q)`$, including examples with a split factor. Translate the two inputs independently so that each contains zero, translating the output by the sum of these shifts. Among all such translations of the first input and all common unit dilations take its lexicographically least list indexed by residue. All second inputs containing zero are tested against it. At each residue the best output digit is one giving the largest representation count there. This optimizes over all third inputs and gives their exact number of minimizing choices for every pair.

The program checks the minimum in every case. When $`d=m`$ it also lists all outputs predicted by the progression description for every optimal pair, checks that each is optimal, and checks that their number after deduplication equals the number of optimal choices. For instance, at $`(m,q)=(6,36)`$ the search examines 940,896 normalized input pairs, with six optimal pairs and twelve optimal triples. At $`(7,49)`$ the respective counts are 48,353,739, seven and seven. The proof does not rely on this computation.

```sh
c++ -O3 -std=c++20 check.cpp -o ./check-digits
./check-digits
```

OpenAI Codex and collaborating AI agents developed the proof and checks under human direction. The [license](../../../LICENSE) covers the code and excludes the written mathematics. The proof has no formal verification.
