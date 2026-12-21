# [THM_PIVOT_PRICE](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [statement]. Let $`G`$ be any product over primes of finite cyclic $`p`$-groups or $`\mathbb Z_p`$, with Haar probability. Let $`Q:G\to[0,1]`$ and $`H_i:G\to[0,\infty)`$ for $`1\le i\le k`$ be measurable, $`k\ge1`$. For arbitrary $`a_i\in G`$ suppose almost everywhere on primitive pairs $`(x,y)`$,

```math
Q(x)=1\qquad\text{or}\qquad\sum_i H_i(y+a_i x)\ge1.
```

Write $`b=\Pr(Q=1)`$ and $`d=1-\sum_i\int H_i`$. At each retained prime put $`k_p=\#\{a_i\bmod p\}`$. Then for $`d>0`$ and $`0<\alpha\le1`$,

```math
b\ \ge\ d^\alpha\prod_p c_p,\qquad
c_p=\min\left(1,\ 1-\frac1p+
  \left(\frac1{k_p}-\frac1p\right)(p^\alpha-1)\right). \tag{1}
```

Only finitely many factors differ from one. Repeated slopes modulo a prime improve its bound. No independence of the partner values is assumed.

Step 2 [digit geometry]. For a single digit in $`\mathbb F_p`$, group all repeated slopes, absorbing constant shifts into the summands. Write

```math
D(x,y)=1-\sum_{a\in A} h_a(y+ax),\quad r=|A|,\quad
t=\mathbb E_yD(x,y)>0,\quad M=\max(D-t).
```

For each $`x`$ let $`u_x`$ be the maximum of $`D(x,y)`$ along that fiber, possibly omitting the origin only for $`u_0`$. Thus $`u_x\ge t`$ for $`x\ne0`$ and $`u_0\ge t-M/(p-1)`$. We have

```math
r\sum_{x\ne0}(u_x-t)\ge(p-r)M. \tag{2}
```

Through a maximizing point draw the $`r`$ lines $`y+ax=\text{constant}`$. Sum $`D-t`$ separately along each line, with multiplicities. Every summand contributes only along its own line, having its ordinary mean along each other. Thus the sum is $`pM`$. The $`r`$ terms at $`x=0`$ contribute at most $`rM`$, proving (2) even if the maximizing point was the origin.

Step 3 [power]. For $`M>0`$ use the lower chord of $`v^\alpha`$ on $`[t,t+M]`$ at every $`u_x`$ with $`x\ne0`$. With $`\tau=M/t`$, (2) gives

```math
\sum_x(u_x/t)_+^\alpha\ \ge\
p-1+(1-\tau/(p-1))_+^\alpha+(p/r-1)((1+\tau)^\alpha-1).
```

The right side is concave through $`\tau=p-1`$, then nondecreasing. Its endpoint minimum is $`pc_p`$ for $`r=k_p`$. At $`M=0`$ this bound is immediate. Without an omitted origin one has the stronger lower bound $`p`$ since every $`u_x\ge t`$.

Step 4 [product]. In a finite quotient expose digit pairs from lowest to highest, one prime at a time. At each fixed primitive prefix use unrestricted means over remaining digits, conditional only on the corresponding prefix in each unary output. Replace the pivot by $`1_{Q=1}`$. Its conditional mean is bounded below by the positive part of the current deficit to power $`\alpha`$ times the product of $`c_p`$ for primes whose first digit is still unexposed.

Indeed this holds at the leaves, since a positive deficit then forces the pivot and is at most one. Induct backwards. For each new digit $`x`$ the incoming pivot mean is independent of the partner digit $`y`$. Therefore one may use the maximum of the incoming deficit in that fiber, discarding the origin only at a first digit. Incoming deficits have exactly the form in Step 2, with $`t`$ the parent deficit by summing over $`y`$. For positive $`t`$ apply Step 3, paying the factor only on first digits. For nonpositive $`t`$ nothing is required.

