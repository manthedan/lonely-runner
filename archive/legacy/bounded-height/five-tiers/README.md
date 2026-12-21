# Dyadic windows and averaging on powers of five

**AI-assisted computational preprint for independent review, 17 December 2026.** For every power of five, we can choose feasible laws at every rank so their average is exactly uniform. The allowed sums at different ranks can be chosen independently. The [proof of the averaging theorem](#averaging) combines seven density ranges. We give three bounds when one nonzero class is sparse, and a separate argument using two eight-term configurations.

Let $`G=\mathbb Z/5^j`$ with $`j\ge1`$. In the [finite question](../README.md#a-finite-question), write $`p_i(C)`$ for the fraction of the class $`i\bmod 5`$ lying in $`C`$. For positive prices $`z,d`$ put

```math
w=(z,d,d,d,d),\qquad M(C)=\sum_iw_ip_i(C),\qquad W=z+4d.
```

Thus $`M/W`$ is uniform on each of $`5G`$ and its complement, with mass $`z/W`$ on $`5G`$.

## Three bounds for one sparse class

Suppose $`E`$ misses a nonzero class and $`x=|E|/|G|>78/125`$. Multiply all labels by a common unit so the missing class is 4. Then $`t_i=5(1-p_i(E))`$ satisfies

```math
t_0+t_1+t_2+t_3=20-25x<22/5.
```

In particular every class except 4 is represented.

**Proposition.** If $`t_v\ge3`$ for some $`v\in\{1,2,3\}`$, the following laws are feasible whenever $`x>x_0`$.

| $`x_0`$ | $`z`$ | $`d`$ | Mass $`z/W`$ | Scales $`\ell`$ | Certificates for $`v=1,2,3`$ |
|---|---|---|---|---|---|
| $`78/125`$ | 67 | 48 | $`67/259`$ | 2 | [21](21.gz), [22](22.gz), [23](23.gz) |
| $`63/100`$ | 77 | 54 | $`77/293`$ | 3 | [31](31.gz), [32](32.gz), [33](33.gz) |
| $`16/25`$ | 13 | 9 | $`13/49`$ | 4 | [41](41.gz), [42](42.gz), [43](43.gz) |

Take $`u=1,2,1`$ for $`v=1,2,3`$ respectively. Let $`T`$ consist of the integers

```math
2^r j,\qquad 0\le r<\ell,\quad -4\le j\le4,\qquad
v+2^rju\not\equiv4\pmod 5.
```

Take any $`q\in E`$ in class $`v`$. We can find $`h\equiv u\bmod5`$ with $`q+hT\subseteq E`$. In fact the only multiple of five in $`T`$ is zero, and in each of the other three represented classes there are $`\ell+1`$ offsets. This count can be checked by listing $`T`$ as in [average.py](average.py). For uniform $`h`$ in the prescribed class, each nonzero offset gives a uniform label in its class. The probability of any failure is at most

```math
\frac{\ell+1}{5}\sum_{0\le i\le3,\ i\ne v}t_i
  <\frac{\ell+1}{5}(17-25x_0)\le1.
```

Only the existence of this configuration is used below.

## Finite path test

A row has inputs $`A,B\subset G`$ and score $`L=M(A)+M(B)-W`$. Write $`D`$ for all $`b-a`$ from $`a\in A,\ b\in B,\ a+b\in E`$ with at least one coordinate a unit. Write $`U`$ for all $`2a`$ from these same pairs. In a pure row, whose bin $`i`$ is below 4 or above 10, enlarge $`U`$ to $`2A`$. The bins are $`0,\ldots,13`$.

* A left step from $`i<7`$ leads to bin $`2i`$ or $`2i+1`$ and inputs contained in $`U^c,D^c`$, respectively.
* A right step from $`i\ge7`$ leads to bin $`26-2i`$ or $`27-2i`$ and inputs contained in $`D^c,U^c`$.

In this normalization feasibility means that every finite path ending in bin 12 or 13 has total score at most the final $`M(D)`$. This path condition is equivalent to the finite table test. Every bin can reach a terminal bin, as seen from the displayed transitions, and one may use empty inputs on an extension. Thus no positive cycle is possible. The maximum of zero and the scores of paths ending in each state, divided by $`W`$, gives the required table. Conversely, the table inequalities telescope along any path.

The symbol of a bin is its direction bit (right is one) plus twice its pure bit. A context records the symbols of three consecutive bins of a path. It describes the middle bin. From four consecutive bins draw an arc $`(o,t)`$ between their two overlapping contexts. Also draw $`(o,*)`$ when the third bin is 12 or 13. We score a row on an arc whose target describes it, using $`*`$ at the final row. Every path allows this choice, by adding two preceding bins and one following bin as necessary. Each bin has a predecessor and a successor. These extra bins need no inputs.

## Words and marks

In this section and the next, $`x`$ denotes a sampled label. The scales $`a`$ are $`1,2,\ldots,2^{\ell-1}`$ taken in powers of two. For each scale put $`I=\{-2,-1,0,1,2\}`$ and $`e=v/(au)`$ in $`\mathbb F_5`$. At phase $`r`$ sample $`x`$ uniformly in digit $`rau`$, and take the words

```math
A_i=\mathbf1_A(x+iah),\qquad B_i=\mathbf1_B(q-x-iah),\qquad i\in I.
```

When $`A_i=B_j=1`$, $`a(i-j)\in T`$ and $`(r+i,e-r-j)\ne(0,0)`$ modulo five, mark the double slot $`i`$ and difference slot $`i+j`$. They certify $`2x+2iah\in U`$ and $`q-2x-(i+j)ah\in D`$. In a pure row also mark double slots with $`A_i=1`$.

For a nonterminal context $`t`$, put $`\sigma=1`$ for left or $`-1`$ for right. Use transfers to scales $`b\in\{a/2,a,2a\}`$ in the list. If $`a=b`$ take shifts $`\delta=0,\pm a`$. Otherwise use $`\delta=0`$. The child center is $`2x-\delta h`$ for left or $`q-2x-\delta h`$ for right. Retain these slots when their target indices are in $`I`$.

* A double slot $`i`$ maps to index $`(2\sigma ai+\delta)/b`$ of the first child word on the left, the second on the right.
* A possible difference slot $`j`$ maps to $`(\sigma aj+\delta)/b`$ of the other child word.

We may discard any transfer without slots of both kinds. Each retained mark forces a zero at the corresponding child position.

Use a nonnegative increasing function $`g_{t,a,r,b,\delta}`$ of subsets of the retained slots. Sum their values on the marked subsets over outgoing transfers to obtain $`F_t`$ for the current scale and phase. At the child, sum the same functions over incoming transfers on slots showing child zeros, obtaining $`G_t`$. Every center map is bijective and takes uniform labels in the parent phase to uniform labels in the corresponding child phase. In particular the phase correspondence is a permutation. Denote the sum over scales and phases of conditional means by brackets. We get

```math
\langle F_t\rangle_{\mathrm{parent}}\le\langle G_t\rangle_{\mathrm{child}}.
```

At a terminal arc take $`F_*`$ to be a sum of nonnegative prices over the marked differences, with price total $`w_s`$ on digit $`s=v-(2r+j)au`$ over all scales, phases and possible difference slots $`j`$. Since each such difference is uniform in its digit, $`\langle F_*\rangle\le M(D)`$.

## Local inequalities and cancellation

On every arc $`(o,t)`$ choose signed coefficients $`\alpha_{a,r},\beta_{a,r}`$ with sums $`w_s`$ over $`rau=s`$ for each coefficient family. Choose constants $`c_a`$ summing to zero, and functions $`R_a`$ of a phase and two four-letter words. Also choose a function $`H_a`$ for each adjacent pair of scales $`a,2a`$, evaluated on the digit of $`x`$ and the two words restricted to the common physical indices $`aI\cap 2aI`$. The same letters are sampled there at both scales when using the same $`x`$. All these coefficients and functions may depend on the arc. Set $`H_a=0`$ when the pair is absent.

The certificates impose the following for every scale, phase and word pair.

```math
\begin{aligned}
  &\alpha_{a,r}(A_0-1)+\beta_{a,e-r} B_0+c_a+G_o\\
  &\quad +R_a(r,\mathrm{prefix})-R_a(r+1,\mathrm{suffix})
    +H_a-H_{a/2}\ \le\ F_t.
\end{aligned}
```

The first two terms contribute $`L`$ under brackets, and the constants contribute $`5\sum_a c_a=0`$. The prefix and suffix terms cancel by translating $`x`$ by $`ah`$, and the $`H`$ terms cancel between adjacent scales by identical sampling in the same digit. This yields $`L+\langle G_o\rangle\le\langle F_t\rangle`$. Sum along the path and use the transfers and nonnegativity of the initial $`G_o`$ to get feasibility.

## Two configurations for nineteen floor words

Suppose digit four is missing, $`x>78/125`$ and the floors $`f_i=\lfloor t_i\rfloor`$ for $`0\le i\le3`$ satisfy

```math
f_0+f_1+f_2+f_3=4,\qquad \max_i f_i\le2.
```

In this case $`x\le16/25`$ because the four omissions sum to at least four.

**Proposition.** Under these assumptions the law with $`z=78,d=55`$ is feasible. It assigns mass $`39/149`$ to $`5G`$.

### Finding two configurations

We claim that for each $`a=1,2`$ we can find $`q_a\equiv4`$ and $`b_a\equiv a`$ modulo five such that

```math
q_a+b_a S\subseteq E,\qquad S=\{-4,-3,-2,-1,1,2,3,4\}.
```

The two choices can be made independently. The center $`q_a`$ itself is outside $`E`$.

If every class had size one, the four represented classes would have zero omissions, contrary to the floor sum. Write $`|G|=25N`$ for a power $`N`$ of five. In class $`i`$, for $`0\le i\le3`$, there are $`H_i=Nt_i=Nf_i+r_i`$ omitted elements with $`r_i`$ a nonnegative integer. We have $`\sum_i r_i<2N/5`$. Fix $`a`$. In the grid $`q_a=4+5X,\ b_a=a+5Y`$ modulo $`25N`$, a shift $`s\in S`$ excludes $`H_{4+as}`$ values of $`X+sY`$ modulo $`5N`$, using first-class subscripts modulo five.

By the proof of the [monic projection criterion](../five-progressions/transversal.md#a-common-test), it suffices that

```math
\prod_{s\in S}(X+sY)^{H_{4+as}}
\notin(X^{5N},Y^{5N}) \quad\text{over }\mathbb F_5.
```

This criterion uses only the classes occurring in the list. By Frobenius the product is $`P_a(X,Y)^N R(X,Y)`$, where

```math
P_a(X,Y)=\prod_{s\in S}(X+sY)^{f_{4+as}},
  \qquad R(X,Y)=\prod_{s\in S}(X+sY)^{r_{4+as}}.
```

Each nonzero slope occurs twice modulo five, so $`P_a`$ has degree eight and $`R`$ has degree below $`4N/5`$. The coefficient $`\kappa_a`$ of $`X^4Y^4`$ in $`P_a`$ is nonzero modulo five for every allowed floor word and both values of $`a`$. Indeed, if a floor is two, then some slope $`j`$ occurs with exponent four in $`P_a`$. Replace $`X`$ by $`X-jY`$. The ideal $`(X^5,Y^5)`$ is preserved by this invertible substitution. The transformed polynomial is $`X^4`$ times four linear factors with nonzero slopes, so its $`X^4Y^4`$ coefficient is nonzero. Thus the original polynomial also lies outside this ideal. At degree eight, only $`X^4Y^4`$ can survive. If no floor is two, all four are one, and $`P_a=(X^4-Y^4)^2`$ has middle coefficient $`-2`$. The loop in [average.py](average.py) independently checks all nineteen words at both orientations.

Modulo $`(X^{5N},Y^{5N})`$ only $`\kappa_a X^{4N}Y^{4N}R`$ remains, and all its monomials have both exponents below $`5N`$. This proves the claim.

### Verifying the weight

Use the previous word inequalities with the following changes. Let $`v=4,u=1`$, and use the two scales $`a=1,2`$. At scale $`a`$ use its own $`q=q_a`$ and $`h=b_a/a`$ in $`G`$, so that $`h\equiv1\bmod5`$. The words have six sites $`I=\{-2,-1,0,1,2,3\}`$, and the prefix and suffix each have five. In the marking rule replace the offset condition by $`i-j\in S`$, retaining the test that the two input digits are not both zero. These marks certify the projections because their sums are $`q_a+(i-j)b_a`$.

Use only transfers within the same scale, with shifts $`0,\pm a`$, and set all $`H`$ terms to zero. The sums for the input coefficients, the constants and the terminal prices still run over both scales together. Hence each transfer and each prefix cancellation uses a single fixed configuration. The remaining summation uses only uniform sampling within each digit. The same proof gives feasibility from the [certificate](1111.gz) with 1,966,080 word inequalities.

## Averaging

**Theorem.** For every $`m=5^j`$, $`j\ge1`$, the two estimates of the [finite question](../README.md#a-finite-question) hold for arbitrary $`E_1,\ldots,E_m`$ of the prescribed sizes. One can take $`b_\delta=2\delta/3`$.

For the baseline assign the uniform law when $`E_k`$ contains a unit and the uniform law on units otherwise, as in the [fixed-sum argument](../five-counts/README.md#6-averaging-across-ranks). If $`r`$ is the fraction of ranks with no unit, the mean mass assigned to multiples of five is $`(1-r)/5`$. We have $`r\le1/5`$ since only ranks $`k\le m/5`$ can have no unit.

At $`x=k/m>376/625`$ the following masses are feasible, in each case uniform on both parts. All sets at these ranks contain a unit.

| Range of $`x`$ | Mass |
|---|---|
| $`(376/625,78/125]`$ | $`1/4`$ |
| $`(78/125,63/100]`$ | $`67/259`$ |
| $`(63/100,16/25]`$ | $`39/149`$ |
| $`(16/25,33/50]`$ | $`13/49`$ |
| $`(33/50,7/10]`$ | $`4/15`$ |
| $`(7/10,4/5]`$ | $`3/11`$ |
| $`(4/5,1]`$ | $`1/3`$ |

* If every nonzero class occurs, use [four unit sums](../five-four/) for the first row, since the relative density among units exceeds $`(376/625-1/5)/(4/5)=251/500`$. Above $`78/125`$, the [progression tests](../five-progressions/) give $`4/15`$ when the zero class occurs and $`3/11`$ otherwise.
* With a missing nonzero class, use the [quarter bound](../five-quarter/) for the first row. For the next three rows apply the sparse proposition if any of $`t_1,t_2,t_3`$ is at least three. Apply the two-configuration proposition for the nineteen floor words just treated. In all other cases use the [balanced omission bounds](../five-balanced/). Above $`33/50`$ use the [right-step theorem](../five-ring/).
* For both types above $`7/10`$ use the [seven-tenths theorem](../five-tenths/), and above $`4/5`$ use [matched steps](../five-matches/).

A stronger mass can always be reduced to the tabulated one by interpolation with the uniform law for the same $`E_k`$. This uses convexity of the original finite system after establishing feasibility for the actual set. In particular there is no need for different rounded projection tests to share minimizers.

The increase over the baseline is zero up to $`376/625`$ and then equals the tabulated value minus $`1/5`$. It is nondecreasing, so the right endpoint sum over $`k/m`$ divided by $`m`$ dominates its integral. The integral is

```math
\frac1{25}+\frac{48926}{27857878125}.
```

This exceeds $`r/5`$. A common interpolation between the baseline and increased laws therefore gives average mass exactly $`1/5`$ on the multiples of five and hence the uniform law on $`G`$. Each individual law gives at least $`2/3`$ to units. The tested event contains all units and at least $`\delta m`$ ranks occur in the tail, proving the stated estimate. This conclusion concerns powers of a single prime. The cofinal sequence of moduli in Conjecture F would require estimates involving several primes together.

## Integer replay

From this directory run the following with Python 3.10 or later and assertions enabled.

    python3 -IB check.py
    python3 -IB average.py

The ten compressed files are newline-separated integers. Prices in each file are normalized to $`d=1`$ and then multiplied by a common positive denominator. The file begins with the denominator and scaled zero price. The remaining entries are the $`H`$ tables, the increasing functions, and the coefficients, $`R`$ tables, constants and terminal prices. The [checker](check.py) rebuilds the 22 contexts and 48 arcs, checks every required monotonicity and sign, checks the summed coefficients and tests 8,601,600 word inequalities with integer arithmetic. The [arithmetic check](average.py) verifies the offset counts, the union bounds, the nineteen coefficient tests for both orientations and the integral. The referenced results have their own proofs and checks.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The finite checks use exact arithmetic. The mathematical reductions have no formal verification. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
