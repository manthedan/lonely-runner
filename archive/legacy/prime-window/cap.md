# The capped lower bound

[Main results and proof index](README.md)

Assume throughout this chapter and the [transfer](transfer.md) that

```math
\begin{gathered}
P\to\infty,\qquad P^{3-\Delta}\le N\le P^4,\qquad
V\subset[1,NP]\cap\mathbb Z,\quad |V|\le N,\\
p_N(V)\to0,\qquad E(V)\le N^3 P^{-\kappa},\qquad 0<\kappa<.01.
\end{gathered}
```

Here $`\Delta>0`$ is an absolute constant chosen after the prime windows. Take it below $`.0001`$. Delete the speeds up to $`N`$, as in [Energy exponent §1](../energy-exponent/README.md#1-deletion-and-pair-estimates); there are $`O(NP^{-\kappa/4})`$. Denote the remaining set by $`V`$ again. Almost coverage persists. We use the elementary divisor bound for integers through $`P^{O(1)}`$. Each has $`P^{o(1)}`$ divisors and $`o(\log P)`$ distinct prime factors.

Choose a subpower parameter

```math
L_P=P^{1/\sqrt{\log\log P}},\qquad
Z_P=P^{1/(\log\log P)^{1/3}}.
```

The divisor counts just mentioned are $`O(L_P)`$ and $`L_P^C/Z_P=o(1)`$ for every fixed $`C`$. Write $`n_e`$ for the number of speeds divisible by $`e`$, and $`\mu_e=n_e/N`$, in the original retained set. Thus $`\sum_e\mu_e\ll L_P`$. The letter $`Z_P`$ here is a cutoff, unrelated to the functions $`Z_i`$ of Decomposition.

## 1. Winners

At each rational center modulo one keep the slowest speed having that center. Let $`X=X(t)`$ count the winning intervals containing the uniform time $`t`$ at radius $`1/N`$, and $`M=\mathbb E X\le 2`$. Use

```math
T_8(X)=(X)_2\min((X-2)_+,8).
```

The [two-displacement inequality](../short-relations/moments.md#4-two-displacements) gives

```math
\mathbb E T_8(X)\ge M^3+1/80-o(1). \tag{1}
```

Indeed the polynomial $`6M^2-18M+20-M^3=(2-M)(M^2-4M+10)`$ is nonnegative here. For the marked pair estimate needed there, [Energy exponent §4](../energy-exponent/README.md#4-contradiction-for-an-almost-cover) applies. To detail the exceptional pairs, at a fixed speed $`v`$ and divisor $`e\mid v`$, the number of partners $`w`$ with $`e\mid w,\ w/e\le NP^{\kappa/8}`$ is $`O(NP^{-7\kappa/32})`$ by Cauchy on sums and the energy bound. Hence for

```math
R(v,w)=\frac{\max(v,w)}{N(v,w)}
```

only $`o(N^2)`$ pairs have $`R\le P^{\kappa/8}`$. Other pairs meet the large-prime hypothesis of that proof by the divisor bound, since $`\log R\gg_\kappa\log P`$ and both labels have $`o(\log P)`$ distinct prime factors.

For $`X\ge3`$ give each ordered triple of different winners weight $`\min(1,8/(X-2))`$. This counts $`T_8(X)`$ exactly. At every time, fixing two winners in any two positions leaves total weight at most eight. The integral for any ordered pair of speeds, counting simultaneous hits with different centers, is at most $`4/N^2`$ by the interval comparison in [Short relations](../short-relations/moments.md#1-two-nearby-times).

## 2. Selecting the labels

Use dyadic ranges $`NB_i/2<v_i\le NB_i`$ with endpoints descending from $`NP`$ to the last $`B_i\ge1`$, intersected with $`V`$. We order the three ranges with a fixed tie convention, accounting for all permutations. For an original triple put

```math
g=(v_1,v_2,v_3),\qquad H=B_1/g,\qquad h_i=B_i/g.
```

For each pair with endpoints $`B_j,B_k`$, call its gcd $`e=(v_j,v_k)`$ frequent if $`\mu_e\ge 1/Z_P`$. We may omit from the capped count every triple touching a pair with any of the following properties:

```math
\begin{gathered}
\mu_e<1/Z_P,\qquad
\max(B_j,B_k)/e\le P^{\kappa/8},\qquad
\min(B_j,B_k)/e<P^{-.0001}.
\end{gathered} \tag{2}
```

The relative counts of such pairs are at most $`O(L_P/Z_P)`$ by summing $`\mu_e^2`$, $`o(1)`$ by §1, and $`O(L_P P^{-.0001})`$ by fixing the other label, listing its divisors and counting short multiples. Thus the omitted contribution is $`o(1)`$ by the cap.

For the upper bound we impose only the following restrictions, all satisfied on what remains, except for one further negligible deletion specified below:

```math
H>P^{\kappa/8},\qquad h_3\ge P^{-.0001},
  \qquad \mu_g\ge1/Z_P. \tag{3}
```

If $`H<P^{.995}`$ these are the only restrictions, and we give the triple no prime tests. For $`H\ge P^{.995}`$ assign tests as follows.

Call position $`i`$ short if its opposite pair has frequent gcd $`e`$ and $`\max(B_j,B_k)/e\le P^{.01}`$. Omit triples with a short position for which this quotient is at most $`P^{\kappa/8}`$. Omit also triples with two or more short positions. This last omission costs $`o(1)`$ in the capped count. Indeed some short pair then includes the first position. Its gcd is at least $`B_1P^{-.01}\ge P^{.985}`$, so on the lower count after (2) both its endpoint heights are at least $`P^{.9849}`$. The other short pair meets it and has gcd at least $`P^{.9749}`$. These two gcds have gcd exactly $`g\le P^{.005}`$. Thus the label in both pairs is divisible by their least common multiple of size at least $`P^{1.9549}`$. There are $`O(L_P Z_P)`$ frequent divisors. Counting multiples over all these choices leaves $`o(N)`$ possible common labels. The pair cap suffices again.

Call the triples meeting our upper bound restrictions admissible. This uses (3) and, only in the large range, the short-position restrictions. Pairs with infrequent gcd are allowed in this upper count. A short position receives no prime test. At every other position in the large range, we choose one ordinary prime window.

## 3. Choice of windows

First split roles in the large range into heavy and light as in [Alignment](alignment.md). Use the original divided list at each $`g,B_i`$, with labels $`v_i/g`$. This precedes the coprimality test and any numerator restrictions. There are at most six windows to prepare, one for each position and each of these two classes. Each is an interval

```math
P^{a}\le\pi\le P^b,\qquad 0<a<b<.0005,
```

of primes, omitting those with $`\mu_\pi\ge \pi^{-1/2}`$. In a dyadic band of size $`D`$ this omits $`O(D^{1/2} L_P)`$ primes.
Each reciprocal mass $`L=\sum_{\pi\ {\mathrm{retained}}}1/\pi`$ is $`\log(b/a)+o(1)`$ by the usual prime reciprocal theorem. Require $`\log(b/a)\ge10^{15}`$ for each. More precisely choose the six intervals disjoint with the following hierarchy.
1. Choose a tolerance below $`\delta_0/100`$ as in Alignment and an upper endpoint sufficiently small for all requirements in Decomposition, Mixed and Alignment for the largest light window. Then choose its lower endpoint for the stated mass.
2. Choose a tolerance for the next light window much smaller than this lower endpoint, then its upper endpoint sufficiently small for the same requirements and for its use alongside the preceding auxiliary window. Continue through the three light windows.
3. Choose a common heavy tolerance much smaller than the least of all light endpoints. Choose the three heavy windows below all the lights and sufficiently small given this tolerance, again satisfying the requirements including those with the additional light window. No auxiliary window is added in the all-heavy product, or when a position is short.

Every choice in this finite hierarchy is possible by the sufficiently-small-parameter assertions there. Use strict margins allowing a factor of two in all endpoint exponents, since the logarithms in those arguments are to base the possibly adjusted $`H`$. In particular the ratios in [Diagonal §1](diagonal.md#1-parameter-order-and-claim) can be made sufficiently small whenever the largest light window present is the auxiliary one. Finally take $`\Delta>0`$ sufficiently small given the six intervals, including the requirements of [Common](common.md) and Decomposition with $`2\Delta`$ in place of $`\Delta`$. All these choices are absolute. Parameters $`\epsilon,\eta`$ used in the proofs may then be taken sufficiently small depending also on $`\kappa`$.

## 4. The loss on winners

For a triple at time $`t`$ let $`\mathbf m`$ be its numerator vector and

```math
\mathbf A=(\mathbf v/g)\times\mathbf m.
```

All three entries are nonzero for different centers. At an ordinary position attach the nonnegative factor

```math
\omega_i(A_i)/L_i,\qquad
\omega_i(n)=\sum_{\pi\in\mathcal D_i}\mathbf1_{\pi\mid n},
```

where $`\mathcal D_i,L_i`$ denote the chosen window and its reciprocal mass. Denote the product over the ordinary positions by $`\Omega`$ and use $`1`$ for the empty product. We now verify that weighting the capped triples this way costs at most $`.001+o(1)`$.

Indeed the product of nonnegative factors is at least one minus the sum of their positive deficits below one. For a fixed pair $`x,y`$ in the other two positions only consider cases with $`\max(B_x,B_y)/(x,y)>P^{.01}`$, as ensured on the retained lower count by (2) and the short tests. At an actual pair of winners put

```math
d=\frac{|x m_y-y m_x|}{(x,y)}.
```

Then $`1\le d\le 2R(x,y)`$ and $`d\mid A_i`$. The measure for each positive $`d`$ is at most $`4/(N^2R)`$, since each sign has $`(x,y)`$ lifts and overlap length at most $`2/(N\max(x,y))`$.

Use a fixed window of §3, with count $`\omega`$, mass $`L`$. On a uniform integer in $`[1,\lfloor2R\rfloor]`$ the mean of $`\omega`$ is $`L+o(1)`$ uniformly since the floor error is $`O(P^{.0005-.01})`$. Its second falling factorial moment is at most $`L^2`$ by divisibility by pairs of primes. Thus the mean squared deviation from $`L`$ is at most $`L+o(1)`$. Summing the displacement bounds, the integral of $`(1-\omega(d)/L)_+`$ over the pair hits is at most $`8(1/\sqrt L+o(1))/N^2`$ by Cauchy.

Sum over ordered pairs and use the load eight in each of the three possible missing positions of the original ordered triple. Even summing over all six windows, to account for choices that depend on the third speed, the loss is at most $`3\cdot8\cdot6\cdot8/\sqrt{10^{15}}+o(1)<.001`$ eventually. Since $`\Omega\ge0`$, removing the cap and restoring any omitted admissible triples gives

```math
\mathbb E\sum_{\substack{\text{ordered triples of winners}\\
\text{admissible labels}}}\Omega
\ \ge\ M^3+.011-o(1). \tag{4}
```

Thus the remaining task is an upper bound. The assignments above use the original labels, their gcds and the position of each coefficient. They are fixed before the numerator expansions in the next chapter.
