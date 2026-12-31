# Exactly which missing speeds should be tripled?

Candidate theorem extending [X](blueprint.md). The input is a full integer race. The answer concerns the least amount of strict time among all binary choices, with no assertion that the winner is tight. See the [review map](../../blueprint.md) for the scope of subsequent checks.

## Y1. Two thresholds

Write $`N=2n,\ m\to\infty,\ m=o(N)`$. Remove $`q_i=N-2i`$ for $`1\le i\le m`$ from $`[1,N-1]`$. At each i insert $`2q_i`$ or $`3q_i`$, writing $`s_i=0,1`$ respectively. There are exactly $`N-1`$ distinct speeds. Let $`p(s)`$ be the strict length at $`1/N`$, and $`p(0)`$ the all-double length.

Put $`a=\log(3/2)-1/6,\ b=\log 2-1/2`$, and for $`0<y<1/3`$ set

```math
G(y)=(1-3y)/6+(2y/3)\log((1-y)/(2y)).
```

Use $`G(0)=1/6,\ G(y)=0`$ for $`y\ge1/3`$. Type $`c_i=0`$ means $`3\mid n-i`$, type 1 means otherwise. Put $`\gamma_0=1/2,\ \gamma_1=1/3`$. For $`c=0,1`$ let $`\theta_c`$ be the unique root in $`(1/9,1/3)`$ of

```math
(a-c/36)y=\gamma_c G(y). \tag{8}
```

Then

```math
p(s)=\min p+o(m^2/N^2)
  \quad\Longleftrightarrow\quad
s_i=\mathbf1_{\{i/m<\theta_{c_i}\}}\quad\text{except at }o(m)\text{ positions}.
\tag{9}
```

In particular the optimizer triples a positive fraction and doubles the rest. This holds uniformly even if m grows arbitrarily slowly relative to N. The limiting **relative saving** compared to all doubles is

```math
1-\frac{\min p}{p(0)}\ \longrightarrow\
  \frac{D_0+3D_1}{2b},\qquad
D_c=\gamma_c\left(-\theta_c/4-\log(1-\theta_c)/3\right). \tag{10}
```

The [rational enclosures](results.txt) are $`0.243576<\theta_0<0.243577`$, $`0.220847<\theta_1<0.220848`$, and $`0.114030<(D_0+3D_1)/(2b)<0.114031`$. These proportions and the objective differ from choosing a fixed number of triples in advance.

## Y2. The exact finite functional

Put $`w_l=N/q_l,\ f(r)=2/(3(1-r))-1/2`$ for $`0\le r\le1/3`$, and

```math
B_l=\sum_{\substack{2l\le F<4l\\(F,q_l)=1}}(2l/F-1/2),\qquad
A_l=\sum_{\substack{2l\le F<6l\\(F,q_l)=1}}(\min(1/2,2l/F)-1/3).
```

For $`l>3i`$ use $`I_{li}=\mathbf1_{\{(3(l-i),q_l)=1\}}`$ and $`g_{li}=1/2-(N+2l)/(3(N-2i))`$. For $`N>20m`$ the exact equality is

```math
P(s)=\frac{N^2 p(s)}{2m^2}
  =\frac1{m^2}\sum_l w_l(B_l+A_l s_l)
  -\frac1{m^2}\sum_{l>3i}w_l I_{li}s_i\big(f(i/l)+g_{li}s_l\big). \tag{11}
```

Here and below indices stay in $`1,\ldots,m`$. To prove it, the common divisor 2 in X3 permits only $`j=0,2`$. The first is the row's own contact. The second cannot occur at a different row for doubling, since $`F\ge2l`$. For tripling it requires $`F=3(l-i)`$, hence $`l>3i`$ since equality gives even F. For this fixed F the other row i is unique. Its contact extends from $`(N+2l)/(3(N-2i))`$, between $`1/3`$ and $`1/2`$, to $`(3N-2l)/(3(N-2i))`$, at least $`2l/F`$ by $`l>3i`$. Subtract the intersection with the surviving interval at l. This gives exactly the second sum.

## Y3. Average the available contacts, keeping the dependence on each individual site

Set $`y_i=i/m,\ W_i=\prod_{3\le p\le6m,\ p\mid n-i}(1-1/p)`$ over primes. In each of the next displays $`\simeq`$ means that the **mean absolute error over i** tends to zero. Uniformity in n is essential. We have

```math
B_i/m\simeq b\,y_iW_i,\qquad A_i/m\simeq a\,y_iW_i, \tag{12}
```

```math
\frac1m\sum_{l>3i}I_{li} f(i/l)\simeq \gamma_{c_i}W_i G(y_i),
  \qquad
  \frac1m\sum_{j<i/3}I_{ij}\simeq c_i W_i y_i/6. \tag{13}
```

