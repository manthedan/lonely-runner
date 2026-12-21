# A random ratio in two coordinates

[Main results and proof index](README.md)

Work in the second range of (3), under [the bounds (8)](triples.md#1-the-local-calculation), at each label $`y`$ retained in that argument. Use random variables

```math
h\in\mathbb Z/n\mathbb Z,\qquad v\in[0,1]
```

uniform and independent. Residue constraints below involve $`h`$ and real inequalities involve $`v`$.

## 1. Finding four sums of reciprocals

There exists a set $`\mathcal A`$ of $`\gtrsim H`$ denominators $`A`$ such that every ordered $`4J`$-tuple in the set, with repetitions allowed, has $`\gtrsim W`$ common neighbors $`r\in R`$ in (5). Here is the argument. Fix small $`\epsilon>0`$. Choose $`k>(4J+2)/\epsilon`$ independent uniform members of $`R`$. Their common neighbor set has expected size $`\gtrsim H`$ by (5) and convexity applied to the degrees at denominators. The expected number in it of $`4J`$-tuples with fewer than $`W N^{-\epsilon}`$ common neighbors in $`R`$ is at most $`\lesssim H^{4J} N^{-k\epsilon}`$ since $`|R|\asymp_* W`$. Subtract this count from the size and then delete at most one entry per bad tuple. Let $`\epsilon`$ decrease sufficiently slowly. These choices can be made with uniform losses.

Take the multiset $`\mathcal T`$ formed from this $`\mathcal A`$ as in [Longer reciprocal sums](triples.md), always counting with multiplicity. For each $`h,v`$ we have at least $`\gtrsim|\mathcal T|^4/D`$ quadruples with

```math
\begin{gathered}
\lambda=t_1-t_2,\quad \eta=t_3-t_4,\qquad t_i\in\mathcal T,\\
\lambda+h\eta\equiv0\bmod n,\qquad
|\lambda+v\eta|\le 1/(HL).
\end{gathered} \tag{11}
```

Indeed group $`(t_1,t_3)`$ by residue of $`t_1+h t_3`$ modulo $`n`$ and intervals of width $`1/(H L)`$ for $`t_1+v t_3`$. There are $`\lesssim nL\lesssim D`$ groups, and we use Cauchy.

For a rational $`a`$ with denominator coprime to $`n`$, write $`(a,n)`$ for the gcd of its reduced numerator with $`n`$. With probability tending to one we can take in (11)

```math
(\eta,n)\lesssim1,\qquad
K_\eta=\min(L,\max(1,1/(H|\eta|)))\lesssim1, \tag{12}
```

taking $`K_\eta=L`$ for $`\eta=0`$.

To prove this, group the quadruples by $`d=(\eta,n)`$ and dyadic $`K\le K_\eta<2K`$, writing $`B=d K`$. For any fixed quadruple to qualify we need $`(\lambda,d)=d`$ and $`|\lambda|\lesssim 1/(H K)`$. Also $`|\eta|\lesssim1/(H K)`$. Thus there are at most

```math
\lesssim|\mathcal T|^4 E(d,K)^2
```

candidate quadruples by independence of the two differences, using $`E`$ from (9). The probability of the congruence in (11) is at most $`d/n`$ and that of the inequality is $`O(K/L)`$. The second bound follows by solving for $`v`$, or is trivial for $`K_\eta=L`$. Relative to the lower bound just proved, their expected cost is therefore

```math
\lesssim B E(d,K)^2.
```

For $`B\ge N^\epsilon`$ this saves a fixed power by (10). Sum over the subpower many choices of $`d,K`$, use Markov and decrease $`\epsilon`$ slowly. This proves (12).

## 2. Consequences for the representatives

For any $`h,v`$ with such a quadruple fix the $`4J`$ denominators used. Write $`R'`$ for their common neighbors, so $`|R'|\gtrsim W`$. Each pair $`(r,s)\in R'\times R'`$ has some $`x_*`$ in the sum of $`2J`$ copies of $`\mathcal X-\mathcal X`$ with

```math
\lambda r+\eta s\equiv x_*\bmod n,\qquad
|\lambda r+\eta s-x_*|\lesssim n.
```

This is just (5) at the $`4J`$ denominators, keeping their signs. Choose one such $`x_*`$ per pair. Its range has size $`\lesssim N`$ by the small difference set and [Plünnecke–Ruzsa](../common-residues/tools.md#2-small-sumsets). Thus there are $`\gtrsim W^4/N`$ quadruples of representatives with differences $`u=r-r'`$, $`w=s-s'`$ giving

```math
\lambda u+\eta w\equiv0\bmod n,\qquad
|\lambda u+\eta w|\lesssim n.
```

Put $`d_0=(\eta,n)`$. Then (11) and (12) imply

```math
w\equiv h u\bmod n/d_0,\qquad
|w-v u|\lesssim H n. \tag{13}
```

For the real bound use $`|u|\lesssim H D`$ and $`D/L\lesssim n`$ to get $`|\eta(w-vu)|\lesssim n`$. Either $`1/|\eta|\lesssim H`$ or $`L\lesssim1`$, in which latter case use $`|u|,|w|\lesssim H D`$ directly.

Since this holds with probability tending to one, the expected number of quadruples in $`R^4`$ satisfying (13) for some subpower divisor $`d_0`$ is at least $`\gtrsim W^4/N`$. As usual fix the common subpower bounds on $`d_0`$ and on the real width in (13) supplied by the argument.

## 3. An upper bound for those collisions

Fix such a $`d_0\mid n`$. Sort $`u`$ by $`d=(u,n/d_0)`$ and dyadic

```math
K\le\min(L,\max(1,H D/|u|))<2K,
```

using $`L`$ at $`u=0`$. Again $`B=d K`$. Let $`P(d,K)`$ be the largest fraction of $`R`$ in one residue class modulo $`d`$ and one real interval of length $`C H D/K`$, with a sufficiently large common $`C=N^{o(1)}`$. Then $`|u|\lesssim H D/K`$ and $`d\mid u`$. For any $`w`$ possible in (13) we also have $`|w|\lesssim H D/K`$ and $`d\mid w`$. Thus four independent uniform representatives from $`R`$ meet the necessary conditions with probability at most $`P(d,K)^2`$, fixing the second representative in each difference first.

At any such quadruple (13) costs probability at most

```math
\lesssim \frac{d d_0}n\frac K L\lesssim B/D,
```

again by independence. This also covers $`u=0`$. Summing these estimates over subpower many choices and comparing with the lower bound in §2 gives some $`d,K`$ with

```math
B P(d,K)^2\gtrsim D/N. \tag{14}
```

We record precisely the only possible case of (14). For $`B\le H^3`$ we have $`B P(d,K)^2\lesssim H`$ by [Differences (7)](differences.md#3-a-bound-for-the-representatives), using $`P\le1`$ through $`B\le H`$ and (6) thereafter. This contradicts (8). For $`B>H^3`$, (7) gives

```math
B P(d,K)^2\lesssim \min(B/H^2,\ D^2/(W^2 B)).
```

The geometric mean of these last bounds is $`D/N`$. Thus necessarily

```math
B\asymp_*D H^2/N,\qquad
P(d,K)\asymp_*1/H. \tag{15}
```

No loss here depends on the ratio of the sizes of the original labels.
