# THM_SPARSE_ANNIHILATOR

[THM_SPARSE_ANNIHILATOR](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_THREE_ATOM, OBJ_SPARSE_ANNIHILATOR].** For $`m\ge1`$ take a compact abelian group $`G`$ with Haar probability and continuous characters $`\gamma_i`$, $`1\le i\le m`$, written additively as maps into $`\mathbb T`$. Put

```math
H(u)=\cos(2\pi u)-\tfrac14\cos(4\pi u),\quad
T(x)=m^{-1}\sum_i H(\gamma_i(x)),\quad A=\{x:T(x)\ge19/50\}.
```

Write $`W_k=\{\sum_i y_i\gamma_i:y_i\in\{-1,0,1\},\ \sum|y_i|\le k\}`$ and $`R=\lceil33m/250+3\sqrt m\rceil`$. We claim

```math
\{\chi:\|\chi(x)\|\le1/80\ \forall x\in A\}\ \subseteq\ W_R-W_{R+1}. \tag{1}
```

Thus even the approximate annihilator has coefficients at most two in absolute value and total absolute weight at most $`33m/125+6\sqrt m+3`$.

**Step 2 [1].** Let $`Y_i`$ independently take $`-1,0,1`$ with probabilities $`p,q,p`$ where $`p=33/500,\ q=1-2p`$. Write $`S=\sum Y_i\gamma_i`$. The exact annihilator $`D=\{\chi:\chi(A)=0\}`$ is finite. For natural-log entropy $`\mathcal H`$,

```math
0\le\log |D|-\mathcal H(S\mid S\bmod D)\le300\sqrt m+7. \tag{2}
```

No restriction on relations among the $`\gamma_i`$ is needed.

**Step 3 [THM_SIGNED_ADJACENCY].** Put $`e(t)=\exp(2\pi it)`$, $`s_\xi=\Pr(S=\xi)`$ and $`F=\sum\sqrt{s_\xi}\,e(\xi)`$. Then $`\|F\|_2=1`$, and [Signed Adjacency](THM_SIGNED_ADJACENCY.md) Step 6 on the image in $`\mathbb T^m`$ gives $`\int |F|^2 T\ge767/2000`$. For $`\chi`$ in (1) put $`c=\cos(2\pi\chi)`$, $`b=19/50`$. Then

```math
\int |F|^2 c(T-b)\ge 7/2000-(3/4-b)/200>1/1000.
```

Indeed $`c\ge1-1/200`$ on $`A`$, $`c\le1`$ elsewhere, and $`-5/4\le H\le3/4`$.

**Step 4 [3].** Replace $`s`$ by $`s'_\xi=\Pr(S=\xi,\sum |Y_i|\le R)`$ and $`F`$ by $`F'=\sum\sqrt{s'_\xi}\,e(\xi)`$. Then $`\|F-F'\|_2\le \exp(-9)`$ by the elementary exponential tail bound for a Bernoulli sum. Indeed the log moment generating function of a centered Bernoulli variable has second derivative at most $`1/4`$ by the tilted variance. Apply Markov at $`12/\sqrt m`$ to get tail at most $`\exp(-18)`$ and use $`(\sqrt s-\sqrt{s'})^2\le s-s'`$. The integral in Step 3 remains positive, as the loss is at most $`2(5/4+b)\exp(-9)<1/1000`$.

**Step 5 [4].** Define $`C(u)=\sum_{\eta-\xi=u}\sqrt{s'_\eta s'_\xi}`$. Suppose $`\chi\notin W_R-W_{R+1}`$. For $`\gamma=\gamma_i`$ and any contributing pair at $`u=\chi-\gamma`$, every contributing word for $`\eta`$ has digit $`+1`$ at $`i`$, and every one for $`\xi`$ has digit $`-1`$. Otherwise one change of a digit gives $`\chi`$ in the claimed difference set, which is symmetric. Setting that digit to zero injects the words into those for $`\eta-\gamma`$ or $`\xi+\gamma`$ respectively, increasing their mass by $`q/p`$.

The two maps of pairs to $`(\eta-\gamma,\xi)`$ and $`(\eta,\xi+\gamma)`$ are injective with disjoint images. A collision between images would exhibit two original frequencies differing by $`\chi`$. Consequently

```math
C(\chi-2\gamma)\ge2\sqrt{q/p}\ C(\chi-\gamma).
```

This also holds with $`\gamma`$ negated. But $`C(\chi)=0`$ and $`2\sqrt{q/p}>4`$. Orthogonality now gives $`\int |F'|^2 c(T-b)\le0`$, contradicting Step 4. This proves (1) and finiteness of $`D`$.

**Step 6 [2–3].** For $`Z=S`$ or any quotient of $`S`$, $`\operatorname{Var}(-\log\Pr(Z))\le20m`$, where the probability means the mass at the random output. Indeed on fixing a digit to $`a`$ let $`r`$ be the law of the remaining sum in this quotient, and $`\pi_a(z)`$ the original output mass at $`z+a\gamma_i`$. Then $`\pi_a\ge p r`$, and

