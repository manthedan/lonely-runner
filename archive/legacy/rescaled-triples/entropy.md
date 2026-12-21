# Entropy after removing the factors known at each label

[Main results and proof index](README.md)

Use natural logarithms throughout. A ratio on a fixed pair of labels $`x_j,x_l`$ means the signed rational number $`a_j/a_l`$. We call this the slope opposite position $`i`$, where $`\{i,j,l\}=\{1,2,3\}`$.

## 1. Statement

Let $`T`$ tend to infinity and put $`B=\log T`$. In each of the three positions take at most $`N`$ distinct positive integer labels. Each positive-weight ordered triple carries one equation

```math
\sum_i a_i x_i=0,\qquad a_i\in\mathbb Z\setminus\{0\},\qquad h=\max_i |a_i|.
```

Suppose the weight of a triple is at most $`1/h`$, the total weight at each ordered pair of labels is at most one, and total weight is at least $`N^2 B^{-200}`$.

Each label in its position determines a nonzero rational vector $`V_i`$ in a common vector space with fixed coordinates, and a positive integer $`D_i`$. Suppose $`\sum_i a_i V_i=0`$. Take a family $`\mathcal P`$ of at most $`T^{201}`$ primes, none dividing any $`D_i`$. For $`p\in\mathcal P`$ write $`s_i=s_i(p)`$ for the minimum $`p`$-valuation of the coordinates of $`V_i`$. Put

```math
k_i(p)=(\min(s_j,s_l)-s_i)_+,\qquad U_i=\prod_{p\in\mathcal P}p^{k_i(p)}.
```

The $`U_i`$ are pairwise coprime since only a unique minimum can give a positive exponent. Suppose that for some common $`m>0`$ we have

```math
\begin{gathered}
|a_i|=D_i U_i R_i,\qquad R_i\in\mathbb Z,\qquad 1\le R_i\le \exp(2T^{1/10}),\\
|a_i|/D_i\le\exp(T^{50}),\qquad |\log(D_i/m)|\le T^{50},\qquad |\log(h/m)|\le T^2.
\end{gathered}
```

Fix a set $`I\subseteq\{1,2,3\}`$. For $`i\in I`$ suppose that at every fixed pair in the other positions each slope opposite $`i`$ carries weight at most $`T^{-500}`$. For $`i\notin I`$ suppose that at each such pair the number of slopes is at most $`T^{500}`$, and that $`U_i\le\exp(2T^{1/10})`$.

**Lemma.** Except on $`o(N^2 B^{-200})`$ weight, for all three positions

```math
\log(h/D_i)\le T^{.15}.
\tag{1}
```

We may discard primes larger than $`\exp(T^{50})`$ from $`\mathcal P`$, since their exponents in the $`U_i`$ vanish. This restriction will only be used to bound a contribution from equal slopes.

## 2. The entropy comparison

We work in a portion of the family of weight $`M\ge N^2 B^{-600}`$, taking probability proportional to its weights. Write $`H`$ for Shannon entropy in natural units. Set

```math
U=\mathbb E\sum_{i\in I}\log U_i,\qquad H_0=U+T^{1/10},\qquad \eta=10^{-4}.
```

For $`|I|\le1`$ use the entire family. For the other cases we will partition into such portions, losing $`o(N^2 B^{-200})`$ weight. In every portion we will show

```math
\sum_{\{j,l\}} H((U_1,U_2,U_3)\mid x_j,x_l)
  \le (1-\eta/2)U+O(T^{1/10}),
\tag{2}
```

where the sum is over the three unordered pairs of positions.

Here is why this suffices. At any given pair the coefficients determine the third label uniquely by the scalar equation. Hence

```math
\begin{aligned}
  H((a_1,a_2,a_3)\mid x_j,x_l)
  &\ge H(x_1,x_2,x_3)-H(x_j,x_l)\\
  &\ge \log M+\mathbb E\log h-2\log N
    \ge \mathbb E\log h-600\log B.
\end{aligned}
```

Indeed each triple has probability at most $`1/(Mh)`$. For an upper bound we may specify the $`U_i`$, three signs, three $`R_i`$ and just the one $`D_i`$ opposite the given pair. The signs and $`R_i`$ cost $`O(T^{1/10})`$ in entropy. The opposite $`D_i`$ costs at most $`\mathbb E\log D_i+O(\log T)`$ by the reference probability proportional to $`1/d`$ on the positive integers $`d`$ with $`|\log(d/m)|\le T^{50}`$. Its normalizing sum is at most $`1+2T^{50}`$ by integral comparison. Here and below we use that entropy is at most the expected negative logarithm of any reference probability, by nonnegativity of relative entropy.

Sum over the three pairs and apply (2). We obtain

```math
\mathbb E\sum_i\log(h/D_i)\le (1-\eta/2)U+O(T^{1/10}).
```

The left hand side is at least $`U`$, so both are $`O(T^{1/10})`$. Markov's inequality gives a total loss $`O(T^{-.05}N^2)`$ in imposing (1), in addition to the partition losses.

