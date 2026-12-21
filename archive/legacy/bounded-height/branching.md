# Multiplicative branching at a free denominator

**Preprint for independent review, 16 December 2026.** We give stability criteria and necessary conditions for a bounded-height obstruction. A separate [residue argument](application.md) uses Theorem 2 and Appendix A.

The rational grid and interval method originates in [Dumitru and Nacu](https://hexagonmath.org/pdf/2612.01658v1). This note gives the limit argument and finite classification in full, with the final near-dilation step taken from [the replacement theorem](replacement.md). The finite checks in [check_bounded_height.py](check_bounded_height.py) test the parity, endpoint, surplus and residue-counting arguments. They do not check the analytic limits.

**Exact-target consequence.** For each fixed $`C`$, at sufficiently large $`N`$ a single integer $`q`$ not dividing any speed suffices if it is sufficiently close to $`2N`$ on either side or just above $`N`$, and $`\varphi(q)/q`$ is sufficiently close to one. All three tolerances can be fixed in terms of $`C`$ alone. This is Theorem 3 in Section 9. The missing step toward the full bounded-height conjecture is to treat lists that block every such denominator.

## 1. Main result

Fix $`C\ge1`$ and let $`V_N\subseteq[1,CN]\cap\mathbb Z`$ have $`N-1`$ members. Use normalized length on the circle and suppose, along any sequence $`N\to\infty`$,

```math
D_N(V_N)=|\{t\in\mathbb R/\mathbb Z:\|vt\|>1/N\text{ for all }v\in V_N\}|\to0.
```

A positive denominator $`q`$ is free if no speed in $`V_N`$ is a multiple of $`q`$. Write $`\Delta(q)=1-\varphi(q)/q`$.

**Theorem 1.** Either of the following conditions suffices for

```math
\min_{1\le g\le C,\ g\in\mathbb Z}
\big|V_N\mathbin{\triangle}g\{1,\ldots,N-1\}\big|=o(N).
```

* For every $`\epsilon>0`$, the number of free $`q`$ with $`2-\epsilon<q/N<2`$ and $`\Delta(q)<\epsilon`$ has positive lower limit after division by $`N`$. This applies at **every fixed height** $`C`$.
* For every $`\epsilon>0`$, the number of free $`q`$ with $`1<q/N<1+\epsilon`$ and $`\Delta(q)<\epsilon`$ has positive lower limit after division by $`N`$. This too applies at **every fixed height** $`C`$.

For exact clearance here and in Theorem 3 we use the following input from [the replacement theorem](replacement.md). If $`|V_N|=N-1`$ and $`|V_N\triangle g_N\{1,\ldots,N-1\}|=o(N)`$, then $`M(V_N)\ge1/N`$ for all sufficiently large $`N`$. Its statement permits arbitrary positive integer insertions and arbitrary positive integer $`g_N`$. Only the fixed-height case is needed here. The lower bounds on counts in these hypotheses can vanish arbitrarily fast as $`\epsilon`$ tends to zero. In particular there is no required relation between the totient deficit and the distance from the limiting scale.

We give a common argument for both tests. Write $`l=2`$ in the first case and $`l=1`$ in the second. For $`l=2`$ let $`A_N`$ denote the indicator of the signed set $`\{\pm v:v\in V_N\}`$. For $`l=1`$ use the positive list only. We work after taking a further subsequence of any given subsequence.

## 2. A binary limit with one exact period

Apply the large-frequency construction of Appendix A, with $`A_N`$ as above. Its argument uses only the support and size bounds and works unchanged for the positive list. It produces a compact metrizable abelian group $`G=\widehat{\mathbb Z}\times K`$ with $`K`$ dual to a countable discrete rational vector space and homomorphisms $`\Phi_N:\mathbb Z\to G`$ with the natural profinite first coordinate. Over bounded real intervals the unweighted counting measures for $`(a/N,\Phi_N(a))`$, divided by $`N`$, tend to Lebesgue measure times normalized Haar measure $`dr`$. The $`A_N`$-weighted measures have limiting density $`F(x,r)`$, with $`0\le F\le1`$, $`\int F=l`$, and real support in $`[-C,C]`$ or $`[0,C]`$ as appropriate. In the signed case $`F(-x,-r)=F(x,r)`$ almost everywhere. Multiplication by every nonzero integer is an automorphism on $`K`$.

Take $`\epsilon_i\to0`$ and families from the hypothesis at $`\epsilon_i`$. For $`l=2`$ we may first trim a sufficiently small terminal interval at $`2`$ at each fixed $`i`$, retaining $`\gg_i N`$ denominators. Put

```math
T_q(h)=\sum_j A_N(h+jq),\qquad
Z_q=\#\{h\bmod q:T_q(h)=0\}.
```

For the signed case, by the inverse fraction argument the total number of missing unit classes over the family for fixed $`i`$ is $`o_i(N^2)`$. Indeed any missing unit class $`h`$ gives a fraction $`p/q`$ with $`p h\equiv1\bmod q`$ and clearance at least $`2/q`$. The upper trim gives a uniform strict margin for fixed $`i`$, and the disjoint-interval count is given in Appendix B. For the positive case the analogous assertion holds outside $`h/N\ge1-8C\epsilon_i`$, using representatives $`0<h<q`$. Indeed at a missing unit class take $`p h\equiv-1\bmod q`$ and use $`t=p/q+s/(Nq)`$ with $`s=1/(4C)`$. Residues zero and $`-1`$ are absent. A positive speed with residue $`+1`$ has normalized size at least $`q/N-h/N>8C\epsilon_i`$, and all residues of magnitude at least two stay at grid distance at least $`2-1/4`$. For small fixed $`\epsilon_i`$ this gives a uniform strict margin. The shifted fractions have bounded overlap at scale $`N^{-2}`$, as in Appendix B.

Nonunits cost at most $`\epsilon_i q`$ per denominator. We can thus retain sets $`Q_{i,N}`$ of $`\gg_i N`$ free denominators with

```math
Z_q\ll_C\epsilon_i N,\qquad
\sum_{h\bmod q}|T_q(h)-1|\ll_C\epsilon_i N,\qquad
\sum_a A_N(a)A_N(a+kq)\ll_C\epsilon_i N
  \quad(k\ne0), \tag{2}
```

by discarding the exceptional denominators with too many missing units. The last two bounds use $`\sum_h T_q(h)=l(N-1)`$ and $`T_q(h)=O_C(1)`$.

Let $`\nu_i`$ be a subsequential weak limit of the uniform probabilities on $`(q/N,\Phi_N(q))`$ for $`q\in Q_{i,N}`$. The correlation identity in Appendix A holds at fixed $`i`$ since $`|Q_{i,N}|\gg_i N`$. Its proof uses the Fourier approximation (A1). Let $`(l,b)`$ be any point in the support of a weak limit of the $`\nu_i`$. The profinite coordinate $`b_0`$ is a unit, since a fixed prime dividing $`q`$ would give a positive lower bound on $`\Delta(q)`$. By (2), the correlation identity and continuity of translations,

```math
\int F(x,r)F(x+lk,r+kb)\,dx\,dr=0\qquad (k\ne0).
```

Also for almost every $`(x,r)`$,

```math
\sum_j F(x+j l,r+j b)=1. \tag{3}
```

Indeed for a compactly supported continuous test function the integral of the periodization error at each $`(y,c)\in\operatorname{supp}\nu_i`$ has magnitude $`O_{C,\mathrm{test}}(\epsilon_i)`$ by the second bound of (2), reindexing the summands as in Appendix A. Translation is continuous in $`L^1`$ on bounded ranges. Equation (3) and the zero correlations imply that $`F`$ is binary almost everywhere.

## 3. Two rules for testing the limit

Write $`F^+(x,r)=F(x,r)\mathbf1_{x>0}`$ and $`K_0=\lfloor C\rfloor`$. For almost every sufficiently small $`x>0`$ and almost every $`r\in G`$,

```math
\sum_{j=1}^{K_0} F^+(j x,j r)\ge1. \tag{4}
```

A second rule concerns a model denominator $`(y,c)`$ with $`y`$ bounded away from zero. Call it free if

```math
F^+(j y,j c)=0\quad\text{for every integer }j\ge1.
```

Only finitely many $`j`$ are relevant. For $`c\in G`$ put

```math
\Delta(c)=1-\prod_{p\mid c_0}(1-1/p),
```

where $`c_0`$ denotes its profinite coordinate. Thus for Haar $`r`$ the probability that $`r_0`$ and $`c_0`$ share a prime equals $`\Delta(c)`$.

For almost every free $`(y,c)`$, the following hold.

* In the signed case, if $`y<2`$ then

```math
\sum_j F(x+j y,r+j c)\ge1 \tag{5}
```

for almost every $`(x,r)`$ with no common prime between $`r_0,c_0`$.
* In the positive case, if $`y>1`$ is sufficiently close to 1, (5) holds for almost every such $`(x,r)`$ with $`0<x<1-8C(y-1)`$.

Here and below assertions about values of a measurable model are made on full-measure sets. We may intersect them with their pullbacks under any countable family of invertible real affine changes and group changes $`r\mapsto a r+d`$ with $`a\ne0`$, which have absolutely continuous pushforward.

For a proof use the rational test (B1) in Appendix B. The same argument works with $`F^+`$ computed from the signed set by restricting to $`x>0`$, or directly from the positive list. In particular at almost every primitive pair of labels the possible positive obstructions have size $`z=-e x'+j y>0`$ with profinite and auxiliary label $`-e r'+j c`$, for signed integer residue $`e`$, and obey $`|e+sz|\le y`$ with a prescribed shift $`s`$. Here $`x',r'`$ parametrize the inverse residue. For (4) use $`y=x,c=r`$ and take

```math
1/(K_0+1)<s<1/C.
```

When $`x<1-Cs`$ no nonzero residue works, and the zero residue requires a positive multiple with $`sj\le1`$. Almost every $`r`$ has positive probability of a primitive pair with an independent $`r'`$ since $`\sum_{p\mid r_0}1/p`$ has finite expectation. This proves (4). For the signed inequality (5) just use the unshifted test with $`y<2`$. For the positive inequality use $`s=1/(4C)`$ and the same one-sided estimate as in Section 2.

## 4. Branching gives more free denominators

Use additive coordinates on $`\mathbb R\times G`$ and put $`p=(l,b)`$. For $`x>0`$ small and $`r\in G`$ write $`v=(x,r)`$ in the positive case and $`v=(-x,-r)`$ in the signed case. By reflection in the latter case, (4) says that some $`j v`$ with $`1\le j\le K_0`$ belongs to the model $`F`$, and the same holds with $`v`$ replaced by $`a v`$ for each fixed positive integer $`a`$ while $`a x`$ is sufficiently small. We use only finitely many $`a`$.

**Lemma.** There is $`A=A(C)\ge1`$ such that for almost every sufficiently small $`x>0`$ and almost every $`r\in G`$ at least one of

```math
p+a v,\qquad 1\le a\le A, \tag{6}
```

is a free model denominator.

**Proof.** We may assume (3) at every $`a v`$ under consideration. Mark $`a`$ as a low state if $`F(a v)=1`$ and a high state if $`F(k p+a v)=1`$ for some $`2\le k\le K_0`$. These cases are disjoint, and in the high case $`k`$ is unique, by (3).

Suppose all denominators in (6) are occupied. At every marked $`a`$, (3) gives $`F(p+a v)=0`$. Thus there must be some $`2\le k\le K_0`$ with

```math
F(k p+k a v)=1,
```

provided $`x`$ is sufficiently small relative to $`A,C`$. Indeed $`K_0+1>C`$, so even in the signed case $`(K_0+1)(l-Ax)>C`$ for small $`x`$. Send $`a`$ to such a high state $`k a`$. Two different parents cannot be sent to the same high state, since (3) there identifies $`k`$ uniquely.

In addition, each high state $`a`$ must have a low state $`j a`$, $`2\le j\le K_0`$, by (4) at $`a v`$. A given low state receives at most $`K_0`$ of these assignments. Start at a low state guaranteed by (4), and at each step keep the set of distinct assigned states, counting the two kinds separately. If $`L_n,H_n`$ are their counts at step $`n`$, then

```math
H_{n+1}\ge H_n+L_n,\qquad L_{n+1}\ge H_n/K_0.
```

The case $`K_0=1`$ is immediately impossible. Otherwise $`H_1\ge1`$ and $`H_{n+2}\ge(1+1/K_0)H_n`$ since $`H_{n+1}\ge H_n`$. At step $`n`$, however, every index is a product of at most $`n+1`$ integers from $`\{1,\ldots,K_0\}`$. There are at most $`(n+2)^{K_0}`$ such products by counting exponent choices. Choose a fixed depth $`D`$ large enough for a contradiction and $`A=K_0^{D+1}`$. Then all uses of (3), (4) and (6) involve only finitely many indices in range. This proves the lemma.

## 5. The exact periods force finite residue dependence

Let $`\sigma=-1`$ for the signed case, $`+1`$ for the positive case. Define

```math
R=\{r\in G:b_0+\sigma a r_0\in\widehat{\mathbb Z}^{\times}
\text{ for all }1\le a\le A\}.
```

For **every** $`r\in R`$ there exists some $`1\le a\le A`$ such that

```math
\sum_j F(x+j l,h+j(b+\sigma a r))=1
  \quad\text{for almost every }(x,h). \tag{7}
```

To see this, approximate $`r`$ by generic $`r_i`$ for which all $`\Delta(b+\sigma a r_i)\to0`$ simultaneously. In detail, take decreasing basic neighborhoods of $`r`$ and in the profinite component further require $`r_i\equiv r\bmod W_{P_i}`$ with $`W_P=\prod_{p\le P}p`$, taking $`P_i\to\infty`$ larger than all prime divisors of the moduli in the basic neighborhood and larger than $`A`$. Under Haar probability conditioned on this smaller product neighborhood, every prime up to $`P_i`$ is avoided by all the indicated labels. At primes $`p>P_i`$ the probability of divisibility by $`p`$ for each label is $`1/p`$. Thus the sum over $`a`$ of the expected deficits is at most $`A\sum_{p>P_i}p^{-2}\to0`$. Markov's inequality leaves a positive-measure choice with all deficits tending to zero.

Choose $`x_i>0`$ tending to zero together with such $`r_i`$, so the lemma applies and the rule (5) is valid for all of the free denominators in (6). This is possible by the absolute continuity of each of the finitely many maps to the candidate labels and real coordinates. Pass to a subsequence fixing the selected $`a`$. The free denominators tend to $`(l,b+\sigma a r)`$ and their totient deficits tend to zero. Consequently (5), by continuity in $`L^1`$ of translations on compact real ranges, gives the periodization inequality at the limit. In the positive case first work on compact subintervals of $`(0,1)`$, then extend by periodicity. Integration over a full period gives equality by $`\int F=l`$, proving (7).

For a nontrivial character $`\chi`$ of $`G`$, take its Fourier coefficient in (7) on $`0<x<l`$. We obtain

```math
\sum_j z^j\widehat F_j(x,\chi)=0,\qquad
\widehat F_j(x,\chi)=\int F(x+j l,h)\overline{\chi(h)}\,dh,
  \qquad z=\chi(b+\sigma a r).
```

The range of $`j`$ is bounded in terms of $`C`$, and we need only finitely many distinct roots to force every coefficient to vanish. Thus dependence of the exceptional set in $`x`$ on the chosen roots is harmless.

If $`\chi`$ is nontrivial on $`K`$, then $`\chi(r)`$ for $`r\in R`$ takes infinitely many values, since $`R`$ permits arbitrary $`K`$ coordinate and the character has infinite order there. The union over $`a=1,\ldots,A`$ of equations $`\chi(b)\chi(r)^{\sigma a}=z`$ for finitely many $`z`$ can cover only finitely many such values. Therefore (7) supplies infinitely many roots.

Otherwise $`\chi`$ has some finite order $`d`$ in the profinite coordinate. The number of possible values of $`\chi(r)`$ on $`R`$ is at least

```math
\prod_{p^e\parallel d}p^{e-1}\max(1,p-A).
```

Indeed out of the $`p`$ residues we exclude at most $`A`$ at each prime, and zero is always allowed. The choices can be made independently by the Chinese remainder theorem and extended by zero at all other primes. An order-$`d`$ character separates all classes modulo $`d`$. This product tends to infinity with $`d`$, since unbounded prime factors or unbounded powers both force growth. Each possible $`z`$ accounts for at most $`\sum_{a=1}^A a`$ input values. For all sufficiently large $`d`$ the number of distinct roots again forces every coefficient to vanish.

By Fourier completeness, $`F`$ depends only on the real coordinate and a **finite** residue modulus $`m`$, which can be bounded in terms of $`C`$. All the auxiliary coordinates have disappeared.

## 6. Ordering the finite profile

Once the residue modulus is finite we can return to the original period $`b`$. In (6) require $`r_0\equiv0\bmod m`$. Every candidate then has the same residue as $`b`$ modulo $`m`$. Choose a sequence of generic inputs to the lemma with $`x\to0`$ and free outputs $`(y_i,c_i)`$ as in Section 5, in particular with $`\Delta(c_i)\to0`$. For all large $`i`$ every residue $`h\bmod m`$ has some positive measure of test labels of that residue primitive with $`c_i`$, since the total nonprimitive measure is less than $`1/m`$. Thus (5) gives

```math
\sum_j F(x+j y_i,h+j b)\ge1
```

for almost every $`x`$ and every residue $`h\bmod m`$ in the signed case, and on each compact subinterval of $`(0,1)`$ for sufficiently large $`i`$ in the positive case. Here we used exact equality of the residue labels modulo $`m`$, so there is no error to divide by $`|y_i-l|`$.

At $`(l,b)`$ we have the exact partition (3). Since $`y_i`$ approaches 2 from below or 1 from above, the differentiation argument of Appendix C gives respectively a nonincreasing signed selector, or a nondecreasing positive selector on $`(0,1)`$. In particular the model consists of finitely many real intervals in residue classes. Weak convergence and binarity imply $`o(N)`$ disagreement between the speeds and this model. Hence the model itself has vanishing measure of strict clearance, since changing a speed costs at most $`2/N`$ in measure.

For $`l=2`$, Appendix C now gives the required classification. The next section treats $`l=1`$ at arbitrary height.

## 7. Parity for the positive model

We prove the $`l=1`$ assertion of Theorem 1 by induction on $`\lfloor C\rfloor`$. Continue with the finite model of Section 6. Enlarge $`m`$ by a factor of two if necessary so that $`m`$ is even, lifting $`b`$ using its original unit coordinate. For $`0<x<1`$ and $`r\bmod m`$, let $`s_r(x)`$ denote the unique nonnegative $`j`$ for which $`x+j`$ belongs to the positive model in the class $`r+j b`$. The function $`s_r`$ is nondecreasing up to null sets and takes only finitely many values. We use its constant values just inside the endpoints. Write

```math
a_r=s_r(0+),\qquad t_r=1+s_r(1-).
```

Thus the cell immediately above the integer $`k\ge0`$ in class $`c`$ is occupied exactly when $`a_{c-kb}=k`$. For $`k\ge1`$ the cell immediately below $`k`$ in class $`c`$ is occupied exactly when $`t_{c-(k-1)b}=k`$.

We have $`a_0=0`$. Indeed if the zero class misses $`(0,\gamma)`$, choose $`q`$ of class zero with $`y=q/N`$ small and positive, and shift the reduced fractions with $`s=2y/\gamma`$ in the notation of the rational test. Any multiple present in the model has normalized size at least $`\gamma`$ and hence grid distance at least $`2y`$, while every nonzero residue stays at distance at least $`1-Cs>y`$. Fixing $`s`$ and varying $`y`$ in a small neighborhood gives a contradiction by Appendix B. All tests in this section refer to the model, whose vanishing strict clearance measure was justified above.

Every class $`c\bmod m`$ has some $`j\ge1`$ with

```math
t_{j c-(j-1)b}=j. \tag{8}
```

Otherwise all denominators of that class with $`q/N`$ sufficiently close to 1 from below have no multiple, contradicting the finite-model test of Appendix B with $`s=0`$ and $`r=1\bmod m`$. This is a primitive choice for every $`c`$, and $`y<1`$ forces $`e=0`$ in (B1). Also, if any unit class $`c`$ has no $`j\ge1`$ with

```math
t_{j c-(2j-1)b}=2j, \tag{9}
```

all its model denominators in a fixed range just below $`2N`$ are free. The signed assertion of Theorem 1 then applies. Indeed one may impose that $`q`$ avoid all primes up to any large fixed $`P`$ as well as belonging to that class. The Chinese remainder theorem gives positive density, and the mean totient deficit on these integers is bounded by $`\sum_{p>P}p^{-2}+o(1)`$ by counting in arithmetic progressions modulo each larger prime, with the initial modulus enlarged by $`m`$. Restoring $`o(N)`$ speeds affects only $`o(N)`$ such denominators since the possible multipliers of $`q`$ are bounded. Thus we may assume (9) has a solution for every unit class.

**An even terminal value.** Write $`m=2^\alpha d`$ with $`d`$ odd. Define $`T(z)=t_{(1+d z)b}`$ on $`\mathbb Z/2^\alpha\mathbb Z`$. For every $`z`$, apply (8) to $`c=(1+d z)b`$. For every odd $`z`$, apply (9) to the unit class $`c=(2+d z)b`$. These give

```math
\begin{aligned}
  &\text{for all }z\text{ some }j\ge1\text{ has }T(jz)=j,\\
  &\text{for odd }z\text{ some }j\ge1\text{ has }T(jz)=2j.
\end{aligned}
```

In particular at least one value of $`T`$ is even. If there is an even value on a nonzero 2-adic valuation level, then in the first line not every $`z`$ of that level can admit an odd choice of $`j`$. Otherwise choose one odd $`j`$ for each such $`z`$. The map $`z\mapsto jz`$ preserves the level and is injective, because the image determines $`j`$ by $`T(jz)=j`$ and this $`j`$ is invertible. It is therefore a permutation, forcing all values on the level to be odd. Thus some even $`j`$ occurs, giving an even value on a strictly higher level or at zero. Repetition proves

```math
t_b=T(0)\ \text{is even}. \tag{10}
```

**Opposite lifts.** Form the circle

```math
X=(\mathbb R\times\mathbb Z/m\mathbb Z)/\mathbb Z(1,b).
```

For example $`(x,r)`$ maps to $`x-i\bmod m`$ where $`r=i b`$. Almost every point $`u`$ has a unique positive model representative, by (3). Denote its parity by $`f(u)\in\{0,1\}`$, the parity of the representative's residue modulo $`m`$. Define

```math
E=\{u:f(u)=f(-u)=0\}.
```

This set has positive measure. For $`u`$ represented by $`(x,0)`$ with $`x>0`$ small, $`a_0=0`$ supplies the positive representative itself. Its opposite has representative obtained from $`(1-x,b)`$ by adding $`(t_b-1)(1,b)`$, of residue $`t_b b`$, which is even by (10).

We claim that $`u\in E`$ implies $`2u\in E`$ almost everywhere. Use denominators in class $`2b`$ at $`y=2+\delta`$ for small $`\delta>0`$. They have no positive multiples in the model, since $`j y`$ is just above $`2j`$ in class $`2j b`$, and $`a_0=0`$. Represent $`u`$ by $`(x,r)`$ with $`r`$ odd, using one of two consecutive real unit intervals. Such a representative exists by $`b`$ odd. The rational test with $`q`$ of class $`2b`$ and inverse index of class $`r`$ is allowed, since these two residues are primitive modulo $`m`$. The same counting proof as Appendix B applies, because no prime dividing $`m`$ divides both prescribed residues.

More explicitly, choose the numerator so that the inverse index maps to residue $`+1`$. A positive speed at signed grid residue $`e`$ then has size and class

```math
z=e x+j y,\qquad c=e r+2j b,\qquad |e+s z|\le y
```

for some integer $`j`$, with $`z`$ in a closed positive model interval of class $`c`$. Take both fixed shifts $`s=\pm1/(4C)`$. Residues $`|e|\ge3`$ are impossible for small $`\delta`$, and zero has already been excluded. Only finitely many $`e,j`$ matter as $`\delta\downarrow0`$. Discard the measure-zero set of $`u`$ for which an expression $`e x+2j`$, $`e=\pm1,\pm2`$, is zero or a model endpoint.

If $`u\in E`$, residues $`e=\pm1`$ cannot survive the limit, since they would give a positive representative of $`u`$ or $`-u`$ of odd parity. For the positive shift, $`e=2`$ cannot survive either, since $`z`$ has strictly positive limiting size. Thus $`e=-2`$ gives a positive representative of $`-2u`$ of even parity. The negative shift similarly gives an even representative of $`2u`$. This proves the claim.

Doubling on $`X`$ preserves Haar probability and is ergodic. In circle coordinates this follows immediately by Fourier coefficients. The forward-invariant set $`E`$ of positive measure therefore has full measure. Consequently the finite positive model contains only even speeds, up to boundary choices affecting $`O(1)`$ integers.

**Descent.** The original lists thus have only $`o(N)`$ odd speeds. This is impossible if $`C<2`$ by cardinality. Otherwise discard those speeds, divide the even speeds by two, and pad back to $`N-1`$ distinct speeds in $`[1,(C/2)N]`$, which is possible since $`C/2\ge1`$. The measure of strict clearance still tends to zero. Indeed deletion costs $`o(1)`$ in measure, common division by two preserves the measure, and padding cannot increase it. Every formerly free denominator stays free under deletion and division, and padding affects only $`o(N)`$ denominators near $`N`$ from above. Thus the positive hypothesis persists at height $`C/2`$. The induction hypothesis gives the desired approximation there, and doubling back proves it for the original lists. This completes Theorem 1.

## 8. A two-sided necessary condition at every bounded height

The following consequence involves constants that can depend on the obstruction sequence. The proof uses denominators above $`2N`$ and a finite box of products to allow arbitrary multipliers in the blocked denominators below $`2N`$.

**Theorem 2.** Suppose the assumptions of Section 1 on $`D_N,V_N`$ hold but the asserted $`o(N)`$ approximation fails. Pass to a subsequence on which the normalized distance from every indicated dilation is bounded below by a positive constant. There is a further subsequence and some fixed $`\xi>0`$ such that

```math
\#\{q\text{ free}: |q/N-2|<\xi,\quad\Delta(q)<\xi\}=o(N). \tag{11}
```

One can also require

```math
\#\{q\text{ free}: 1<q/N<1+\xi,\quad\Delta(q)<\xi\}=o(N). \tag{12}
```

By Theorem 1, failure of approximation gives some $`\xi_0>0`$ such that after passing to a subsequence the count in (11) **below** 2 with $`\xi_0`$ is $`o(N)`$. The same argument gives (12) on a further subsequence. It remains to prove the upper side of (11). We may decrease $`\xi_0`$ so $`0<\xi_0<1/4`$.

**Low multiples.** There is $`c>0`$ such that in any fixed compact subinterval of $`(0,c)`$ all but $`o(N)`$ integers $`u`$ with $`u/N`$ in that subinterval have $`j u\in V_N`$ for some $`1\le j\le K_0`$. Indeed choose $`1/(K_0+1)<s<1/C`$ and $`c<1-Cs`$. If no such multiple occurs, all reduced fractions with denominator $`u`$ shifted by $`s/(Nu)`$ give strict clearance with a uniform margin as in the proof of (4). The total number of their numerators is then $`o(N^2)`$. This forces $`o(N)`$ exceptional denominators by the elementary bound

```math
\sum_{u\le N}u/\varphi(u)=O(N).
```

For example expand $`u/\varphi(u)=\sum_{d\mid u,\ d\text{ squarefree}}1/\varphi(d)`$ and bound the resulting Euler product by $`\prod_p(1+1/(p(p-1)))`$.

**Signed surplus.** For an odd free $`q>2N`$ write $`n(t)`$ for the number of signed speeds congruent to $`t`$ modulo $`q`$. For $`t\bmod q`$ put

```math
R_q(t)=(n(2t)-1)_+-\mathbf1_{\{n(t)=0,\ n(2t)\ge2\}}\ge0.
```

The doubling permutation and $`\sum_t n(t)=2N-2<q`$ imply

```math
\sum_t R_q(t)\le\#\{t:n(t)=0,\ n(2t)\le1\}. \tag{13}
```

For fixed $`0<\lambda<1`$, restrict to $`2<q/N<2+\lambda/(4C)`$. Apart from $`o(N)`$ denominators in this range, every odd free $`q`$ satisfies

```math
\sum_t R_q(t)\le 3N\Delta(q)+3\lambda N. \tag{14}
```

Indeed nonunits in (13) cost $`q\Delta(q)`$ and a unique representative at $`2t`$ of absolute size less than $`\lambda N`$ costs at most $`2\lambda N`$ residues. In the remaining unit cases take the inverse numerator $`p`$ with $`pt\equiv1\bmod q`$. At $`p/q`$ there are no residues $`0,\pm1`$ and at most one speed with residue $`\pm2`$. If present it has size at least $`\lambda N`$. Shift by $`\pm1/(2CNq)`$ with the sign moving this speed away from zero. The distance in grid units is at least $`2+\lambda/(2C)`$ for this speed and at least $`3-1/2`$ for every other speed. If no speed has residue $`\pm2`$ either sign works. Bounded overlap implies only $`o(N^2)`$ such pairs in total. Discard the $`o(N)`$ denominators with more than $`\lambda N`$ of them. This proves (14), a multiplicity version of the upper-grid argument of Dumitru and Nacu.

**A box of products.** Let $`\mathcal P`$ be the primes at most $`\max(2,K_0)`$ and define

```math
B=\left\{\prod_{p\in\mathcal P}p^{e_p}:0\le e_p<L\right\},
  \qquad
B'=\left\{\prod_{p\in\mathcal P}p^{e_p}:0\le e_p<L+J\right\},
```

where $`J`$ is large enough that $`j B\subseteq B'`$ for $`1\le j\le K_0`$. Choose fixed $`L`$ sufficiently large that

```math
|B'\cup(B'/2)|\le(1+1/(2K_0))|B|. \tag{15}
```

Here $`B'/2`$ denotes the set of the corresponding rational numbers. This is possible since enlarging each exponent range by a bounded amount changes cardinality by a ratio tending to one. Write $`M=\max B'`$. Choose $`u>0`$ so small that $`2M u<\min(c,\xi_0/2,1/4)`$.

We claim that there are constants $`\xi_1,\beta>0`$ such that for every $`q`$ with

```math
2<q/N<2+\xi_1,\qquad\Delta(q)<\xi_1,
```

at least $`\beta N`$ even integers $`h\in[uN,2uN]`$ have both of the following properties, simultaneously for every $`a\in B`$.

* Some $`j(q-a h)\in V_N`$ with $`1\le j\le K_0`$.
* Some $`k a h\in V_N`$ with $`1\le k\le K_0`$.

To see this, choose a large fixed $`P>M`$ and let $`W=\prod_{p\le P}p`$. Require $`W\mid h`$, and take $`\xi_1<\min(1/P,u/2)`$. Then all $`q-a h`$ avoid these primes, and their normalized sizes lie strictly between $`2-\xi_0`$ and 2. For $`p>P`$, divisibility of $`q-a h`$ by $`p`$ excludes just one residue of $`h/W`$ modulo $`p`$. Thus uniformly in $`q`$, the average over these $`h`$ of $`\sum_{a\in B}\Delta(q-a h)`$ is at most

```math
|B|\sum_{p>P}p^{-2}+o(1).
```

Here the error from counting progressions is $`O_{P,u,B}(N^{-1}\sum_{p\le3N}1/p)`$. Take $`P`$ large enough that at least half the $`h`$ have all the deficits below $`\xi_0`$. The lower side of (11) already proved, and the low multiples assertion, exclude only $`o(N)`$ more choices, uniformly in $`q`$, since for each $`a`$ the maps in question are injective. The upper bound on each multiplier of $`q-a h`$ follows from $`q-a h>N`$. We obtain the claim, for instance with $`\beta=u/(4W)`$.

Now assume $`q`$ is also free. It is odd by $`\Delta(q)<\xi_1`$. For each such $`h`$ we get

```math
\sum_{t\in B'} n(t h)\ge |B|+|B|/K_0. \tag{16}
```

Indeed the speeds $`j(q-a h)`$ supply $`|B|`$ distinct negative signed representatives at the residues $`j a h`$. To check distinctness, an equality for two different values of $`j`$ would imply $`q\le2 M u N`$, impossible, and equality with the same $`j`$ fixes $`a`$. The positive representatives $`k a h`$ additionally supply at least $`|B|/K_0`$ distinct speeds, since their value fixes $`a`$ once $`k`$ is chosen. All these indices are in $`B'`$.

For every residue $`z`$,

```math
n(2z)\le\mathbf1_{\{n(2z)>0\}}+\mathbf1_{\{n(z)=0\}}+R_q(z).
```

Sum this at $`z=t h/2`$ for $`t\in B'`$, using that $`h`$ is even. The first two terms together are at most $`|B'\cup(B'/2)|`$, since in the intersection the two indicators are complementary. The rational indices times $`h`$ are positive integers below $`q`$ with distinct values at distinct indices. By (15) and (16) we conclude

```math
\sum_{t\in B'}R_q(t h/2)\ge |B|/(2K_0).
```

For each fixed $`t`$ these arguments of $`R_q`$ are distinct modulo $`q`$ as $`h`$ varies. Adding the estimates therefore gives

```math
\sum_{z\bmod q}R_q(z)\ge \frac{\beta |B|}{2K_0 |B'|}N.
```

This contradicts (14) outside $`o(N)`$ denominators after choosing $`\lambda`$ sufficiently small and then shrinking $`\xi_1`$ further to be smaller than $`\lambda/(4C)`$ and sufficiently small for the term $`3\Delta(q)`$. This proves (11) on both sides. The single value $`q=2N`$ is immaterial.

## 9. A single free grid suffices for the exact target

**Theorem 3.** For every fixed $`C\ge1`$ there are $`\xi>0`$ and $`N_0`$ depending only on $`C`$ with the following property. For any $`N\ge N_0`$ and $`V\subset[1,CN]\cap\mathbb Z`$ of size $`N-1`$, a single free $`q`$ satisfying

```math
\Delta(q)<\xi,\qquad
  \left(1<q/N<1+\xi\ \text{ or }\ |q/N-2|<\xi\right) \tag{17}
```

ensures there is a time of clearance at least $`1/N`$.

Thus no exceptional denominators are needed when the aim is the exact target. This conclusion does not follow just by deleting $`o(N)`$ exceptions in Theorem 2. We use the failure of exact clearance on every reduced fraction.

**Proof.** Otherwise take a sequence of exact failures with $`N\to\infty`$, and free denominators $`q`$ with $`\Delta(q)\to0`$ tending on the normalized scale either to 1 from above or to 2. We have $`D_N=0`$. By [the replacement theorem](replacement.md) these lists cannot approach a dilation in $`o(N)`$ positions on any subsequence. Apply Theorem 2 after taking a further subsequence, fixing its constant $`\xi_0>0`$ for (11) and (12).

If $`q/N\to2`$ from above, the lower bound obtained after (16) applies directly to these $`q`$. In the proof of (14) the cases producing a strict time are now impossible even individually. Thus (14) holds for every such $`q`$ without exceptions, for any small fixed $`\lambda>0`$ and sufficiently large $`N`$. This contradicts the lower bound by choosing $`\lambda`$ small enough.

For $`q/N\to2`$ from below take the signed set of speeds. Equality $`q=2N`$ cannot recur since $`\Delta(2N)\ge1/2`$. For $`q/N\to1`$ from above take the positive list. Use $`T_q`$ as in Section 2. Then

```math
\sum_{h\bmod q}|T_q(h)-1|=o(N). \tag{18}
```

In the signed case every unit class is represented, since a missing one gives clearance at least $`2/q\ge1/N`$ at the inverse fraction. In the positive case the one-sided shift of Section 2 shows that for any sufficiently small fixed $`\epsilon>0`$ all unit classes $`0<h<q`$ with $`h/N<1-8C\epsilon`$ are represented for all large $`N`$. Let $`\epsilon\downarrow0`$. Nonunits cost $`o(N)`$ and the total count is $`l(N-1)=q+o(N)`$, proving (18).

Use the boxes $`B,B'`$ of Section 8. In the signed case use $`q-a h`$ as there and in the positive case use $`q+a h`$. Choose $`u>0`$ small compared with $`\xi_0/M`$ and the constant $`c`$ as in Section 8. In the positive case the whole range of $`q+a h`$ lies just above $`N`$, so (12) applies. In the signed case (11) applies just below $`2N`$. In both cases, by the sieve of Section 8, for $`\gg N`$ integers $`h\in[uN,2uN]`$ all of these denominators, $`a\in B`$, have some multiple in $`V`$, and some multiple of $`a h`$ with multiplier at most $`K_0`$ also belongs to $`V`$. All high multipliers are at most $`K_0`$ since $`q\pm a h>N`$. The sieve is valid uniformly because $`\Delta(q)\to0`$ makes $`q`$ coprime to the fixed $`W`$ eventually.

For every such $`h`$, the distinct representatives counted in (16) now give

```math
\sum_{t\in B'}T_q(t h)\ge |B|+|B|/K_0.
```

In the positive case use the positive representatives $`j(q+a h)`$, which are distinct from the low representatives by size. By (15), the right side is at least $`|B'|+|B|/(2K_0)`$. But for every fixed $`t\in B'`$, the residues $`t h`$ are distinct as $`h`$ varies in the stated interval. Summing the excess over the $`\gg N`$ choices contradicts (18). This proves Theorem 3 by contradiction.

## Appendix A. Recording large Fourier coefficients

We may pass to further subsequences of any given subsequence. Use $`A_N`$ from Section 1 and write $`\widehat A_N(\theta)=\sum_a A_N(a)\exp(2\pi i a\theta)`$.

We construct a compact metrizable abelian group

```math
G=\widehat{\mathbb Z}\times K,\qquad K=\operatorname{Hom}(\Gamma,\mathbb R/\mathbb Z),
```

where $`\Gamma`$ is a countable rational vector space with the discrete topology and $`K`$ has the topology of pointwise convergence. Its characters are the elements of $`\Gamma`$. We use additive notation for group elements and multiplicative notation for circle-valued characters. Haar measures on compact groups are normalized. The maps $`\Phi_N:\mathbb Z\to G`$ below are homomorphisms whose first coordinate is the usual embedding of the integers. They have these properties.

* The counting measures $`N^{-1}\sum_{a\in\mathbb Z}\delta_{(a/N,\Phi_N(a))}`$ converge on compactly supported continuous functions to $`dx\,dr`$, with $`dr`$ Haar measure on $`G`$.
* Every frequency sequence $`\xi_N`$ with $`|\widehat A_N(\xi_N)|\gg N`$ has a further subsequence on which $`\xi_N`$ differs modulo one by $`O(1/N)`$ from the frequency of a fixed character pulled back along $`\Phi_N`$.

Here is an explicit construction. For each positive integer $`m`$ cover

```math
\{\theta:|\widehat A_N(\theta)|\ge N/m\}
```

by $`O_C(m^3)`$ arcs of radius $`1/(mN)`$. Indeed the derivative is $`O_C(N^2)`$, so the arcs of sufficiently small radius $`c_C/(mN)`$ about a maximally $`1/(mN)`$-separated set of such frequencies are disjoint and have $`|\widehat A_N|\ge N/(2m)`$ throughout. Apply Parseval. Enumerate the centers, filling unused entries by zero, and choose bounded real lifts. This gives countably many bounded real sequences.

By diagonal selection, for every rational linear combination $`x_N`$ of these sequences and every rational $`r`$ we may assume $`N(x_N-r)`$ converges in the extended real line. Take the rational span of the sequences modulo the subspace consisting of sequences of the form $`r+O(1/N)`$ with $`r`$ rational. Choose representatives $`\beta_{l,N}`$ for a basis of this quotient. Let $`\Gamma`$ be the rational vector space of finite lists of coefficients on this basis, and define the second coordinate of $`\Phi_N(a)`$ by

```math
\gamma\longmapsto a\sum_l\gamma_l\beta_{l,N}\pmod1,\qquad \gamma\in\Gamma.
```

Every center sequence is within $`O(1/N)`$ of a character frequency, since the rational part is recorded in $`\widehat{\mathbb Z}`$. This proves the second property. Every fixed nontrivial character frequency $`\theta_N`$ has $`N\|\theta_N\|\to\infty`$. For a nonzero basis combination this follows from independence and the diagonal choice, since the possible nearby integers are bounded. For a nonzero rational frequency it is immediate. The geometric sum and approximation by characters prove the first property.

Passing to a weak limit,

```math
N^{-1}\sum_a A_N(a)\delta_{(a/N,\Phi_N(a))}\longrightarrow F(x,r)\,dx\,dr,
  \qquad 0\le F\le1,\quad \int F=l.
```

In the signed case $`F(-x,-r)=F(x,r)`$ almost everywhere. In both cases the support is in $`[-C,C]`$ in the real coordinate. For every continuous compactly supported $`0\le B\le1`$ put $`B_N(a)=B(a/N,\Phi_N(a))`$. Then

```math
\limsup_N N^{-1}\|\widehat A_N-\widehat {B_N}\|_\infty\le\|F-B\|_1. \tag{A1}
```

Indeed take a subsequence and maximizing frequencies where the left side has a positive limit. If the contribution of $`A_N`$ is bounded below in magnitude on this scale, the second property gives a fixed character frequency within $`O(1/N)`$ after extraction. If instead the contribution of $`B_N`$ is bounded below, approximate $`B`$ uniformly on a fixed compact range by a finite sum of characters with continuous compactly supported real-coordinate coefficients. The geometric sum bound, after approximating each coefficient by interval steps, gives the same conclusion for some character, allowing its inverse. Passing to a further subsequence, the scaled frequency error converges to a real number. Weak convergence against that character times the limiting real exponential gives (A1).

For the fixed families $`Q_{i,N}`$ of Section 2 and each nonzero integer $`k`$ we have

```math
\lim_N\frac1{N|Q_{i,N}|}\sum_{q\in Q_{i,N}}\sum_a A_N(a)A_N(a+kq)
  =\int\!\!\int F(x,r)F(x+k y,r+k c)\,dx\,dr\,d\nu_i(y,c).
```

Indeed approximate $`F`$ in $`L^1`$ by the continuous functions $`B`$ above, all supported in $`[-C-1,C+1]`$ on the real coordinate. By Fourier inversion and Cauchy–Schwarz, replacing $`A_N`$ by $`B_N`$ in the left numerator costs at most

```math
\|\widehat A_N-\widehat {B_N}\|_\infty
  \left(\|\widehat A_N\|_2+\|\widehat {B_N}\|_2\right)
\|\widehat{\mathbf1_{Q_{i,N}}}(k\,\cdot)\|_2
  \ll_C N\|\widehat A_N-\widehat {B_N}\|_\infty.
```

Here the $`L^2`$ bounds follow from Parseval. The continuity of $`B`$ and compactness of the translated family give convergence of the inner correlation for $`B_N`$ divided by $`N`$ to the limiting integral uniformly in the translation parameters. The integral with $`F`$ is continuous as well by $`L^1`$ continuity of translation. Its uniform difference from the integral with $`B`$ is at most $`2\|F-B\|_1`$. Now apply (A1), divide by $`N|Q_{i,N}|\gg_i N^2`$, and approximate arbitrarily well at fixed $`i`$.

For the single-period sum in (3), if $`H`$ is a compactly supported continuous test, the second bound of (2) gives

```math
\frac1N\sum_a H(a/N,\Phi_N(a))\left(\sum_j A_N(a+jq)-1\right)=O_{C,H}(\epsilon_i),
```

since the support meets only boundedly many periods. In each summand indexed by $`j`$ reindex $`a`$ to $`a+jq`$. The test becomes $`H(x-jy,r-jc)`$ at $`(y,c)=(q/N,\Phi_N(q))`$. Only finitely many $`j`$ matter and weak convergence is uniform over the compact family of these translated tests. Consequently the limiting integral satisfies the same bound at every point of $`\operatorname{supp}\nu_i`$. This is the assertion used in Section 2.

## Appendix B. Real and residue tests

Fix a real shift $`s`$. A pair $`(c,r)\in G^2`$ is primitive if the profinite coordinates have no common prime divisor. For almost every $`(y,x,c,r)`$ with $`y>0`$ and $`(c,r)`$ primitive, there exist integers $`e,j`$ not both zero with

```math
z=-e x+j y>0,\qquad F^+(z,-e r+j c)=1,\qquad |e+s z|\le y. \tag{B1}
```

In the signed case we may instead use $`z=e x+j y`$ of either sign, $`F(z,e r+j c)`$, and $`e\ge0`$ by negation.

To prove this take $`y=q/N,x=h/N`$ with $`q,h`$ coprime and choose $`p h\equiv-1\bmod q`$. At the time

```math
t=p/q+s/(Nq)
```

a positive speed $`v`$ with $`\|v t\|\le(1+\gamma)/N`$ gives some $`e\equiv pv\bmod q`$ with $`|e+s v/N|\le(1+\gamma)y`$. Thus $`v=-e h+j q`$. The signed version uses $`p h\equiv1`$ instead.

Use bounded rectangles in $`(y,x)`$ bounded away from $`y=0`$. For any fixed $`\gamma>0`$, on all but $`o(N^2)`$ primitive integer pairs in the rectangle there must be such a speed. Indeed a failure gives an interval of radius $`\gg_{\gamma,C} N^{-2}`$ of strict clearance, by the speed bound. The original reduced fractions have mutual spacing $`\gg N^{-2}`$, each has bounded multiplicity since $`h`$ varies over a bounded number of residue periods, and the shift moves them by $`O(N^{-2})`$. Thus the intervals have bounded overlap, and the assertion follows from $`D_N\to0`$. In an unshifted test one can instead take a smaller radius to get disjoint intervals at distinct fractions.

There are only finitely many possible forms on the rectangle, because $`|z|\le C`$ bounds $`e`$ and then $`j`$. Approximate $`F^+`$ in $`L^1`$ by a binary step function $`B`$ on products of real intervals and group continuity sets, with real support in $`[0,C]`$. Such approximations exist by regularity, using balls with null boundary. The normalized number of disagreements of the corresponding finite speed indicators with $`B(a/N,\Phi_N(a))`$ converges to $`\|F^+-B\|_1`$ by weak convergence and binarity. Each disagreement for a fixed nonzero form $`-e h+j q`$ affects only $`O(N)`$ pairs in the rectangle. For the step function the limiting grid count is the integral over $`(y,x,c,r)`$ by the unweighted counting property on the two independent integer variables. One may first impose primitivity only at primes up to a fixed $`P`$, because the error from larger primes is

```math
O(N^2/P+N\log N)
```

by summing $`(O(N/p)+1)^2`$ over primes up to a constant times $`N`$, with corresponding limiting probability $`O(1/P)`$. Every nonzero linear form has bounded density in the real variable on a fixed rectangle and in the group variable. The latter follows since multiplication by a nonzero $`a`$ acts invertibly on $`K`$ and has image of index $`|a|`$ on $`\widehat{\mathbb Z}`$. Hence the step boundaries pull back to null sets. The inequalities have only finitely many real line boundaries. For $`e=0`$ the test of the error reduces to $`|sj|\le1+\gamma`$, a constant condition throughout $`y>0`$ even at equality. Replacing $`B`$ by $`F^+`$ in the integral costs $`O(\|F^+-B\|_1)`$ by the same density bound. Approximating arbitrarily well and letting $`\gamma\downarrow0`$ proves (B1).

When the model is a finite union of intervals in residue classes modulo $`m`$ and itself has vanishing measure of strict clearance, we can use the test at **every** fixed real $`(y,x)`$, taking closures of the nonempty intervals and requiring only that the two specified classes $`c,r`$ have no common prime divisor with $`m`$. Indeed those residue classes permit a positive density of primitive pairs on every open rectangle. Sieve first at finitely many additional primes, with positive limiting product $`\prod_{p\nmid m}(1-p^{-2})`$, and use the preceding large-prime bound. A failure with closed intervals persists on a rectangle with uniform margin by local finiteness. This contradicts the bounded-overlap count above.

## Appendix C. Ordering and the signed interval classification

For the signed period $`l=2`$, put $`f_{r,j}(x)=F(x+2j,r+jb)`$ and $`S_r(x)=\sum_j j f_{r,j}(x)`$. Write $`\delta_i=2-y_i>0`$. By Section 6 we have

```math
\sum_j f_{r,j}(x-j\delta_i)\ge1=\sum_j f_{r,j}(x).
```

Multiply by any nonnegative smooth compactly supported $`\psi`$, integrate, subtract the right side, divide by $`\delta_i`$ and let $`i\to\infty`$. Changing variables in each summand gives

```math
\int S_r(x)\psi'(x)\,dx\ge0.
```

Thus $`S_r`$ has a nonincreasing representative. For example convolve with a smooth nonnegative approximate identity and pass to the limit at Lebesgue points. The same argument for $`l=1`$ on compact subintervals of $`(0,1)`$ reverses the conclusion because $`y_i>1`$. This proves the ordering used in Sections 6 and 7.

In the signed case $`S_r`$ is integer-valued almost everywhere and $`|x+2S_r(x)|\le C`$. Directly from its definition and symmetry,

```math
S_{r+b}(x+2)=S_r(x)-1,\qquad S_{-r}(-x)=-S_r(x)
```

almost everywhere. Let $`U_r`$ be the upper endpoint of the half-line where $`S_r\ge0`$ and $`L_r`$ that for $`S_r\ge1`$. These are finite and bounded in terms of $`C`$. Then $`L_r\le U_r`$, $`L_r=-U_{-r}`$ by symmetry, and $`U_r=2+L_{r-b}=2-U_{b-r}`$ by translation. The set $`S_r=0`$ is the interval with endpoints $`L_r,U_r`$ up to a null set and is precisely where $`F(x,r)=1`$.

Use integer indices $`i`$ for the classes $`ib\bmod m`$, and write

```math
u_i=U_{ib},\qquad L_i=-u_{-i}=u_{i+1}-2,\qquad I_i^*=(L_i,u_i).
```

In particular $`u_i+u_{1-i}=2`$ and $`u_{i+1}\le u_i+2`$. An index is active if $`L_i<u_i`$. All these data are periodic with period $`m`$. For inactive indices the interval is empty. The positive part of the model has strict lonely measure tending to zero, since adding or deleting $`o(N)`$ speeds changes this measure by at most $`2o(N)/N`$. Work with this model from now on.

Use the signed test of Appendix B with $`q`$ in class $`b`$, $`h`$ in class $`i b`$, and $`x=h/N`$, $`y=q/N`$. For every $`y>0,x,s\in\mathbb R`$ there must be $`e\ge0`$ and $`j`$ with

```math
z=e x+j y\in\overline{I^*_{ei+j}},\qquad |e+s z|\le y
```

at an active class, requiring $`j\ne0`$ when $`e=0`$.

We first have $`u_0\ge1`$. Otherwise take $`q`$ divisible by $`m`$ with $`q/N`$ in a fixed interval inside $`(\max(0,u_0),1)`$. All positive multiples of $`q`$ have class zero and lie above its upper endpoint. All reduced fractions with this denominator give strict clearance with a fixed margin, contrary to the preceding count. In particular 0 is active. Also $`u_1=2-u_0`$ implies

```math
u_j\le 2j-u_0\qquad (j\ge1).
```

Thus for $`q\equiv b\bmod m`$ and $`y\ge2`$, no nonzero multiple of $`q`$ even meets a closed active interval.

### C1. Opening gaps above two

Fix an active $`i`$. Write $`k\ge1`$ for the distance to the preceding active index $`i-k`$. At $`y=2+\delta`$, $`\delta>0`$, the closed active intervals

```math
\overline{I_{i+j}^*}-j y,\qquad j\in\mathbb Z,\quad i+j\ \text{active},
```

are pairwise disjoint. Indeed at $`y=2`$ the right endpoint for index $`j+1`$ is the left endpoint for index $`j`$ by $`L_i=u_{i+1}-2`$. Empty intervals collapse to points. Increasing $`y`$ separates consecutive active intervals by at least $`\delta`$, in the same order. In particular the open interval

```math
x=u_i+t\delta,\qquad 0<t<k,
```

is a gap between the terms $`j=0`$ and $`j=-k`$.

Take $`0<\delta<1`$. In the unshifted test of Appendix B the possibilities $`e=0,1`$ are excluded, and $`e\ge3`$ is too large. Thus for every $`(t,\delta)\in(0,k)\times(0,1)`$ there is an integer $`j`$ with

```math
2x+jy\in\overline{I^*_{2i+j}},\qquad 2i+j\ \text{active}. \tag{C1}
```

This integer is unique by the same separation applied at index $`2i`$. Only boundedly many $`j`$ can occur and each defines a relatively closed subset of the rectangle. Connectedness implies the integer $`j`$ is constant on the rectangle.

For $`0<\delta<1/2`$ the number $`z=2x+jy`$ in (C1) satisfies $`|z|\le4C\delta`$. Otherwise take $`s=\operatorname{sgn}(z)/(4C)`$ in Appendix B. The same possibilities $`e=0,1`$ are absent, $`e\ge3`$ gives $`|e+s z'|\ge 3-1/4>y`$ for any candidate $`z'`$, and the unique candidate for $`e=2`$ now has $`|2+s z|>y`$. This contradicts the shifted test.

Letting $`\delta\to0`$ at fixed $`t`$ gives $`2u_i+2j=0`$. Each active upper endpoint $`u_i`$ is therefore an integer. The inactive ones are integers too, by the rule $`u_{i+1}=u_i+2`$ and periodicity. Substituting $`j=-u_i`$ into (C1) gives, at every active index $`i`$,

```math
a=2i-u_i\ \text{is active},\qquad
[-u_i,\,2k-u_i]\subseteq\overline{I^*_a}. \tag{C2}
```

Here we took $`\delta\to1`$ and allowed $`0\le t\le k`$ by closure.

It follows that

```math
u_j\le j\qquad(j\ge1). \tag{C3}
```

We have already seen this for $`j=1`$. At a first failure $`j\ge2`$, integrality and the slope bound force $`u_{j-1}=j-1`$ and $`u_j=j+1`$. Then $`j-1`$ is inactive. Let $`i\ge j`$ be the first active index at or after $`j`$. Propagating along the inactive indices gives $`2i-u_i=j-1`$, contrary to (C2). This proves (C3).

### C2. The positive speeds at height one

By (C3), if $`q\equiv b\bmod m`$ and $`y=q/N>1`$, no positive multiple of $`q`$ meets a closed active interval. For any $`0<x<1`$ and any integer $`r`$ there must be $`j\ge0`$ with

```math
x+j\in\overline{I^*_{r+j}},\qquad r+j\ \text{active}. \tag{C4}
```

Suppose otherwise. Take $`y>1`$ sufficiently close to 1, use $`h\equiv rb\bmod m`$, $`\ell h\equiv-1\bmod q`$ and set $`s=1/(4C)`$. For positive speeds the residue $`-1`$ would require $`z=x+jy`$ with $`j\ge0`$, excluded by the failure of (C4) and continuity. Residue $`+1`$ has $`z=-x+jy\ge y-x`$, so $`1+s z>y`$ for $`y`$ sufficiently close to 1. Residues of magnitude at least two have clearance in grid units at least $`2-1/4>y`$, and zero is impossible. This contradicts Appendix B.

All endpoints are integers. Thus every positive unit cell $`(j,j+1)`$ belonging to the interval at index $`i`$ supplies the index $`r=i-j`$ in (C4). Each residue $`r\bmod m`$ must be supplied, and the total number of positive cells over one period is exactly $`m`$ since the positive part of the profile has integral one. Consequently every residue is supplied exactly once. On the integer line this means that the nonempty sets of consecutive integers

```math
J_i=[\,i-u_i+1,\ i-\max(0,L_i)\,]\cap\mathbb Z,\qquad i\ \text{active},\quad u_i>0, \tag{C5}
```

partition $`\mathbb Z`$. Indeed $`J_{i+m}=J_i+m`$.

No active interval has $`L_i>0`$. Otherwise let $`j=i+k`$ be the next active index. We have $`u_j=L_i+2k>0`$. The left end of $`J_j`$ is $`i-L_i+1-k`$, at most the right end $`i-L_i`$ of $`J_i`$. By disjointness the entire $`J_j`$ must therefore lie strictly to the left of $`J_i`$. In particular $`L_j>0`$, since otherwise its right endpoint would be $`j>i`$. Iterating gives nonempty sets moving strictly left as their indices increase without bound, impossible because the endpoints $`u_i,L_i`$ are bounded. Symmetry applied at $`-i`$ also rules out $`u_i<0`$ for an active interval.

If an active interval had $`L_i=0`$, then $`u_i>0`$, and at the next active index $`j=i+k`$ we would have $`u_j=2k`$. Both $`J_i`$ and $`J_j`$ would contain $`i`$, another contradiction. By symmetry $`u_i=0`$ is impossible as well. Thus every active interval contains the origin in its interior.

It now follows from (C5) that $`u_i`$ is exactly the distance to the preceding active index, since $`J_i`$ ends at $`i`$. By symmetry $`-L_i=u_{-i}`$ is the distance to the next active index.

### C3. The sum of two consecutive active indices

Let $`S\subseteq\mathbb Z`$ be the periodic set of active indices. If $`p<i`$ are consecutive in $`S`$ and $`k=i-p`$, then $`u_i=k`$ and (C2) becomes

```math
p+i\in S,\qquad [-k,k]\subseteq\overline{I^*_{p+i}}.
```

Consequently both gaps adjacent to $`p+i`$ in $`S`$ are at least $`k`$.

Take $`g`$ the maximum gap. A run of $`\ell`$ consecutive gaps equal to $`g`$, starting at an active index $`a`$, yields a run of $`2\ell`$ such gaps starting at $`2a`$. Indeed the sums of adjacent pairs are $`2a+(2j+1)g`$ for $`0\le j<\ell`$, and at each sum both neighboring gaps have to be exactly $`g`$ by maximality. Starting with any maximum gap and iterating gives arbitrarily long runs. By periodicity every gap is $`g`$. As $`0\in S`$, we have $`S=g\mathbb Z`$ and $`g\mid m`$. The active intervals are precisely $`(-g,g)`$, so $`g\le C`$. Since $`b`$ is a unit, the corresponding positive model is $`g\{1,\ldots,N-1\}`$.