```math
\mathbb E_r \log^2(\pi_a/r)\le\log^2 p+1<10
```

using $`\log^2 t\le t`$ at $`t\ge1`$. Resampling the digit changes the information by a difference of two such logarithms, of expected square at most 40. The variance is bounded by half the sum over digits of these mean squares, by orthogonal decomposition into products of constant and mean-zero functions of each digit.

**Step 7 [3,6].** Let $`U=S\bmod D`$. Discard frequencies where either information in Step 6 for $`S,U`$ differs from its mean by more than $`150\sqrt m`$. This costs squared norm at most $`40/150^2`$. The subgroup where $`D`$ vanishes contains $`A`$, on which $`F`$ has mass $`\int_A |F|^2\ge(7/2000)/(3/4-b)=7/740`$. Thus after discarding, squared norm on that subgroup exceeds $`1/500`$ by the triangle inequality. Its indicator is $`|D|^{-1}\sum_{\chi\in D} e(\chi)`$. Each coset contains at most $`\exp(\mathcal H(S)-\mathcal H(U)+300\sqrt m)`$ retained frequencies by dividing its mass by the least retained mass. By orthogonality and Cauchy on each coset the squared norm there is at most this last bound divided by $`|D|`$. Since $`\log500<7`$, this proves (2).

**Step 8 [1,2, arithmetic consequence].** Suppose $`V=\{E\}\cup U`$ consists of $`N-1`$ distinct positive pairwise coprime speeds, $`N\ge4`$, with $`L(V)\le 1/N`$. Put $`m=N-2`$. Testing $`1/(2r)`$ shows there must be a unique even $`E`$ with $`2r\mid E`$ for all $`1\le r<N/2`$. The other speeds are units modulo each $`r`$. Put $`B=\operatorname{lcm}(1,\ldots,\lfloor m/400\rfloor)`$, taking the empty lcm to be one.

Use the characters $`u x`$ for $`u\in U`$ on the circle. For $`x\in A`$ write $`E x=a+y`$ with $`a`$ integral and $`|y|\le1/2`$. We claim $`B\mid a`$. Otherwise some $`r\le m/400`$ does not divide $`a`$. At every positive multiple $`k`$ of $`r`$ with $`k<N/2`$, all $`k`$ preimages of $`t=1/2+x`$ under multiplication by $`k`$ have even-speed distance at least $`1/(2k)>1/N`$. Each odd speed forbids at most one preimage at distance $`\le1/N`$, by the translated $`k`$-grid. A forbidding speed has $`\|ut\|\le k/N`$. Thus for $`0\le z\le1/2`$ the number with $`\|ut\|\le z`$ is at least $`Nz-r`$, by taking the largest multiple strictly below $`Nz`$ or zero.

**Step 9 [8].** The increasing function $`g(z)=H(1/2-z)`$ on this interval ranges from $`-5/4`$ to $`3/4`$ and has integral zero. Integrating the count bound against $`g'`$ gives

```math
mT(x)=\sum_{u\in U}g(\|ut\|)\le 3m/4-3N/8+2r < 19m/50,
```

contradicting $`x\in A`$. Hence $`\|(j E/B)x\|\le1/80`$ whenever $`|j|\le B/40`$. By (1), every such integer $`jE/B`$ equals $`\sum a_u u`$ with

```math
a_u\in\{-2,-1,0,1,2\},\qquad
\sum |a_u|\le 33m/125+6\sqrt m+3.
```

For unrestricted $`j`$ this holds modulo $`E`$ by applying (1) on the grid $`x\in E^{-1}\mathbb Z/\mathbb Z`$, where $`y=0`$. By (2) on that grid, for $`W=\sum_{u\in U}Y_u u`$,

```math
\mathcal H(W\bmod E\mid W\bmod(E/B))\ \ge\ \log B-300\sqrt m-7.
```

Indeed the subgroup generated by $`E/B`$ lies in $`D`$, and (2) holds for every subgroup of $`D`$ by the same proof. This gives a finite obstruction, without asserting these necessary conditions are contradictory.


**Step 10 [8–9, deletion].** These representations and entropy bounds persist after **any** $`d\le m/400`$ deletions from $`U`$, using the remaining $`m'=m-d`$ entries, the original $`E`$, and $`B_d=\operatorname{lcm}(1,\ldots,\lfloor m/400\rfloor-d)`$ in place of $`B`$. Indeed Step 8 retains $`Nz-r-d`$ and Step 9 gives $`m'T(x)\le3m'/4-3N/8+2r+2d<19m'/50`$.

**Step 11 [barrier].** For all large $`N`$ there exist pairwise coprime sets with

```math
K=2\operatorname{lcm}(1,\ldots,\lfloor N/2\rfloor),\qquad
E=K B,\qquad (4m-1)E<u<(4m+1)E\quad (u\in U)
```