Step 5 [measurable data]. Truncate the $`H_i`$ at one, which only strengthens the bound. Use THM_ODD_TRIPLES Step 2 with quantile $`1-1/(2k+2)`$ for these functions and the indicator pivot. Given a primitive finite input pair, the marginal output laws on its cylinders are uniform. Thus with probability at least $`1/2`$ all values are at most their quantiles. The omitted-prime nonprimitive probability tends to zero. The finite quantiles satisfy the hypothesis and converge in mean along an exhaustion, giving (1).

Step 6 [sharp cases]. For a single partner the factors are $`\min(1,(1-1/p)p^\alpha)`$. Take $`P`$ the product of an initial segment of retained primes. Use the pivot equal to the unit mask modulo $`P`$ and the partner one except on multiples of $`P`$. Then $`d=1/P`$, $`b=\varphi(P)/P`$, with equality in (1) if the segment consists of the factors $`(1-1/p)p^\alpha\le1`$. Each initial segment arises this way by monotonicity in $`p`$. The single-partner bound fails with two partners even for binary masks. Modulo six use the unit mask on $`x,y,x+y`$. Every primitive pair activates one, and $`b=d=1/3`$, violating the single-partner bound at $`\alpha=1/3`$.

Step 7 [fixed set of excluded small primes]. Retain every prime from some fixed threshold $`P_0`$ upwards, and fix $`k`$ and any slopes. For $`L=\log(1/d)\to\infty`$, write $`U(Y)=\prod_{P_0\le p\le Y}(1-1/p)`$. Over all masks at this deficit,

```math
U(kL)\exp(-o(1/\log L))\ \le\ \inf b\
  \le U(L)\exp(o(1/\log L)). \tag{3}
```

In particular the asymptotic is $`(1+o(1))U(L)`$ by [Mertens](../../archive/legacy/primitive-matching/matching-stability.md#6-the-elementary-product-estimate). For the upper bound take the largest initial segment whose product is at most $`e^L`$. The last prime is $`(1+o(1))L`$ by the prime number theorem, so the extra log cost is $`o(1/\log L)`$ by counting primes near $`L`$. Use Step 6 and increase the partner on the multiples to attain the exact deficit.

Step 8 [lower asymptotic]. Put $`\alpha=1/(L\log(kL))`$. For $`p>kL+k`$ the factors are one since $`p^\alpha-1\ge1/L`$. Between $`kL`$ and $`kL+k`$ the log loss is $`O_k(1/L)`$. For $`p\le kL`$,

```math
\log\frac{c_p}{1-1/p}\ \ge\
  \frac{\alpha\log p}{k}
  -O_k\left(\frac{\alpha\log p}{p}+\alpha^2\log^2p\right).
```

Indeed the cap at one contributes at least $`1/p`$ on the log scale, enough. Otherwise use $`(p-k_p)/(k_p(p-1))\ge 1/k-O_k(1/p)`$ in the log of the second expression in (1). Summing the errors costs $`o(1/\log L)`$ by elementary summation. The main term is $`\alpha L+o(1/\log L)`$ by the prime number theorem and cancels the power loss in (1).

Step 9 [application]. In any strict almost-cover frame of THM_ALL_RAYS Steps 8–9 fix a pivot ray and the real input. Freeze also the primitive inputs at primes dividing any determinant with this pivot. For almost every such choice complete the pivot to unimodular coordinates $`(x,y)`$ at the remaining places. Every other primitive input is a unit multiple of $`y+a_i x`$. Absorb that unit into the corresponding fused ray function. The disjunction in that theorem gives Step 1, with $`d`$ measured by unrestricted means and $`b`$ the probability of **certain** activation of the pivot. In particular all primes where only other directions coalesce may be retained.

Step 10 [checks]. The pivot_price_digits oracle checks 3,322 positive-deficit digit systems including 1,144 with repeated slopes, testing (2) before the root bound at $`\alpha=1/2`$ by rational enclosures after collecting common radicals. The pivot_price_masks oracle tests 36,267 finite single-partner inequalities and the 24 primitive pairs of the two-partner obstruction.
