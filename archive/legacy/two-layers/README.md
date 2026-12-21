# Two ranges of reduced heights outside the two groups

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

In an almost cover with two separated groups, suppose the remaining speeds win intervals of total length at most slightly above one and both groups have fewer than half the speeds by a fixed absolute margin. The exterior winning length must then occur in two distinct ranges of reduced heights. In the lower range we find three nearly linear grids whose steps have large pairwise reduced ratios. We also exclude some simple arithmetic relations between the group steps. The proof uses averages of the retained hits and a fractional matching on two independent lists of time shifts.

## 1. Statement

Use [the two-group hypotheses (A)](../two-resonances/README.md#1-statement) with the same parameter $`R`$. In particular $`V`$ is an almost cover by at most $`N`$ positive integer speeds. Apart from $`o(N)`$ discards we have a disjoint partition into $`W_1,W_2,E`$, with

```math
\begin{aligned}
  D_i(v)&=\max(v/B_i,s_i/\gcd(s_i,v)),\\
  D_i(v)&\le R^{o(1)}\quad(v\in W_i),\qquad
    D_i(w)\ge R^{1-o(1)}\quad(w\in E),\\
  B_1&\le B_2,\qquad L=\operatorname{lcm}(s_1,s_2)\ge NB_1R^{-o(1)}.
\end{aligned}
```

Always use $`M_V`$ for the length won in the full list by electing the least speed at each center. Define

```math
H_L(v)=\frac{\max(L,Nv)}{\gcd(L,v)}.
```

Thus $`H_L(v)`$ is the larger of the denominator and $`N`$ times the numerator of $`v/L`$ in lowest terms.

**Theorem.** There are absolute constants $`\kappa,\delta,\lambda>0`$ with the following property. Suppose

```math
|W_i|<(1/2-\kappa)N\quad(i=1,2),\qquad
\beta=M_V(E)\le 1+\delta.
```

Then $`L=NB_1R^{o(1)}`$ and there is a sequence $`\epsilon_N\to0`$ for which eventually

```math
\begin{aligned}
  M_V(\{v\in E:H_L(v)\le N^2R^{\epsilon_N}\})&\ge\lambda,\\
  M_V(\{v\in E:H_L(v)\ge N^{2+\delta}\})&\ge\lambda.
\end{aligned} \tag{1}
```

The first set can further be restricted to a union of $`R^{o(1)}`$ grids of length at most $`NR^{o(1)}`$, with $`v/\gcd(v,L)=NR^{o(1)}`$ and $`Nv/L\ge R^{-o(1)}`$. The second set can further be restricted to $`D_1(v),D_2(v)\ge N^{\delta/2}`$. No restriction on the largest speed is imposed.

The upper range follows by adding the costs of separate divisibility and speed conditions. Its proof needs only the single-group case of the exterior comparison. The lower range records extra information about the grids already found by the [two-group proof](../two-resonances/README.md).

**Further restrictions in the lower range.** Define $`q_i(v)=s_i/\gcd(s_i,v)`$ and $`U(v)=\max(1,Nv/L)`$.

* [A strict correlation at one time](one.md) bounds the excess of exterior hits on the joint misses. It includes the case when the exterior mean tends to one.
* [Avoiding two tests](projection.md) finds positive winning length with $`q_1(v)q_2(v)U(v)=N^2R^{o(1)}`$ and large orders against prescribed integers. One test restricts $`q_2`$ and the other restricts $`q_1`$ together with the speed.
* [A second test on the smaller group](matching.md) allows three tests at once by constructing weights supported on the misses. The balanced case uses a speed cutoff and two observation times.
* [Restrictions on the step ratios](consequences.md) shows that $`L/s_1`$ cannot be a prime power times an integer at most $`R^{1/4}`$. The repeated test gives further restrictions involving two primes. We also get three grids, each of length $`NR^{o(1)}`$ and carrying winning length at least $`R^{-o(1)}`$, whose steps $`g,g'`$ satisfy $`\max(g,g')/\gcd(g,g')\ge R^c`$ pairwise for an absolute $`c>0`$.

## 2. Both groups persist

Use $`m=\lfloor .51N\rfloor+1`$, let $`g_*`$ be the largest divisor holding on at least $`m`$ speeds of $`V`$, and let $`B_*`$ be the $`m`$-th smallest speed in $`V`$. Both ranks exist eventually by [the common-start bound](../torus-lines/README.md#the-direction-that-almost-covers).

Apply the [reduction preserving winners](../weighted-returns/normalization.md#1-the-reduced-list) with $`X=\exp((\log\log N)^4)`$. It gives an almost cover $`V'`$ and an integer $`c`$ with $`cV'\subseteq V`$. For every subset $`U`$ of $`V'`$,

```math
M_{V'}(U)=M_V(cU)+o(1),\qquad
\max\{v/B_*,g_*/\gcd(g_*,v)\}\le N^{o(1)}
  \quad(v\in cV').
```

Use the induced partition and replace $`s_i,B_i`$ by $`s_i/\gcd(c,s_i),B_i/c`$. All conditions (A) persist and the reduced list satisfies [the height representation (5)](../two-resonances/comparison.md#1-setup).

For sufficiently small absolute $`\delta`$ each $`W_i`$ contributes $`\gg N`$ speeds to $`cV'`$. Otherwise pass to a subsequence losing all but $`o(N)`$ of one group. Use the remaining group as the core in [the retained comparison (11)](../projection-cuts/turnover.md#1-a-comparison), and use the surviving exterior $`E`$ with winners in $`V'`$. Its length is at most $`1+\delta+o(1)`$. The [single-test case of (7)](../two-resonances/comparison.md#3-reducing-to-absolute-matches) gives exactly the needed estimate for both times, without a grid restriction. If no group remains the estimate is the unconditional mean bound. The comparison forces more than $`.51N`$ core speeds, a contradiction.

Set $`G_i=\operatorname{lcm}(s_i,g_*)`$. The surviving original speeds $`v\in W_i\cap cV'`$ satisfy

```math
\frac{G_i}{\gcd(G_i,v)}\le N^{o(1)},\qquad
v\le \min(B_i,B_*)N^{o(1)}.
```

For each possible denominator $`q=G_i/\gcd(G_i,v)`$ the speed is a multiple of $`G_i/q`$. Summing over all integers up to the uniform bound on $`q`$ and using the lower bound on the number of speeds gives

```math
G_i\le \frac{\min(B_i,B_*)}{N}N^{o(1)}. \tag{2}
```

## 3. Which conditions cost more than one

In the rest of the argument $`\log_N`$ has base $`N`$. Decrease $`\delta`$ so that $`1+2\delta`$ is within the allowance of [simultaneous restrictions by winning mass](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass). Give a divisibility condition $`q\mid v`$ the cost $`M_V(\{v:q\nmid v\})`$, and a speed condition $`v\le B`$ the cost $`M_V(\{v:v>B\})`$.

Let $`Q`$ be the lcm of all prime powers dividing $`L`$ of cost at most $`1+2\delta`$, using one for the empty lcm. Then

```math
Q/\gcd(Q,g_*)\le N^{o(1)}. \tag{3}
```

Indeed use simultaneous restrictions with all those prime powers and $`g_*`$, whose cost is at most $`.98`$, and with a vacuous speed condition. Taking an admissible loss $`A_N=N^{o(1)}`$, for example $`\lfloor\log\log N\rfloor!`$, gives an almost cover of multiples of

```math
\operatorname{lcm}(Q,g_*)/
\gcd(\operatorname{lcm}(Q,g_*),A_N).
```

At least $`m`$ speeds satisfy this, so the displayed divisor cannot exceed $`g_*`$. This proves (3). The same theorem with the smallest speed cutoff of cost at most $`1+2\delta`$ shows that any such cutoff is at least $`B_* N^{-o(1)}`$. For existence of the smallest positive cutoff, the [occupancy bound](../uniform-turnover/README.md#3-the-number-of-occupied-intervals) gives $`M(V)>1+2\delta`$ eventually on decreasing $`\delta`$ if necessary.

## 4. Adding the costs

Use one weighted family of conditions for each $`i`$. In family $`i`$ take

```math
p^h\mid v,\qquad \nu_p(G_i)<h\le\nu_p(L),
```

with weight $`\log_N p`$. These two families are disjoint, since $`\operatorname{lcm}(G_1,G_2)`$ is divisible by $`L`$. Every prime power in family $`i`$ divides $`s_j`$ for $`j\ne i`$. In family two also take the speed conditions

```math
v\le B,\qquad L/N<B\le\min(B_2,B_*),
```

with weight measure $`d\log_N B`$ and the empty interval interpreted as usual.

Each family has total weight at least $`2-o(1)`$. The prime powers have weight $`\log_N(L/\gcd(L,G_i))`$. By (2) and $`L\ge NB_1R^{-o(1)}`$ this is at least

```math
2+\log_N((L/N)/\min(B_i,B_*))-o(1).
```

This is at least $`2-o(1)`$ for the first family. The speed conditions make up any shortfall for the second family. By §3 the conditions of cost at most $`1+2\delta`$ have total weight $`o(1)`$ in each family. Discard them and restrict the remaining weights in each family to have total $`2-o(1)`$ and at most two, allowing fractional weights.

Write $`\mu_i=M_V(W_i)`$. The contribution to family $`i`$ from failures in $`W_i`$ is at most $`2\mu_i`$. For each $`v\in W_j`$, $`j\ne i`$, the total weight it fails in family $`i`$ is $`o(1)`$. Indeed the prime powers it fails have total weight at most $`\log_N(s_j/\gcd(s_j,v))`$, and any speed failures cost at most $`\log_N^+(Nv/L)`$ in family two, where $`v\in W_1`$ and hence $`Nv/L\le R^{o(1)}`$. The $`o(N)`$ discarded speeds cost $`o(1)`$ as well.

Let $`a(v)`$ be the weight failed by $`v`$ in the two restricted families combined, and let $`dM_V`$ put the original winning length of each speed at that speed. Thus

```math
\begin{aligned}
  \int_E a(v)\,dM_V(v)
  &\ge 4(1+2\delta)-2(\mu_1+\mu_2)-o(1)\\
  &\ge 2\beta+8\delta-o(1)
\end{aligned}
```

since $`\mu_1+\mu_2+\beta\le2`$. But $`a(v)\le4`$ and

```math
a(v)\le\log_N(L/\gcd(L,v))+\log_N^+(Nv/L)
  =\log_N H_L(v).
```

Taking $`\delta<1/4`$, the weight of $`a(v)\ge2+2\delta`$ in $`E`$ is at least $`2\delta`$ eventually. Otherwise the integral is at most $`(2+2\delta)\beta+4\delta`$, contradicting the lower bound since $`\beta\le1+\delta`$. Each such speed fails weight at least $`2\delta`$ in each family. The first family contributes at most $`\log_N D_2(v)`$ and the second at most $`2\log_N D_1(v)+o(1)`$ since $`L\ge NB_1R^{-o(1)}`$. This proves the upper range.

## 5. Locating the resonant grids

Use $`\kappa`$ from [the two-group theorem](../two-resonances/README.md#1-statement), and take $`\delta`$ also small enough for its proof. The notation $`\lesssim`$ and $`\asymp`$ here allows losses $`R^{o(1)}`$. We check exactly which labels the [arithmetic inverse](../two-resonances/resonance.md#1-a-quantitative-convention) locates.

Fix $`\epsilon>0`$. Repeat the [greedy removal](../two-resonances/README.md#3-the-two-time-test) in $`V'`$ but only among exterior labels $`w`$ satisfying

```math
H_L(cw)\le N^2R^\epsilon,\qquad
NR^{-\epsilon}\le\frac{cw}{\gcd(cw,L)}\le NR^\epsilon,\qquad
Ncw/L\ge R^{-\epsilon}.
```

Thus at most $`R^\epsilon`$ grids of length $`NR^\epsilon`$ are needed. We claim that (7) of [the comparison](../two-resonances/comparison.md#1-setup) still holds on the entire exterior left after removal. All masks are the original ones in $`V'`$.

Indeed a failure produces absolute matches and we use precisely [the scale changes](../two-resonances/comparison.md#4-dropping-the-common-factor-in-the-match) there. Denote the parameters after making the common factor $`S`$ explicit in §2 of that calculation by $`S t_i`$ and $`\widetilde B_i`$. We have

```math
\begin{gathered}
L'=L/\gcd(L,c),\qquad L'\mid S\ell,\qquad
\ell=\operatorname{lcm}(t_1,t_2),\\
L'\gtrsim NB_1/c,\qquad
\min_i\widetilde B_i\lesssim B_1/c.
\end{gathered}
```

The absolute matches are on labels $`w'=D w/S`$ with $`D\lesssim1`$ fixed on the block. After this change the group moduli are $`t_i`$ and the height parameters are $`\max(1,D\widetilde B_i/S)`$. In the arithmetic inverse the fixed frequency orders have size $`\lesssim1`$. Thus the lcm $`\Gamma=gAB`$ used in (3)–(4) there divides $`\ell`$ with quotient $`\lesssim1`$. By those formulas, on a collection of $`\gtrsim N`$ distinct labels in a grid of length $`\lesssim N`$ we have

```math
S\ell\asymp N\min_i\widetilde B_i,\qquad
  \frac{w'}{\Gamma}=\frac{c_0}{g}\frac z{\alpha\delta'},\qquad
\gcd(z,\alpha\delta')=1,\quad z\asymp N,\quad
\alpha\delta' T\asymp N^2,\quad T\gtrsim1,
```

writing $`\delta'`$ for the second divisor and $`c_0=\gcd(gd,w')`$ in that calculation. In the first relation we used $`\widetilde B_i\gtrsim S`$. Both $`d`$ and $`gd/c_0`$ have size $`\lesssim1`$.

We have $`L\mid cS\ell`$ and $`cS\ell\lesssim NB_1\lesssim L`$, giving $`L\asymp NB_1`$. Now

```math
\frac{cw}{L}=\frac{cS\ell}{DL}
  \frac{\Gamma}{\ell}\frac{c_0}{g}
  \frac z{\alpha\delta'}.
```

Each factor preceding the last is a ratio of integers of size $`\lesssim1`$. Consequently the reduced numerator of $`cw/L`$ is $`\asymp N`$ and its reduced denominator is $`\asymp\alpha\delta'\lesssim N^2`$. Also $`Ncw/L\asymp T\gtrsim1`$. All three restrictions used in the greedy removal hold on these labels. Undoing the scale change to $`w`$ gives an integer grid of length $`\lesssim N`$ by the last paragraph of the cited comparison. This contradicts the stopping rule and proves the claim.

Now [the same additive error argument](../two-resonances/README.md#4-the-cost-of-the-additive-error) gives an absolute positive lower bound on the winning mass removed, independent of $`\epsilon`$. In particular the comparison must fail on the full exterior, since otherwise that argument would apply with zero removed mass. The preceding computation on any failing subsequence gives $`L\asymp NB_1`$. To see this globally, any subsequence violating the relation by a fixed power of $`R`$ would itself force a failure of comparison on a further subsequence.

Multiply the grid steps by $`c`$ and use the uniform preservation of winning length from §2. Taking $`\epsilon`$ to zero sufficiently slowly yields the first range of (1) and the asserted grids. Taking $`\lambda`$ to be the lesser of the two lower bounds completes the proof.

## 6. Finite checks

Run the [standalone checks](check_layers.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_layers.py
```

These checks exercise the finite steps of the proof on 67,218 matching matrices and 4,608 shifted comparisons, together with 125,000 order products, 625,000 comparisons of grid steps and 3,607 shift bounds on changes of gcd masks.
