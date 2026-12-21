# Rounding residue counts at powers of five

**AI-assisted computational preprint for independent review, 16 December 2026.** This note gives weight bounds for the [finite question](../README.md#a-finite-question). It also gives a way to transfer calculations on words of length five to every power of five. The main theorem concerns individual ranks. The final section combines them without requiring nesting.

**Update.** [A sharp jump at four fifths](../five-matches/) improves the upper rows of the density range to $`1/3`$ for all $`x>4/5`$. It also [improves the averaging result](../five-matches/README.md#6-what-this-buys-across-ranks) to $`r\le29/165`$. The bounds here show what follows from the count tables alone and supply part of the stronger proof.

**Theorem.** Let $`G=\mathbb Z/5^e`$, with $`e\ge1`$, and $`x=|E|/|G|`$. Give mass $`\lambda`$ uniformly to $`5G`$ and $`1-\lambda`$ uniformly to the units. The following laws are feasible.

| Hypothesis | $`\lambda`$ |
| --- | --- |
| $`x>17/25`$ and $`E`$ misses a class modulo five | $`4/15`$ |
| $`x>18/25`$ and $`E`$ misses a class modulo five | $`3/11`$ |
| $`x>4/5`$ | $`17/53`$ |
| $`x>41/50`$ | $`19/59`$ |
| $`x>4/5`$ and every nonzero class contains at least a fifth of its elements in $`E`$ | $`1/3`$ |

In particular $`1/3`$ works for $`x\ge21/25`$. The integer computation in this proof uses 38 tables. The [progression argument](../five-progressions/) handles the complementary case where every class is represented. Combining the two gives the following uniform bounds.

| Hypothesis on $`x`$ alone | Feasible $`\lambda`$ |
| --- | --- |
| $`x>17/25`$ | $`4/15`$ |
| $`x>18/25`$ | $`3/11`$ |
| $`x>4/5`$ | $`17/53`$ |
| $`x>41/50`$ | $`19/59`$ |
| $`x\ge21/25`$ | $`1/3`$ |

Indeed for $`x>17/25`$ with all classes present apply the [descent theorem](../five-progressions/descent/). For $`x>18/25`$ with all classes present, the fraction of units in $`E`$ among all units exceeds $`(5\cdot18/25-1)/4=13/20>5/8`$. Apply the [unit theorem](../five-progressions/unit-history.md). At $`x\ge21/25`$ even the smallest first class has relative occupancy at least $`1/5`$.

These give an [averaging result for families of sets](#6-averaging-across-ranks) with an explicit remaining gap. Sections 2 and 3 give the transfer argument independently of those tables.

## 1. Paths and weights

Use the fourteen bins and the projections $`U,D`$ in the [finite question](../README.md). Thus at a pair $`(A,B)`$ take

```math
a\in A,\qquad b\in B,\qquad a+b\in E,\qquad
(a,b)\notin 5G\times5G.
```

The projection $`D`$ consists of $`b-a`$ and $`U`$ consists of $`2a`$. At bins below 4 or at least 11 use $`U=2A`$ instead. A left step takes subsets of the complements of $`U,D`$, in order. A right step reverses them. A path may stop in bins 12 and 13. It may also continue there.

By [the order-25 argument, Section 1](../order25/README.md), a law $`w`$ is feasible exactly when every finite path stopping at such a bin has

```math
\sum_{\mathrm{rows}}(w(A)+w(B)-1)-w(D_{\mathrm{last}})\le0. \tag{1}
```

In fact, summing the defining inequalities gives necessity. Conversely, at a state of loss $`L=w(A)+w(B)-1`$, take the supremum $`Q`$ of the left side over paths beginning there and stopping at a terminal bin. All states reach such a bin by allowing empty sets. If (1) holds, then $`Q\le\min(0,L)`$ by splitting off the first row. The table $`P=L-Q`$ works by concatenation and stopping.

All sets in the theorem contain a unit $`q`$. The uniform law is feasible by taking $`P=w(A\cap(q-B))`$. Pairs of sum $`q`$ are primitive. The maps $`a\mapsto 2a,q-2a`$ preserve the uniform measure, giving the terminal inequality and mapping the matched pairs into pairs missing both inputs of the next row. Their mass there is at most $`P'-L'`$. Convexity of (1) therefore permits any reduction of a proved $`\lambda`$ toward $`1/5`$.

Taking preimages under reduction to a smaller power of five preserves (1) on lifted paths. Indeed both projections lift exactly. For differences this follows by fixing a lift of a difference and choosing a lift of its first coordinate. We can thus take $`e\ge2`$. Put

```math
M=5^{e-2},\qquad
t_i=|E^c\cap(i+5G)|/M=f_i+\phi_i,
  \qquad f_i\in\mathbb Z,\quad 0\le\phi_i<1.
```

Each residue class has size $`5M`$ and $`\sum_i t_i=25(1-x)`$. We measure all sets within a class in units of $`M`$. If the point weights in these units are $`z`$ on class zero and $`v`$ on each other class, the total weight is $`W=5z+20v`$ and $`\lambda=z/(z+4v)`$. We multiply (1) by $`W`$.

## 2. Two rounding rules

Write $`R_s(X)=\lfloor X+1-s\rfloor`$ for $`0<s<1`$. We omit the null set of rounding and expansion ties. Then

```math
R_s(X)+R_{1-s}(5-X)=5,\qquad
\int_0^1 R_s(X)\,ds=X.
```

At a row use parameters $`s,t`$ on the two input vectors, respectively, and use $`s`$ on the doubles and $`t`$ on the differences. The next row takes $`(1-s,1-t)`$ after a left step and $`(1-t,1-s)`$ after a right step. Thus child counts always obey the corresponding upper bounds by complementary counts.

For the **alternating rule** take $`s=t`$. Define

```math
C=\{u\in[0,1]\text{ admitting a base-five expansion with fractional digits in }\{0,2,4\}\},
  \qquad \kappa(s)=\max(C\cap[0,s]),
  \qquad F_i(s)=f_i+\mathbf 1_{\phi_i\ge\kappa(s)}.
```

For the **opposite rule** take $`t=1-s`$ and use $`F_i(s)=f_i+\mathbf 1_{\phi_i\ge s}`$. In either rule, start with $`s`$ uniform on $`(0,1)`$. Every parameter in a fixed path remains uniform. A stationary upper bound $`F_i\ge\lceil t_i\rceil`$ suffices for either rule.

For $`F,a,b\in\{0,\ldots,5\}`$ take all sets $`H,A,B\subseteq\mathbb F_5`$ with those sizes. Among the pairs $`(u,v)\in A\times B`$ with $`u+v\notin H`$, let $`u(F,a,b)`$ be the minimum possible number of distinct first coordinates and $`d(F,a,b)`$ the minimum number of distinct differences. These are separate minima. They are nonincreasing in $`F`$.

**Transfer lemma.** In a first-digit pair $`(r,h)\ne(0,0)`$ put $`i=r+h\pmod5`$ and let $`a,b`$ be the rounded input counts in these classes. The following rounded counts are valid lower bounds for the contributions of this pair.

```math
\begin{array}{c|c|c}
  &\text{output class}&\text{lower bound}\\\hline
  \text{doubles}&2r&u(F_i(t),a,b)\\
  \text{differences}&h-r&d(F_i(s),a,b)
\end{array} \tag{2}
```

Take maxima over contributing pairs. In a pure step use the first counts themselves, with classes permuted by doubling. The bounds may use larger omission digits up to five. If there is at least one allowed sum in class $`i`$, then either projection also has rounded count at least $`(a+b-6)_+`$. Indeed a fixed allowed sum matches unrounded counts $`X,Y`$ in at least $`X+Y-5`$ units, injectively on both projections. Rounding this lower bound gives the assertion since $`X\ge a-1+s`$, $`Y\ge b-1+t`$.

Consequently any bound (1) for all paths in the rounded system, for almost every initial parameter, proves (1) for the original group by integration. It suffices to consider $`0<s<1/2`$ with both possible initial phases. The alternating rule switches phase at every step. The opposite rule switches phase on left steps and keeps it on right steps.

## 3. Proof of the transfer lemma

Inside a pair of first classes the remaining labels lie in the cyclic group of size $`5M`$. Carries translate the forbidden sums and differences and preserve all cardinalities. For this section use $`A,B`$ for the local inputs, $`H`$ for the forbidden sums and $`D`$ for the differences of pairs avoiding $`H`$.

### A polynomial inequality

If $`d'\ge|D|`$ and $`h'\ge |H|`$, then over $`\mathbb F_5`$

```math
(Y-X)^{d'}(Y+X)^{h'}\in (X^{|A|},Y^{|B|}). \tag{3}
```

To see this, use a primitive $`(5M)`$th root $`\zeta`$. The polynomial

```math
\prod_{j\in D}(Y-\zeta^j X)\prod_{k\in H}(XY-\zeta^k)
```

vanishes at $`(\zeta^u,\zeta^v)`$ for all $`u\in A,v\in B`$. Reduce by the monic polynomials in the two coordinates vanishing on this grid. The remainder vanishes identically by interpolation, and division stays over $`\mathbb Z[\zeta]`$. The map $`\zeta\mapsto1`$ to $`\mathbb F_5`$ exists since the cyclotomic polynomial at 1 is 5. After this reduction and replacing $`X,Y`$ by $`1+X,1+Y`$, the grid polynomials are $`X^{|A|},Y^{|B|}`$. Taking the lowest homogeneous term and multiplying by any extra powers gives (3).

The elementary [local check](check.py) verifies the two facts below by enumerating $`32^3`$ triples.

* When $`F<5`$ and $`b>0`$, the minimum $`u(F,a,b)`$ is $`a`$ for $`b>F`$ and $`(a+b-F-1)_+`$ otherwise. It is zero for $`b=0`$ or $`F=5`$.
* If $`d<d(F,a,b)`$ is a nonnegative integer, some $`i<a,j<b`$ with $`i,j\ge0`$ and $`i+j=d+F`$ have $`[Z^i]\,(1-Z)^d(1+Z)^F\ne0\pmod5`$.

### Residual coefficients

Put $`m=\lfloor Ms\rfloor`$ and $`n=\lfloor Mt\rfloor`$. In the opposite rule put $`k=m`$. In the alternating rule put $`k`$ equal to the largest integer at most $`m`$ with only even base-five digits. In both rules, with $`F=F_{r+h}(s)`$,

```math
|H|\le MF+k,
  \qquad [Z^m]\,(1-Z)^n(1+Z)^k\ne0\pmod5. \tag{4}
```

For the size bound in the opposite rule, if $`\phi_i<s`$ then $`M\phi_i`$ is an integer at most $`m`$. In the alternating rule, truncate an allowed expansion of $`\kappa(s)`$ after $`\log_5 M`$ places. Its numerator over $`M`$ has only even digits and is at most $`m`$, hence at most $`k`$. The remaining tail gives $`M\kappa(s)\le k+1`$. Thus if $`\phi_i<\kappa(s)`$ the integer $`M\phi_i`$ is at most $`k`$, as required. Equality $`M\kappa(s)=k+1`$ is possible, for instance at $`M=5`$, $`s=3/10`$ and $`k=0`$.

For the opposite rule $`n=M-1-m`$. The coefficient is $`\sum_j(-1)^j\binom n j\binom m j`$, a product of the corresponding one-digit sums modulo five by Frobenius. A one-digit sum vanishes only when the digits coincide and are odd, as checked in [check.py](check.py). Complementary digits avoid this case.

For the alternating rule $`n=m`$. If $`m=k`$, use $`(1-Z^2)^k`$ and the nonzero coefficient $`\pm\binom k{k/2}`$, whose base-five digit factors are all nonzero. Otherwise let $`P`$ be the place value of the most significant odd digit of $`m`$. Write $`m=(K+1)P+u`$, where $`0\le u<P`$ and $`K`$ has only even digits. Then $`k=KP+P-1`$ and the polynomial in (4) equals

```math
(1-Z^P)(1-Z^{2P})^K(1-Z)^u(1+Z)^{P-1}.
```

The last two factors have degree below $`P+u`$, so they contribute at degree $`u`$ only. Their coefficient there is $`(-1)^u2^u`$, since $`(1+Z)^{P-1}`$ agrees with $`1/(1+Z)`$ through degree $`P-1`$. The other coefficient is $`\pm\binom K{K/2}`$, again nonzero.

### Differences and doubles

Suppose $`d=R_t(|D|/M)<d(F,a,b)`$. Use (3) with $`d'=Md+n`$, $`h'=MF+k`$. Both exponents suffice by rounding and (4). Choose $`i,j`$ by the checked coefficient property. By Frobenius and (4), the coefficient at $`X^{Mi+m}Y^{Mj+n+k-m}`$ is nonzero. There is only one contributing coarse term because both residuals are in $`[0,M-1]`$. In fact $`n+k-m`$ is $`n`$ in the opposite rule and $`k\le n`$ in the alternating rule. Yet $`Mi+m<|A|`$ and $`Mj+n<|B|`$, a contradiction.

For doubles let $`J`$ consist of the elements of $`A`$ which yield no matched pair. Its complement within $`A`$ maps injectively to the doubled projection. Let $`u`$ denote the rounded count of these doubles and put $`j_0=a-u`$. Rounding both counts with parameter $`s`$ gives $`j_0\le\lceil |J|/M\rceil`$. Now use $`F=F_{r+h}(t)`$ and let $`k'`$ be the analogue of $`k`$ at $`t`$. We have $`J+B\subseteq H`$, $`|H|\le MF+k'`$ and $`k'\le n`$. Suppose $`F<5`$ and $`j_0,b>0`$. If $`j_0+b>F+1`$, choose $`0\le i<j_0,0\le j<b`$ with $`i+j=F`$. The coefficient at $`X^{Mi}Y^{Mj+k'}`$ in $`(X+Y)^{MF+k'}`$ is nonzero by $`F<5`$. This contradicts (3) on $`J\times B`$ with no difference factors. Thus $`j_0+b\le F+1`$ whenever $`j_0,b>0`$ and $`F<5`$. The checked formula for $`u(F,a,b)`$ proves (2).

### A refinement for strict bounds

The following optional improvement works when $`1\le F\le5`$ and the actual omitted mass in units of $`M`$ is strictly less than $`F`$. For any parameters $`s,t`$ and the same rounding rule on inputs and outputs as above, a lower bound on the rounded difference count is

```math
\min\{d(F-1,a,b),\ a+b-F-1\}. \tag{5}
```

Suppose $`d`$ were smaller. Write $`f=F-1`$. The checked coefficient property gives a nonzero term $`(i,j)`$ for the degrees $`d,f`$, with $`i<a,j<b`$ and $`i+j=d+f\le a+b-3`$. In (3) take degrees $`Md+n,Mf+M-1`$.

If any such term has $`i\le a-2`$, consider $`X^{Mi+M-1}Y^{Mj+n}`$. Its coefficient is nonzero by the same one-digit test as above with all first residual digits equal to 4. Both exponents lie below their required sizes. Otherwise take the term $`i=a-1`$, $`j\le b-2`$ and consider $`X^{Mi}Y^{Mj+M-1+n}`$. The residual factor contributes its pure $`Y`$ term. The only possible further contribution comes from $`(i-1,j+1)`$, which is absent or has zero coefficient. Both exponents are again too small. This proves (5).

In particular, if upper words $`P,Q`$ at $`s<1/2`$ dominate the actual words $`F(s),F(1-s)`$, then every digit with $`P_i>Q_i`$ satisfies $`t_i<P_i`$, since $`f_i\le Q_i`$. The bound (5) applies there in the phase using $`P`$ for differences.

## 4. Integer verification

The executable [count5.cpp](count5.cpp) accepts the following arguments.

```text
count5 z v groups mode weak words...
```

* In mode `s` each word is one stationary omission bound. In mode `a` or `o`, supply pairs of words $`P,Q`$ for the alternating or opposite rule, respectively. The word order is the order of the parameters $`s,1-s`$ on the first input, with $`0<s<1/2`$. Thus in `o`, doubles use the other word. Uppercase `A` and `O` add (5) for $`P_i>Q_i`$ in the first phase. Uppercase `S` adds (5) at every positive digit, requiring strict bounds there.
* With `weak` equal to 1, every class with omission bound five must contain at least one allowed sum. The test then uses $`(a+b-6)_+`$ for those pairs. With `weak` equal to 0 it imposes no such requirement.
* The standard bin relaxations with 1, 2 and 5 groups are those of [the order-25 calculation, Section 3](../order25/README.md). In the optional seven-group version, group consecutive pairs of bins in order. Take precisely the union of the edges from each pair and allow stopping only in the last group.

For each group and phase the checker uses an array indexed by two five-digit vectors with entries from zero to five. These index the two inputs. It computes the output lower bounds by enumerating the local sets once, then taking maxima of their contributions. Five bits having the first $`k`$ bits set encode a count $`k`$, so bitwise union takes maxima. Complementing the resulting counts in five and applying the edge orientation gives the child cap. In pure steps the permutation for doubling acts on the first input instead of its lower bounds.

For each array require that its entries are nonpositive and nondecreasing in each of the ten counts. At every profile $`c`$ of integer loss $`L(c)`$ require

```math
B_g(c)\ge L(c)+B_j(c')\quad\text{for every edge to cap }c',
  \qquad
B_g(c)\ge L(c)-w(\bar d)\quad\text{when stopping is permitted}.
```

Here $`w`$ is in integer units, $`\bar d`$ is the vector of difference lower bounds and $`B_j`$ uses the new phase. Induction on path length proves the required cost bound. The checker initializes each entry at the stopping bound raised to at least $`-W`$, or at $`-W`$ if stopping is forbidden. It takes successive maxima along the ten coordinates, then raises entries to meet the edge conditions. It rejects positive values. The final pass requires no increases at any edge, so the initial maxima on that pass certify monotonicity. All cost and loss entries fit the selected signed type, and the index range is $`6^{10}=60\,466\,176`$.

## 5. Coverage of the theorem

Use $`P_i=\min(5,f_i+1)`$ as a stationary word. A componentwise larger tested word suffices to prove the same estimate. We may rotate both words by multiplying their indices by a unit, preserving all rules and weights.

When $`\sum_i\phi_i<1`$ we can also use the alternating rule. Then the actual pair of words has the form

```math
F_i(s)=f_i+\mathbf 1_{h_i\ge1},\qquad
F_i(1-s)=f_i+\mathbf 1_{h_i=2},\qquad h_i\in\{0,1,2\}.
```

Here $`h_i=0`$ for $`f_i=5`$. At most one $`h_i`$ equals 2, and if one does, at most one further $`h_i`$ is positive. Indeed $`\kappa(1-s)\ge1/2`$ since $`1/2=0.222\ldots`$ in base five, and

```math
2\kappa(s)+\kappa(1-s)\ge1.
```

By reflection $`1-\kappa(1-s)`$ is the smallest point of $`C`$ at least $`s`$. In any complementary interval of $`C`$ the left endpoint is at least the length of the interval, directly from the digit construction. Thus the right neighbor is at most twice the left neighbor. This proves the inequality and hence the restrictions on increments.

For $`x>4/5`$ we have $`\sum t_i<5`$, so $`\sum f_i\le4`$ and every class contains an allowed sum. The coverage check tests the following possibilities.

* If $`\sum f_i\le3`$, use the stationary word. If $`\sum f_i=4`$, use all alternating pairs just described. Apart from rotations of $`f=00004`$, these tests give weights $`(2,1)`$.
* For $`f=00004`$ with $`t_4=4`$, the stationary word $`11114`$ suffices at $`(2,1)`$. For $`t_4>4`$ use $`11115`$ at $`(17,9)`$. For $`x>41/50`$ the sum of the fractional parts is below $`1/2`$, so $`F(1-s)=00004`$ and the pair $`11115,00004`$ works at $`(19,10)`$. These last two tests use the allowed sum in class four. All rotations follow.

If $`x>17/25`$ and a class is missed then one $`f_i=5`$ and $`\sum f_i\le7`$. When $`\sum f_i\le6`$, the stationary bounds work at $`(3,2)`$. This covers all $`x>18/25`$ with a missing class. For $`\sum f_i=7`$, the alternating pairs above work at $`(16,11)`$.

Run the following command in this directory to check the local algebra and coverage, build the C++17 executable and replay all 38 integer tables.

```sh
python3 -IB check.py --replay all
```

The options `--replay upper` and `--replay missing` run the two families separately. Omitting the replay option checks just the local algebra and coverage. The proof of the theorem uses only modes `s` and `a` and one or five groups. Add `--workers 3` to run up to three tables in parallel. Each worker may use about 2 GB of memory.

## 6. Averaging across ranks

Let $`m=5^e`$, and take sets $`E_k`$ of size $`k`$ for $`1\le k\le m`$. Let $`r`$ be the fraction of the $`m`$ sets that contain only multiples of five.

**Corollary.** The two requirements of [the finite question](../README.md#a-finite-question) hold at this modulus whenever

```math
r\le\frac{29817}{171985}.
```

The tail constant can be taken to be $`2\delta/3`$.

For each $`E_k`$ containing a unit use the uniform law as a baseline. For each of the others use mass zero on the multiples of five and the uniform law on the units. This second law is feasible by the same fixed-sum argument as in Section 1, since for $`q\equiv0\bmod5`$ the maps $`a\mapsto q-a,2a,q-2a`$ preserve the uniform distribution on units. The baseline average parameter is $`(1-r)/5`$.

Use the strongest bound in the second table of this paper at every rank above $`17m/25`$. This increases the average by at least

```math
\frac1{25}\left(\frac4{15}-\frac15\right)
  +\frac2{25}\left(\frac3{11}-\frac15\right)
  +\frac1{50}\left(\frac{17}{53}-\frac15\right)
  +\frac1{50}\left(\frac{19}{59}-\frac15\right)
  +\frac4{25}\left(\frac13-\frac15\right)
  =\frac{29817}{859925}.
```

Indeed the sum over the right endpoints $`k/m`$ of the increasing step function, divided by $`m`$, dominates its integral. Every set at these ranks contains a unit. The condition on $`r`$ therefore allows interpolation to average parameter $`1/5`$, giving the uniform law on the whole group. Every law in this interpolation gives at least $`2/3`$ to units, which suffice for the tail condition.

In general $`r`$ can reach $`1/5`$. The gap in the guaranteed average is at most $`916/171985`$. For example, extending the $`4/15`$ law to every $`x>3/5`$ would add $`2/375`$ to the integral and close the gap with $`94/12898875`$ to spare. We have no such extension here. Even the full conclusion at all powers of five would still require an argument for simultaneous dependence across distinct primes in the runner application.

OpenAI Codex and collaborating AI agents developed the arguments and checks under human direction. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