## 3. Pairs with few slopes

At $`x_j,x_l`$ with $`i\notin I`$, the known $`D_j,D_l`$, a choice of slope and the two integers $`R_j,R_l`$ specify the ratio

```math
U_j/U_l=|a_j/a_l|\frac{D_l R_l}{D_j R_j}.
```

The ratio specifies its terms by coprimality. Since $`U_i`$ itself has logarithm at most $`2T^{1/10}`$, the corresponding summand in (2) is $`O(T^{1/10})`$.

This proves (2) when $`I`$ is empty. If $`I=\{i\}`$ there is one remaining pair. Its cost is at most $`H(U_i)+O(T^{1/10})`$. Use the reference probability proportional to $`d^{-1+\eta}`$ on integers supported on $`\mathcal P`$. Its normalizing sum has logarithm

```math
\sum_{p\in\mathcal P}\log(1-p^{-1+\eta})^{-1}
  \ll_\eta \sum_{p\in\mathcal P}p^{-1+\eta}
  \ll_\eta T^{201\eta}
```

by summing over the smallest $`T^{201}`$ integers greater than one. Thus $`H(U_i)\le(1-\eta)U+O_\eta(T^{201\eta})`$, proving (2) in this case as well.

## 4. Partitioning the labels in the remaining cases

Let $`d=|I|\in\{2,3\}`$ and $`\delta=B^{-1000}`$. Form the disjoint union of the $`d`$ label sets in $`I`$. In a block of this union, use the full weight of every triple whose $`d`$ indicated labels are all in the block. When $`d=2`$ the remaining label is unrestricted.

Start with one block. Recursively cut a current block whenever a partition into two nonempty parts of sizes $`n_1,n_2`$ has total crossing triple weight below $`\delta N\min(n_1,n_2)`$. A crossing triple has indicated labels on both sides. Remove these triples. Stop processing any block once it has fewer than $`NB^{-300}`$ labels.

Charging each cut to its smaller part gives total cost $`O(\delta N^2\log B)`$, since each label so charged enters a block of at most half the preceding size. Blocks below the size threshold cost at most $`3N^2 B^{-300}`$ altogether by summing the squares of their sizes, using the pair cap in two indicated positions. Among the remaining at most $`3B^{300}`$ blocks remove any with total internal weight below $`N^2 B^{-600}`$. This finishes the partition with the asserted loss.

In a surviving block, take the probability law of §2. Each indicated label has weight between $`\delta N`$ and $`N`$, by the singleton cut and the pair cap. For any two indicated positions the pair law is at most $`B^{2000}`$ times the product of its marginals, since

```math
\frac{1/M}{(\delta N/M)^2}\le \delta^{-2}.
```

For any partition into low and high labels, let $`u`$ be the average of the $`d`$ low probabilities. Its crossing probability $`b`$ satisfies

```math
b\ge d\delta\min(u,1-u).
\tag{3}
```

Indeed the numbers of low and high labels are at least $`duM/N`$ and $`d(1-u)M/N`$, respectively.

## 5. A bound for changes of valuation

Set $`A_i=a_i/D_i`$ and $`W_i=D_i V_i`$. Then $`\sum_i A_i W_i=0`$, the $`s_i`$ are unchanged for $`p\in\mathcal P`$, and

```math
\mathbb E\log\max_i|A_i|\ll H_0.
```

This last step uses the bound on $`U_i`$ outside $`I`$. At a fixed pair, prescribing $`A_i/A_l`$ is equivalent to prescribing $`a_i/a_l`$.

For each prime choose any threshold separating low valuations from high ones, with every high valuation strictly larger than every low valuation. For $`i,j\in I`$, $`i\ne j`$, we have

```math
\sum_{p\in\mathcal P}(\log p)\,
\mathbb E\left[1_{\{s_i\ {\mathrm{low}}\}}\,\Pr(s_j\ {\mathrm{high}}\mid x_i)^2\right]
  \ll H_0.
\tag{4}
```

Further condition the probability on $`x_l`$ in the third position before averaging the square. This only increases the expression, by convexity. Draw two independent completions conditional on $`x_i,x_l`$, with primed notation for the second equation. For distinct slopes the nonzero integer

```math
\Delta=A_i A_l'-A_i' A_l
```

is divisible by every prime for which $`s_i`$ is low and both $`s_j,s_j'`$ are high. Indeed eliminating $`W_l`$ expresses $`\Delta W_i`$ as an integral combination of $`W_j,W_j'`$. Take minimum coordinate valuations. Thus the sum of the logarithms of those primes is at most

```math
\log|\Delta|\le\log 2+\log\max_k|A_k|+\log\max_k|A_k'|.
```

At each fixed pair the sum of squares of conditional slope probabilities is at most their maximum. Since $`j\in I`$, averaging gives probability at most $`N^2 T^{-500}/M`$ for equal slopes. Their contribution to (4) is at most $`T^{251}B^{600}T^{-500}`$. This proves (4).