Indeed restrict first to primes up to a fixed bound D including 2 and 3. In (12) F must be odd and avoid the odd primes dividing $`n-i`$. The resulting density is $`W_i^{(\le D)}/2`$. The two integrals in $`F/(2i)`$ are b and a, by direct integration. For the first sum of (13), l has parity opposite i, $`3\nmid n-l`$, and $`l\ne i\bmod p`$ at primes $`p\ge5`$ dividing $`n-i`$. Thus the density is $`(1/3)\prod_{5\le p\le D,\ p\mid n-i}(1-1/p)=\gamma_{c_i} W_i^{(\le D)}`$. The integral of $`f(y/x)`$ over $`3y<x<1`$ is G. For the second sum, it is necessary that $`3\nmid n-i`$. The remaining restriction is $`(i-j,2(n-i))=1`$, giving truncated density $`W_i^{(\le D)}/2`$, on a range of normalized length $`y_i/3`$. At fixed D, counting these residue classes and summing by parts against bounded monotone functions give errors $`O_D(1/m)`$ uniformly.

Primes $`D<p\le6m`$ can discard at most $`O(\sum_{D<p\le6m}(1+m/p)^2)=O(m^2/D+m\log(2m))`$ pairs, counting divisibilities of $`n-i,F`$ or $`n-i,n-l`$ respectively. No larger prime can enter the actual tests. The mean absolute change of the product W is at most $`\sum_{D<p\le6m}(1/p+1/m)/p`$. Let m, then D, tend to infinity. This proves (12)–(13).

## Y4. Positivity and type weights

The mean of $`-\log W_i`$ is bounded absolutely by the same prime sum with a factor two and lower cutoff 2. Hence any set of a fixed positive proportion of indices has total W weight $`\gg m`$, with a constant depending on that proportion. Against Riemann integrable functions of $`y_i`$, the normalized empirical measures with weights $`W_i\mathbf1_{c_i=c}`$ tend to Lebesgue measure times

```math
M_0=\tfrac29\prod_{p\ge5}(1-p^{-2})=2/\pi^2,\qquad
M_1=\tfrac23\prod_{p\ge5}(1-p^{-2})=6/\pi^2.
```

Use residue averaging at fixed D and the same mean approximation. The factor $`2/9`$ includes the $`2/3`$ contribution to W when 3 divides $`n-i`$.

## Y5. Identify all optimal choices

Consider the cost change $`m(P(s_i=1)-P(s_i=0))`$ with the other bits fixed. Its exact value from (11) is

```math
w_i A_i/m-\frac1m\sum_{l>3i}w_l I_{li}(f(i/l)+g_{li}s_l)
  -\frac{w_i}{m}\sum_{j<i/3}I_{ij}g_{ij}s_j.
```

We may replace the w by 1 and g by $`1/6`$ with uniform $`o(1)`$ error. Put all error bounds for (12)–(13) and these replacements into nonnegative numbers $`e_i`$ with $`\sum e_i=o(m)`$. These are independent of the choice being optimized.

* For $`y_i\le1/9`$, the displayed cost change is $`\le W_i(a y_i-\gamma_{c_i}G(y_i))+e_i\le -c_* W_i+e_i`$ for some absolute $`c_*>0`$. Indeed $`G(y)\ge1/9`$ here and $`a<1/3`$. So set these choices to one.
* For $`y_i\ge1/3`$, the first interaction sum is empty and the other is bounded using (13). The cost change is $`\ge W_i(a-1/36)y_i-e_i\ge c_* W_i-e_i`$ after decreasing $`c_*`$ if necessary. Set these choices to zero.
* Now every index with $`1/9<y_i<1/3`$ has all its larger neighbors set to zero and smaller neighbors to one. There are no edges between two such indices. Its cost change differs from $`W_i((a-c_i/36)y_i-\gamma_{c_i}G(y_i))`$ by at most $`e_i`$. The ratio $`G(y)/y=1/(6y)-1/2+(2/3)\log((1-y)/(2y))`$ decreases strictly to zero. This proves (8) and gives the rule in (9).

Performing these changes in order on any configuration loses at most $`o(1)`$ in P, because each error is charged once. A positive proportion of disagreements costs a fixed positive amount in P by Y4, dropping arbitrarily small neighborhoods of the two roots first. Conversely $`o(m)`$ bit changes alter P by $`o(1)`$ by the bounded individual cost changes. This proves both directions of (9).

## Y6. Evaluate the gain

For the threshold choices, all predecessors $`j<i/3`$ of every switched i are switched. Apply (12)–(13) to (11). The base tends to $`b(M_0+M_1)/2`$. The saving tends to

```math
\sum_{c=0,1} M_c \int_0^{\theta_c}
  \left(\gamma_c G(y)-(a-c/36)y\right)\,dy=\sum_c M_c D_c.
```

The integral uses (8) and $`\int_0^t G(y)dy=t/6-t^2/4+(t^2/3)\log((1-t)/(2t))+(-t-\log(1-t))/3`$. This proves (10). The length stays of positive order $`m^2/N^2`$ for every assignment. The saving is a leading contribution at the scale of the error in a separate-hole approximation. A single change at a low index can affect a linear number of higher indices in (11).
