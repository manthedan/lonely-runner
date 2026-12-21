# Comparison with a single longer word

[The carrier theorem](README.md#2-a-carrier-theorem) · [Selection](selection.md)

## 1. Entropy at the two scales

Keep the notation of Selection. Put

```math
H(t)=H_{\mathbb P}(W_{[-t/2,t/2)\times K}\mid B),\qquad
h(t)=H(t)/t,\qquad t>0.
```

The site count is known given $`B`$ and has expectation linear in $`t`$ by stationarity and (3). Thus $`0\le h(t)\ll1`$. Stationarity and subadditivity give $`H(t+u)\le H(t)+H(u)`$. In particular $`h(2^j)`$ is nonincreasing.

Along a subsequence of $`k`$ tending to infinity, for all $`k^4\le r\le 2k^4`$,

```math
h(T/r)-h(T)\le o(1/k). \tag{9}
```

To see this, take $`a_k=k-\lceil 3\log_2 k\rceil`$ and $`b_k=\log_2 T`$. By fitting intervals of length $`2^{a_k}`$ into the smaller window and bounding the remaining entropy linearly,

```math
h(T/r)\le h(2^{a_k})+O(k^{-3}).
```

Each successive dyadic drop occurs in $`h(2^{a_k})-h(2^{b_k})`$ only for $`O(\log k)`$ nearby indices. Consequently

```math
\sum_{k\ge2}\frac{h(2^{a_k})-h(2^{b_k})}{\log k}<\infty.
```

Since $`\sum_{k\ge2}1/(k\log k)=\infty`$ this proves the assertion. We can always enlarge $`c`$ so the initial differences are nonnegative.

Fix a constant $`L>0`$ and take $`\mathcal R`$ consisting of $`\lfloor L k\rfloor`$ primes in $`[k^4,2k^4]`$, possible by the prime number theorem. Write

```math
D=[-T/2,T/2)\times K,\quad
D_{d,j}=[-T/2,T/2)\times(j+dK),\qquad
J=(\Lambda,L_l,(L_r)_{r\in\mathcal R}).
```

The full revealed digit vector has entropy bounded by

```math
H_\mu(J)\le C_1 P + O_L(k\log k)+\log l, \tag{10}
```

where $`C_1`$ is an absolute constant, by the prime number theorem.
## 2. Conditional probabilities at the sites

Enumerate the sites in $`D`$ in increasing order of time, with ties resolved measurably using $`B`$. Write $`W_i`$ for their states. Given $`B`$ the list and its length are known. Let $`p_i`$ be the conditional probability under $`\mathbb P`$ of the observed state at $`i`$ given $`B`$ and the preceding states. Put $`U_i=-\log p_i`$. For $`i`$ in $`D_{d,j}`$ let $`U_{i,d,j}`$ use only the preceding states of that region, still conditioning on $`B`$. These logarithms are finite almost surely, also under $`\mu`$ by (6). By the chain rule

```math
\mathbb E\sum_{i\in D}U_i=H(T),\qquad
\mathbb E\sum_{i\in D_{d,j}}U_{i,d,j}=H(T/d). \tag{11}
```

Here membership denotes the location of a site. The second equality uses translation by the residue and division by $`d`$. On this region the resulting states occupy the ordinary window of length $`T/d`$. The transformed observation $`B`$ is an invertible change of the conditioning data, and reordering a known list leaves its joint entropy unchanged.

Each of the two sums $`\sum_{i\in D_{d,j}}U_i`$ and $`\sum_{i\in D_{d,j}}U_{i,d,j}`$ has $`L^2(\mathbb P)`$ norm $`O(T/d)`$ when $`T\ge d`$. In fact for any conditional probabilities of a fixed finite alphabet, the conditional expectation of the square of their sampled negative logarithm is bounded by the alphabet size times $`\sup_{0<u\le1}u\log^2u`$. Condition first on the indicated past and then just on $`B`$. Cauchy–Schwarz on the known list bounds the second moment of the sum by a constant times $`\mathbb E C(D_{d,j})^2`$. Apply (3).
For $`r\in\mathcal R`$ write $`S_r`$ for the sites in $`D_{r,L_r}`$. By (6), the two square bounds and (11),

```math
\mathbb E_\mu\sum_{i\in S_r}
(U_{i,r,L_r}-U_i)
  = H(T/r)-H(T)/r+ O\big((T/r)\sqrt{r/P}\big). \tag{12}
```

Indeed on averaging over uniform residues under the reference product law, each term of the full-window sum appears with probability $`1/r`$. The error comes from Cauchy–Schwarz against $`A_{r,j}-1`$ separately for each $`j`$. Equations (9) and (12), with $`T/r=O(P)`$, bound the sum of the left sides over $`\mathcal R`$ from above by $`o_L(P)`$.

At two different primes $`r,r'\in\mathcal R`$ the intersection is one cell of modulus $`d=rr'`$. The same argument, now for just the nonnegative full-window terms, gives

```math
\mathbb E_\mu\sum_{i\in S_r\cap S_{r'}} U_i
  \ll T/(rr'). \tag{13}
```

Here $`d\le4k^8=o(P)`$. The sum over different pairs costs $`O_L(P/k^2)`$.

## 3. A single charge for revealing the digits

Under $`\mu`$ let $`q_i`$ be the conditional probability of the observed state given $`B,J`$ and all preceding states in $`D`$. Let $`V_i=-\log q_i`$. The total expected difference satisfies

```math
\mathbb E_\mu\sum_{i\in D}(U_i-V_i)
  \le H_\mu(J)+O(1/P). \tag{14}
```

Indeed the sum is the logarithm of the ratio of the conditional probability under $`\mu`$ of the whole word given $`B,J`$ to its probability under $`\mathbb P`$ given $`B`$. Insert in this ratio the probability under $`\mu`$ given $`B`$ alone. The first part has expectation $`\mathcal I_\mu(W_D;J\mid B)\le H_\mu(J)`$. The second has expectation at most the relative entropy of the sample marginal of $`\mu`$ against $`\mathbb P`$, since $`B`$ retains its original law. This is $`O(1/P)`$ by (6) with $`d=1`$ and $`\log v\le v-1`$.
For each site separately the expected difference given $`B,J`$ and its preceding states is nonnegative, by the relative entropy inequality for its two state probabilities. Thus the sum in (14) may be restricted to the union of the $`S_r`$ while keeping the same upper bound, since the union is determined by $`B,J`$. On repetitions use $`U_i-V_i\le U_i`$ and (13). We get

```math
\sum_{r\in\mathcal R}\mathbb E_\mu\sum_{i\in S_r}(U_i-V_i)
  \le C_1 P+o_L(P). \tag{15}
```

For the information in (8), the first conditional entropy $`H_\mu(W_r\mid B,L_{lr})`$ is at most the expected sum of $`U_{i,r,L_r}`$ over $`S_r`$. These are the chronological probabilities of a comparison law for the known list, so the inequality is nonnegativity of relative entropy. The subtracted entropy $`H_\mu(W_r\mid B,L_{lr},\Lambda)`$ is at least the expected sum of $`V_i`$ there. Indeed apply the chain rule within the list, and at each step condition further on $`J`$ and the full preceding states. All conditional entropy computations on these random finite lists are valid by conditioning on the data specifying the lists. The finite alphabet and (3), (6) ensure integrability.

Consequently

```math
\begin{aligned}
  \sum_{r\in\mathcal R}\mathcal I_\mu(W_r;\Lambda\mid B,L_{lr})
  &\le \sum_{r\in\mathcal R}\mathbb E_\mu
    \sum_{i\in S_r}(U_{i,r,L_r}-V_i) \\
  &\le C_1 P+o_L(P)
\end{aligned}
```

by (12) and (15). This contradicts (8) for $`L>C_1/c_1`$. We have proved [Theorem 2](README.md#2-a-carrier-theorem).