Let $`m_p`$ be a median valuation under the average of the $`d`$ indicated label laws. Write $`\ell_p,r_p`$ for the fractions strictly below and strictly above the median in this law. Then

```math
K_p=\ell_p+r_p^2,\qquad
\sum_{p\in\mathcal P}K_p\log p\ll B^{2000}H_0.
\tag{5}
```

For a cut of low mass $`u>0`$ and crossing probability $`b`$, sum the expectations in (4) over ordered pairs of indicated positions. The corresponding first powers sum to at least $`b`$, since every crossing triple has a pair directed from low to high. Cauchy gives the lower bound $`b^2/(d(d-1)u)`$ for the sum of the squared terms with their indicators. Using (3) with $`u=\ell_p`$ gives a bound $`\gg\delta^2\ell_p`$. Taking $`u=1-r_p`$ gives $`\gg\delta^2 r_p^2`$. Zero terms need no bound. Summing proves (5).

## 6. Encoding the hidden factors

At each prime and indicated position $`i`$ split the event $`k_i(p)>0`$ into

```math
E_0=\{k_i(p)>0,\ s_i<m_p\},\qquad
E_1=\{k_i(p)>0,\ s_i\ge m_p\}.
```

Write $`w_0,w_1`$ for their probabilities, and $`w_{ip}=w_0+w_1`$. Consider either part $`E`$ of probability $`w>0`$. For a pair of positions $`j,l`$ let $`q_{jl}`$ be the probability of the projection of $`E`$ onto the two labels. By conditioning on the projection and using concavity of binary entropy,

```math
H(1_E\mid x_j,x_l)\le w\log(e q_{jl}/w).
```

We need only the pairs opposite a position in $`I`$, by §3.

When $`d=3`$, for $`E_0`$ each pair involving $`i`$ has projection probability at most $`3\ell_p`$. For $`E_1`$ the other two labels must be strictly above the median. Hence each pair involving $`i`$ has probability at most $`3r_p`$ for the projection, while the remaining pair has probability at most $`9B^{2000}r_p^2`$ by the pair law bound. In either case the product of the three projection probabilities is $`O(B^{2000}K_p^2)`$.

When $`d=2`$, let $`j`$ denote the other indicated position and $`l`$ the position outside $`I`$. For $`E_0`$, $`q_{il}\le2\ell_p`$. For $`E_1`$, a pair in the projection onto $`j,l`$ has both valuations strictly above the median. Therefore on any triple over this projection, either $`s_i>m_p`$ as well or $`k_i(p)>0`$. In the first case both indicated positions are above the median. Consequently

```math
q_{jl}\le w_{ip}+4B^{2000}r_p^2.
```

The product of the two required projection probabilities is thus $`O(B^{2000}(K_p+w_{ip}))`$ in either case.

In both cases put $`J_{ip}=K_p+w_{ip}`$. Summing the binary entropy bounds over the required pairs gives

```math
\sum_{\{j,l\}\ {\mathrm{required}}} H(1_E\mid x_j,x_l)
  \le w\log(1/w)+(d-1)w\log(J_{ip}/w)+O(w\log B).
\tag{6}
```

The first term occurs only once because the projection product carries the power $`d-1`$ of $`J_{ip}`$.

Let $`F=\sum_{i\in I,p} w_{ip}`$, equal to the sum of the probabilities of all the parts. At most one $`k_i(p)`$ is positive at any outcome, so

```math
F\le T^{.05}+\frac{20U}{\log T}.
```

Indeed count the primes below $`T^{.05}`$ trivially and use their logarithms for the rest. Thus $`F\log B=o(H_0)`$ uniformly. The first terms on the right of (6) sum to at most

```math
(1-\eta)U+O\left(\sum_{p\in\mathcal P}p^{-1+\eta}\right)
  \le (1-\eta)U+O_\eta(T^{201\eta})
```

by $`w\log(p^{-1+\eta}/w)\le p^{-1+\eta}/e`$ and the estimate in §3. By (5) the sum of the $`J_{ip}`$, allowing both parts, is at most $`C B^{2000}H_0`$ for an absolute $`C`$. Concavity bounds the sum of the second terms in (6) by

```math
2F\log(C B^{2000}H_0/F)
  \le \frac{\eta}{10} H_0+O_\eta(F\log B),
```

with value zero if $`F=0`$. Use $`t\log(1/t)\le\eta/20+O_\eta(t)`$ at $`t=F/H_0`$.

After the indicators, specify each positive exponent $`k`$ using the reference law proportional to $`2^{-\eta k/100}`$ on positive integers. Its negative logarithm is $`(\eta/100)k\log 2+O_\eta(1)`$. Thus across all required pairs the additional cost is at most $`3\eta U/100+O_\eta(F)`$. The $`U_i`$ outside $`I`$ cost only $`O(T^{1/10})`$. By subadditivity of conditional entropy these estimates together with §3 give (2), completing the proof.
