# Preparing and freezing the relative equations

[Main results and proof index](README.md)

Use the notation and assumptions of [Growing §1](growing.md#1-statement). The main point is to keep every loss relative to P while counting labels on the scale N.

## 1. Typical labels and pairs

Let $`\Omega_P(n)`$ count prime factors with multiplicity at primes $`\le P^{20}`$ of any nonzero integer n. For fixed $`s>0`$ and any $`L\ge1`$,

```math
\sum_{1\le n\le L}\big(\tau_P(n)^s+(3/2)^{\Omega_P(n)}\big)
  \ll_s L(\log P)^{O_s(1)}. \tag{1}
```

For each multiplicative function expand using its nonnegative prime-power increments and count multiples of each divisor by $`L/d`$. At a prime p the Euler factor is $`1+O_s(1/p)`$, also at 2 since $`3/2<2`$. Use the reciprocal prime sum. In particular for any fixed A outside $`O_A(LP^{-A})`$ integers we have

```math
\Omega_P(n)\le C_A\log P,\qquad \tau_P(n)\le P^{o(1)}. \tag{2}
```

For the second inequality use successively higher fixed moments and choose the exponent decreasing to zero slowly enough. These statements hold uniformly in L.

For each positive-weight triple write $`d=[d_x,d_y,d_z]`$ for the least common multiple and use the divided integer labels

```math
X_i=v_i d/G=(d/d_{v_i})l_{v_i}\le NP^{1+o(1)}.
```

The common factor $`G/d`$ is an integer since $`d_{v_i}\mid G`$. All normalized coefficients, $`u_i`$ and pair heights are unchanged. We may enforce (2) on the $`X_i`$ with one fixed large constant, and on every nonzero

```math
rX_i+sX_j,\qquad 1\le |r|,|s|\le P^2. \tag{3}
```

The loss in weight is $`O(N^2 P^{-2})`$. Indeed split by all three denominators and the two coefficients. In each split a label in one position has a distinct integer value, and at a pair each value of the form has $`O(N)`$ preimages. Apply (2) up to $`NP^4`$ and use the pair bounds and the subpower size of K. A fixed $`A=30`$ suffices. Here and below constants in (2) are independent of the denominators and of the labels, including any common large factor G.

## 2. A band and the recovery question

If the conclusion fails, select a dyadic band in $`\log h`$ as in [Freeze preparation](../freeze/preparation.md), now using $`\epsilon=1/2000`$ and

```math
(\log P)^\epsilon\le T=o(\log P),\qquad T/2\le\log h\le T,\qquad
H=e^T,\qquad B=\log T.
```

There are $`O_\epsilon(B)`$ possible bands, with B comparable up to fixed factors among them. Thus we can retain at least $`N^2/B^2`$ weight. Here $`D^C K^C=\exp(O_C(B^3))`$ for fixed C.

Call an integer admissible if it is positive, at most H and its part on primes $`\le\exp(B^2)`$ is at most $`\exp(T/B)`$. We impose the following on this band, keeping at least $`N^2/(2B^2)`$ weight.

* The absolute normalized coefficients are admissible.
* At the divided labels, $`(a'_i,X_j X_k)\le\exp(T/\sqrt B)`$ for any permutation. Consequently every pair of **original** coefficients has gcd $`H^{o(1)}`$.
* The largest label is at most $`H^4`$ times the smallest.

For the first assertion the smooth-divisor sum in [Freeze preparation §1](../freeze/preparation.md#1-divisors-of-the-normalized-coefficients) costs at most $`K\exp(-T/B^3+O(B^3))`$ per opposite pair. Each nonzero integer with $`\Omega_P(n)\ll\log P`$ has $`\exp(O_\epsilon(T/B))`$ admissible divisors, by listing its small part and at most $`T/B^2`$ remaining factors drawn from $`O(\log P)`$ primes. This applies to (2) and (3), products of two labels, and every nonzero integer of magnitude $`\le P^{10}`$. For the second assertion sum the opposite-divisor estimate over admissible divisors at a fixed opposite pair, allowing all D possible denominators of the completing label when specifying the $`X_j,X_k`$. The cost is $`H^{o(1)}\exp(-T/\sqrt B)`$ with the positive term in its logarithm $`O_\epsilon(T/B+B^3)`$. The gcd conclusion follows since $`(a_j,a_k)`$ divides $`X_i`$ by primitivity and $`u_j,u_k`$ are coprime.

For the third assertion the [fixed-slope bound](../freeze/preparation.md#2-the-cost-at-a-fixed-ratio) holds at every pair. For example at $`y,z`$ fix the reduced ratio of b and c with numerator and denominator $`r,s`$ up to sign. Their common multiplier has $`H^{o(1)}`$ possibilities, and $`a\mid rX_y+sX_z\ne0`$. In the unit logarithmic bin $`e^{t-1}<h\le e^t`$, the number of choices for $`|a|`$ is at most

```math
e^{\sigma t}\prod_{\substack{p\mid rX_y+sX_z\\ p\le H}}
(1-p^{-\sigma})^{-1}
  \le \exp(\sigma t+o(T)),
  \qquad \sigma=1-\epsilon/2.
```

Indeed (3) bounds the number of primes by $`O(\log P)`$, so the logarithm of the product is $`O_\epsilon((\log P)^{\epsilon/2})`$. Allow the D choices in the divided labels and sum the individual bound $`1/h`$. The total at this pair and ratio is at most $`\exp(-\epsilon T/5)`$. If $`x<z/H^4`$, then $`|y/z+c/b|<H^{-3}`$, admitting at most one such ratio. Apply this at each ordering. The fixed-ratio estimate persists on every subfamily.

On this prepared family let

```math
L(x,y;r)=\sum_{z:\ b'=r} w(x,y,z).
```

For each order of the three roles and each fixed $`\zeta>0`$ we claim some $`\delta>0`$ gives

```math
\sum_{x,y,z:\ L(x,y;b')<H^{-\zeta}} w(x,y,z)
  \le N^2 H^{-\delta}. \tag{4}
```

Under failure restrict to the indicated triples on a subsequence with weight at least $`N^2H^{-o(1)}`$. **Only now**, fix all three denominators by pigeonholing at cost $`D^3=H^{o(1)}`$. Divide by $`G/d`$ and write the new labels as $`x,y,z`$ from here until §4. Divide weights by K, if necessary, so all opposite-divisor bounds have constant one. This preserves both the weight lower bound and the low loads. The sum of all weights at any pair is now at most one.

## 3. Freezing and paths

Use [Freeze paths](../freeze/paths.md) with the following choice of activation probabilities at the anchor x,

```math
\rho_p=\frac{1}{B(1+\log p)}\quad(p\le H),
  \qquad \rho_p=0\quad(p>H).
```

Write $`M_v=x/(x,v)`$ and $`M_*=\gcd_v M_v`$ in any connected component of the graph of edges $`y,z`$ at x. We can retain $`H^{-o(1)}`$ of the weight such that

```math
M_v/M_*\le P^{o(1)} \tag{5}
```

at every vertex of each component, also after further splitting or pruning.

Indeed the primes with nonzero valuation difference $`\Delta_p`$ of the two gcds on an edge divide $`u_yu_z`$ and hence are at most H. Their weighted sum $`\sum\Delta_p\log p`$ is at most $`2T`$. Keep the same random dyadic lengths and shifts at active primes as in the cited proof. Requiring the smallest length at least $`2\Delta_p`$ with the two valuations in one interval costs probability at least $`\rho_p/(2J)`$ per required prime, where $`J=O(B)`$ is the number of possible lengths. For the m different required primes, $`m=O(T/B)`$ by $`m!\le H^2`$. Thus

```math
\sum_{\Delta_p>0}\log(1+\log p)
  \le m\log(1+2T/m)=O(T\log B/B)
```

with zero cost when $`m=0`$. Survival at all these primes costs a factor at most $`\exp(O(T\log B/B))`$. Their total contribution to the logarithmic loss in (5) is at most $`8T`$. For the remaining primes the expected loss bound is at most

```math
\sum_p\rho_p\nu_p(x)\log p\le C_A\log P/B
```

by (2). Discard the entire anchor graph when the total cost exceeds $`8T+2C_A\log P/B`$. Conditional on the required primes this keeps probability at least $`1/2`$ for each edge. Independent choices and averaging prove (5), exactly as in Freeze paths.

Now apply the local copy construction of [Freeze recovery §2](../freeze/recovery.md#2-divisors-and-the-choice-of-local-factors). Its divisor bound (4) is needed there only on the own coefficients and on products of residuals of size at most $`P^{10}`$ here. Both are covered by §2 above. In choosing the slowly vanishing parameters one need only dominate $`\log P`$ in place of $`\log N`$ since the number of bands for either residual is $`O(T+1)`$. We record the resulting data explicitly.

* Edges join copies of $`(x,y)`$ to copies of $`(x,z)`$ indexed by positive local factors $`F_y\mid b'`$, $`F_z\mid c'`$ respectively. Each edge is assigned once. Their total weight remains $`\ge N^2H^{-o(1)}`$. The residuals $`r_y=b'/F_y`$, $`r_z=c'/F_z`$ have magnitudes $`H^{e_y+o(1)},H^{e_z+o(1)}`$ uniformly, with $`e_y\ge\zeta`$, $`e_z\ge0`$, $`E=(e_y+e_z)/2>0`$ after passing to a subsequence.
* There are $`\eta,\sigma\to0`$, $`\sigma\le\eta^2`$, $`\sigma T\to\infty`$, such that the admissible divisor bound on integers $`\le P^{10}`$ is $`H^{o(\sigma)}`$. The incident weight at each copy is between $`H^{-3\sigma}`$ and one. The weight there with own residual divisible by $`s>H^\eta`$ is at most $`H^{-100\sigma}`$. The weight with opposite residual divisible by s is at most $`1/s`$ for every $`s\ge1`$.

For any fixed $`0<\beta\le2`$ take even length

```math
m=(\beta+o(1))\frac{\log P}{ET}.
```

At each step restrict both new residuals to have gcd $`\le H^\eta`$ with the product of the preceding absolute residuals. This product is at most $`P^{2\beta+o(1)}`$ by alternation. As in [Freeze-short §4](../filtered-winners/freeze-short.md#4-weight-of-paths-and-of-a-specified-product) the excluded degree is $`o(H^{-3\sigma})`$. Write S and R for the products of signed departing and arriving residuals. The sum of products of edge weights over allowed paths from **each** chosen starting copy lies between $`P^{-o(1)}`$ and one. Moreover

```math
|S|,|R|=P^{\beta+o(1)},\qquad (S,R)\le P^{o(1)}, \tag{6}
```

and from that copy the weight with any specified R is at most $`P^{-\beta+o(1)}`$. Indeed the gcd costs at most $`H^{2\eta+o(1)}`$ at each step by the two restrictions and the within-step bound. Each arriving residual in absolute value is an admissible divisor of $`|R|`$, giving at most $`(2H^{o(1)})^m=P^{o(1)}`$ lists. Each list costs at most $`1/|R|`$ by summing recursively using the opposite-divisor bound. The degree lower bound gives $`(H^{-3\sigma}/2)^m=P^{-o(1)}`$.

The two alternatives in [Records](records.md) contradict this construction. This proves (4).

## 4. The last count

Return to the full prepared family of §2, **before** any choice of denominator triple or rescaling of weights. Use (4) for all six orders with $`\zeta\downarrow0`$ sufficiently slowly. Removing the exceptional triples retains at least $`N^2/(3B^2)`$ weight. At each ordered pair only $`KH^\zeta=H^{o(1)}`$ choices of own coefficient remain. At fixed $`x,y`$ and given $`u_x,u_y,u_z`$ these choices give $`H^{o(1)}`$ possibilities for a and b. For each and each of the D choices of the last denominator, $`c'`$ is a signed admissible divisor of $`aX_x+bX_y\ne0`$. Thus (3) and §2 give at most $`H^{o(1)}`$ completions z.

Use [Freeze counting](../freeze/counting.md) with $`\epsilon=1/2000`$. The expanding block and valuation estimates (3)–(5) there use the original labels and weights, the two constant pair bounds, the fixed-ratio bound and the lower weight just obtained. In particular each label lies in a bounded pair position, so the block argument needs no constant at the third pair. Take a fixed common rescaling at the two bounded positions and, if necessary, a fixed splitting of the lists into at most N labels. All constant losses can be absorbed since the selected weight is $`\gg N^2/B^2`$.

The final count there uses a bound on the available primes for the factors $`S_i`$ on primes $`>T^{1000/\epsilon}`$. At any fixed pair of labels i,j allow D choices of the third denominator. Then all three $`u_k`$ divide $`X_i X_j`$ and are $`\le H`$. There are $`O(\log P)=O(T^{1/\epsilon})`$ candidate primes by (2), so (6) of that count still has a bounded Euler product for the $`S_k`$ at exponent $`1/10`$. The other factors are counted on the actual labels exactly as there, using valuation cuts and the median at each prime. The extra factor $`D=H^{o(1)}`$ is harmless. The three pair counts on a final dyadic band $`h_0\le h<2h_0`$ therefore give

```math
h_0^3\le\exp(o(T))h_0^{3(1-\eta_*)}
```

for fixed $`\eta_*>0`$, impossible since $`\log h_0\ge T/2-O(1)`$. This proves the growing estimate.
