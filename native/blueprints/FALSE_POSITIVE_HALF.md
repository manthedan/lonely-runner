# [FALSE_POSITIVE_HALF](../claims.jsonl)

AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_W13C_LPLUS, EX_DECIMAL_HALF].** For a nonempty finite set $`S`$ of positive integers write

```math
D(S)=\{t\in[0,1):0<\{vt\}\le1/2\ \text{for every }v\in S\},\qquad
L^+(S)=\max_{t\in D(S)}\min_{v\in S}\{vt\}.
```

   The interval $`(0,1/(2\max S)]`$ always lies in $`D(S)`$. A maximum is attained at some $`(2j+1)/(2v)`$, $`v\in S`$, $`0\le j<v`$, since all fractional parts increase locally until one reaches the upper endpoint. [The oracle](../oracle.py) uses this enumeration in `exact_L_plus`.
2. **Step 2 [uses 1].** For $`S=\{1,4,5,10\}`$ we must have $`0<t\le1/2`$ and $`0<\{5t\}\le1/4`$ by the last two speeds. Thus

```math
t\in (0,1/20]\cup(1/5,1/4]\cup(2/5,9/20].
```

   The last two intervals fail the test at speed 4, including the zero phase at $`1/4`$. Hence $`D(S)=(0,1/20]`$ and $`L^+(S)=1/20<2^{-4}`$.
3. **Step 3 [uses 2].** For $`k\ge1`$ and $`0\le l\le2`$ let

```math
S_{k,l}=\{1\}\cup\bigcup_{i=0}^{k-1}10^i\{4,5,10\}
\cup \{2^j10^k:1\le j\le l\}.
```

   Start with the single speed 1. Whenever the current speeds include $`M`$ and the allowed interval is $`(0,1/(2M)]`$, adjoin $`4M,5M,10M`$. Applying Step 2 to $`Mt`$ shortens the interval by a factor of ten. After $`k`$ such steps adjoin the $`l`$ doublings successively. Each halves the interval, since doubling the upper endpoint reaches the forbidden phase zero.
4. **Step 4 [uses 3].** The $`r=3k+l+1`$ speeds are distinct. On the final interval the smallest phase is $`t`$ itself, so

```math
L^+(S_{k,l})=\frac1{2^{l+1}10^k}=2^{-r}(4/5)^k.
```

   Thus the bound $`2^{-r}`$ fails at every $`r\ge4`$, even after multiplying by any fixed positive factor for all sufficiently large $`r`$. This concerns one prescribed half of the circle, leaving ordinary two-sided clearance unrestricted.
5. **Step 5 [checks].** `verify_positive_half` checks all twelve cases $`0\le k\le3`$, $`0\le l\le2`$, including the empty first union at $`k=0`$, and verifies maximizing witnesses on the shared canonical sets.
