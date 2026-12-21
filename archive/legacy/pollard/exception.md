# A strict gap for three sets

With the [notation of Theorem 1](README.md#1-the-formula), for fixed $`A,B`$, the sum of the $`c`$ smallest values of $`r`$ is exactly

```math
\min_{|E|=c}\sum_{z\in E}r(z)
  =\max_{0\le t\le\min(a,b)}\big(C_t(A,B)-(n-c)t\big).
```

The upper bound for each expression on the right follows by capping on $`E`$ and charging $`t`$ per point off $`E`$. Equality holds at the $`c`$th smallest count for $`c\ge1`$, or at $`t=0`$ if $`c=0`$. Minimizing $`C_t`$ before maximizing in $`t`$ gives a valid lower bound, which can be strict even in a cyclic group. For $`(n,a,b,c)=(25,6,9,16)`$ the values $`M(25,6,9,t)-9t`$ for $`0\le t\le6`$ are $`0,5,6,7,8,5,0`$. The true minimum is $`9`$, attained by consecutive intervals of lengths $`6`$ and $`9`$.

## Proof of the lower bound

Suppose a set $`D`$ of size nine has $`\sum_{x\in A}d(x)\le8`$, where $`d(x)=|(B+x)\setminus D|`$. This counts sums outside $`D`$. Write $`R(h)=|B\cap(B+h)|`$. The triangle inequality for half the symmetric difference gives

```math
9-R(y-x)\le d(x)+d(y).
```

Let $`H`$ be the subgroup of order five. If $`B`$ consists of one full $`H`$-coset and four points of another, then $`R(h)\le4`$ off $`H`$ and $`R(h)=8`$ for nonzero $`h\in H`$.

If some $`d(x)=0`$, then $`D=B+x`$. Only one such $`x`$ is possible since $`B`$ has trivial period. Some $`d(y)=1`$, so in the cycles of translation by $`y-x`$ the set $`B`$ has one partial cycle, with a single consecutive run. For a generator this makes $`B`$ an interval in that ordering, and the six smallest distances sum to $`0+1+1+2+2+3=9`$. Otherwise $`B`$ has the full-plus-four form above, and the sum is at least $`0+4\cdot1+5=9`$.

Thus each $`d(x)\ge1`$ on $`A`$, and $`X=\{x\in A:d(x)=1\}`$ has size at least four. Every $`h\in X-X`$ has $`R(h)\ge7`$. Applying Theorem 1 at $`a=b=9,t=5`$ gives

```math
\sum_h(R(h)-5)_+=81-C_5(B,-B)\le16.
```

Zero contributes four, so $`|X-X|\le7`$. If $`|X-X|<3|X|/2`$, then $`X-X`$ is a subgroup. Indeed for $`h=x-y`$ the sets $`X-x`$ and $`X-y`$ in $`X-X`$ overlap in more than half of $`|X|`$ points, so translation by $`h`$ carries more than half of $`X`$ into $`X`$. Two such translations can be performed successively at some point of $`X`$, giving closure under addition. In this case $`X-X=H`$. The coset counts $`b_i`$ of $`B`$ obey

```math
\sum_i b_i^2=\sum_{h\in H}R(h)\ge37.
```

Since $`\sum b_i=9`$ and $`b_i\le5`$, only $`5+4`$ is possible. Some $`y\in A`$ is outside the coset containing $`X`$, forcing $`d(y)\ge5-1=4`$ and total at least nine.

In the remaining case $`|X|=4`$ and $`|X-X|=7`$ since $`|X-X|`$ is odd. All sixteen excess counts are accounted for, so $`R\le5`$ off $`X-X`$. Both remaining distances equal two. Thus $`R(y-x)\ge6`$ for all $`y\in A`$ and $`x\in X`$, giving $`A-X\subseteq X-X`$. This contradicts Theorem 1 at $`a=6,b=4,t=1`$, which gives $`|A-X|\ge9`$.

## Optional verification

[exception.cpp](exception.cpp) takes one representative per affine orbit of the six-element set and every nine-element set containing zero. Independent translations and common multiplication by a unit preserve the sorted counts. The search uses $`366\times735471`$ pairs.

```sh
g++ -O3 -march=native -funroll-loops exception.cpp -o ./pollard-triple
./pollard-triple
```