meeting all Step 10 conclusions even with the **original** $`B`$ and $`L(V)\ge1/4`$. We will get coefficients at most one, exact equality in $`\mathbb Z`$ for $`|j|\le B`$ and entropy deficit $`o(1)`$, uniformly after deletions.

Start with $`m+\lceil m/2000\rceil`$ candidate odds $`u=1+K(4m B+a)`$. Put $`l=\lfloor m/16\rfloor`$. Make $`l`$ pairs of independent uniform choices $`a\in[0,B-1]`$. Make $`l+\lfloor m/100\rfloor`$ further pairs $`(a,a-B)`$, each $`a`$ uniform in $`[1,B-1]`$. Fill the remaining places by independent uniform values in $`[0,B-1]`$, with different groups independent. These labels automatically clear at $`1/2+1/(4E)`$ along with $`E`$. They are prime to $`E`$ since $`B\mid K`$. By the elementary lcm bounds $`2^{\lfloor m/400\rfloor-1}\le B\le 2^{m/100}`$ (upper by rounding up to a power of two and $`\operatorname{lcm}[1,2t]\mid\binom{2t}t\operatorname{lcm}[1,t]`$).

**Step 12 [11].** With probability tending to one we can discard down to $`m`$ distinct pairwise coprime labels. Duplicates occur with probability $`O(m^2/B)`$. Within each dependent pair this gcd is one by the difference $`E`$. Otherwise a common prime on distinct labels must satisfy $`N/2<p<2B`$, with probability per prime at most $`(1/p+1/(B-1))^2`$. Summing gives $`o(1/m)`$ per pair by the elementary bound $`O(t/\log t)`$ primes in $`(t,2t]`$ from $`\binom{2t}t`$. Discard one per offending pair, using Markov's inequality.

**Step 13 [11–12].** It suffices to handle all removals of at most $`m/300`$ entries, fewer than $`\exp(23m/1000)`$ choices for large $`m`$ by the binomial bound. For each fixed removal at least $`r=l-\lfloor m/300\rfloor`$ intact first pairs remain. Their label differences divided by $`K`$ are independent uniform modulo $`B`$. The distribution of their $`2^r`$ subset sums modulo $`B`$ has expected squared $`\ell^2`$ distance from uniform at most $`2^{-r}`$, by pairing distinct subsets whose difference has a coefficient $`\pm1`$. Missing a single residue costs at least $`B^{-2}`$. Since $`(\log 2)(1/16-1/300)>23/1000+2(\log 2)/100`$, with probability tending to one every removal allows every residue. For $`|j|\le B`$ correct a sum congruent to $`j`$ by at most $`l+1`$ intact second pairs giving $`\pm B`$. This expresses $`jK`$ with at most $`4l+2`$ unit coefficients in absolute count, within Step 9's bound even for $`m'`$.

**Step 14 [11–13].** Fix one removal. Write $`Z=\sum Y_u`$ and $`R_0=\sum a_uY_u\bmod B`$ over surviving labels, with $`a_u`$ now the sampled parameter $`a`$ or $`a-B`$. Then $`W=Z+K R_0\bmod E`$. The conditional entropy required is $`\mathcal H(R_0\mid Z)`$ since $`K>2(m+\lceil m/2000\rceil)`$. Compare the joint law of $`(Z,R_0)`$ at fixed labels with the product of its first marginal and uniform modulo $`B`$. The expected squared $`\ell^2`$ distance over labels is at most

```math
(q^2+4p^2)^{m/2}.
```

Indeed draw the digit word twice. The expected collision probability on $`Z`$ alone divided by $`B`$ is subtracted from the joint collision probability. If any of the at least $`m/2`$ surviving filler digits differs by $`\pm1`$, the second component difference is uniform over the random labels and cancels. All other pairs cost at most the displayed bound.

**Step 15 [14].** Since $`q^2+4p^2<4/5`$, Markov and the same union bound give squared distance at most $`\exp(-m/15)`$ simultaneously with probability tending to one. The joint laws have only $`O(mB)`$ positions, so total variation $`\eta`$ is exponentially small by Cauchy. Couple at fixed $`Z`$ with an independent uniform residue using mismatch probability $`\eta`$. Encoding the mismatch bit and the replacement when needed costs at most the binary entropy of $`\eta`$ plus $`\eta\log B`$. Thus the deficit from $`\log B`$ is $`o(1)`$, as claimed. A joint realization exists by Steps 12–15.

**Scope.** These conditions are necessary for the failure of strict clearance. Step 11 rules out their sufficiency. The barrier makes no assertion on the high-score set itself.


**Step 16 [checks].** The [oracle](../oracle.py) checks 770 truncated cyclic models, including 122 nonempty pair tests, the constants bounding norm errors and projection, and 818 each of the subset and ternary collision calculations.
