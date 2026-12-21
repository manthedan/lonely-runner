# Bounds for divisibility by a further prime power

[Statement and proof map](README.md)

## 1. Setup and constants

We use the notation, numbering and profiles of gain55.md. In that paper substitute

```math
\eta=0.068,\quad \mu=1.068,\quad N=n/\mu,\quad d=1/(2N).
```

We argue on an almost-cover sequence with $`n`$ distinct speeds, $`n\to\infty`$ and uncovered measure $`\delta\to0`$, as in the [statement and reduction](README.md). In particular $`\delta\le10^{-16}`$ and $`N>8`$ eventually. We keep $`\Delta=0.000005`$. The error estimates in (4a) apply since $`2\mu+9\mu^2<3.6^2`$, and all weighted slopes are checked again.

We use (1)–(10) directly. The small-list argument after (1) is unnecessary since $`n\to\infty`$. In (11) take

```math
b=0.081183,\qquad c=1-2b=0.837634,\qquad
C_0=0.136001-J-cz,\qquad z<0.162400.
```

Indeed $`b-2b^2>\eta+10^{-6}`$ and $`0.136001/c<0.162400`$. The integer $`G`$ is obtained by taking the largest exponent for each prime such that at most $`bN`$ speeds fail divisibility by the corresponding prime power. The regular speeds are the multiples of $`G`$, and $`z`$ is the mass of the remaining exceptional speeds.

At prime $`p`$ consider the next prime power after that in $`G`$. The masses $`q`$ of its multiples and $`a=\mu-q`$ of its nonmultiples satisfy

```math
q\le q_{\mathrm{end}}=\eta+b+1/p.
```

Use $`C,D`$ for the charge and excess multiplicity on the set $`\mathcal A`$ of these multiples, and write $`r=q-C`$. Choose $`0.8\le\tau\le1`$ independently on each parameter rectangle. We seek upper bounds for $`r_\tau=q-\tau C`$, allowing a small loss of high weights for the four smallest primes, on a strip $`J_0\le J\le J_1`$. In particular $`0\le J\le\eta`$.

## 2. The four smallest primes

Take $`p=2,3,5,7`$. Alongside the original profile triples in (15)–(17) use [five more](extra.py), all for the rightward test. For the new triples use the same bounds (16) with their own constants and bounding boxes, verified by the same method.

We sharpen the shift term in (17) for every triple. By (12) we have $`I+J_{\mathrm{out}}\le M_0+J+\delta`$ and $`D+M_0\le C`$, so $`S_Q\ge a+\eta-2C-2J-4\delta`$. Put $`C'=\min(C,2\eta-J)`$, giving $`0\le C-C'\le2\delta`$. Combining with (10) and $`D\ge(C-\eta+J-\delta)_+`$ gives

```math
S_Q\ge a-\eta+
  \max\big(C'-\eta+J,2(\eta-C'-J)\big)-8\delta.
```

Use this maximum in (17) and keep $`J`$ as a variable. Use charge $`2\eta-J+HC'`$ for ordinary tests and $`\eta+H\min(\eta,C')`$ for rightward tests. The same $`\Delta`$ suffices since errors besides transport are at most $`(2+2H+8k)\delta`$ with $`H,k\le4`$ as in (15)–(17).

The exceptional-pair cost in (17) can use $`s_0 b^2`$ in place of $`b^2`$, with $`s_0=\min(1,z^2/b^2)`$. Indeed both members of every such pair are exceptional speeds, failing divisibility by a prime power in $`G`$. We allow a widening

```math
(w_2,w_3,w_5,w_7)=(0.0066,0.004,0.00235,0.00165)
```

and certify

```math
r_\tau=q-\tau C\le\alpha_p+w_p s_0. \tag{P1}
```


Here is the exact test in [lifts.py](lifts.py). Check that the left side minus the right side of the modified (17), including the error allowance, is strictly positive throughout $`\alpha_p+w_ps_0+\tau C'\le q\le q_{\mathrm{end}}`$. It suffices to check the two displayed endpoints of $`q`$ for

```math
J\in\{J_0,J_1\},\qquad C'\in\{0,\eta-J,\eta,2\eta-J\},
  \qquad s_0\in\{0,1\}.
```

Indeed the difference is a concave quadratic in $`q`$ plus terms affine in $`C',J,s_0`$ on each strip between successive break lines in $`C'`$. The coefficient of $`q^2`$ is $`-(k+d'+l-m)<0`$ in the notation of (16). Substituting either endpoint gives a concave function on the strip times the interval for $`s_0`$. Positivity at the vertices suffices even if the $`q`$ endpoints occur in reverse order at some vertices. Interpolate in $`q`$ wherever the interval is nonempty. Thus $`q-\tau C'\le\alpha_p+w_p s_0`$, proving (P1). The program finds candidate caps using integer square roots, checks the endpoint inequalities directly and takes the least successful cap, also allowing ordinary bounds with $`b^2`$ and no widening and the trivial bound $`q_{\mathrm{end}}`$.

Finally use the [combined ordinary and rightward tests](hybrid/README.md) and the [three simultaneous tests](triple/README.md) and take the minimum of these and the preceding caps. Their widening coefficients are the same, so this preserves (P1).

For use in [the high-speed graph](high.md), weight each regular integer $`u`$ by $`1-\tau Nc_{Gu}`$. At each of the four primes delete weight on high multiples of $`p`$ until the combined high and low weight on multiples, divided by $`N`$, is at most $`\alpha_p`$ or all high multiples have weight zero. By (14) and (P1) the loss of high mass is at most

```math
\sum_{p=2,3,5,7}w_p s_0
  =0.0146s_0\le0.0146 z/b\le0.21 z.
```

If the low mass on multiples already exceeds the cap, clip that low mass to the cap in the prime constraint and the mixed correction $`E_u`$. No remaining vertex of positive weight is divisible by that prime, so its $`E_u`$ is unchanged. This establishes the exact combined caps needed there.

## 3. Accounting for multiplicity at the other primes

For $`p\ge11`$ we bound $`r_\tau`$ without widening. We first describe the estimate at $`\tau=1`$ and then treat all $`\tau`$ together. Write $`T=C-D`$ locally. Thus

```math
T=|B_{\mathcal A}\cap\{X\ge2\}|,\qquad r+T=q-D.
```

The quantities in (12) obey

```math
I+J_{\mathrm{out}}=J'+T-D,\qquad M_0\ge T-D.
```

On $`B_{\mathcal A}`$ the difference $`X_{\mathcal W}-(X-2)_+`$ is zero at a single hit and $`2-X_{\mathcal A}`$ otherwise, giving the identity. A point counted in $`T`$ but outside $`B_{\mathcal W}`$ contributes at least one to the integrand for $`D`$.

For $`r>0`$, $`\beta=p/(p-1)`$ let

```math
\mathcal R(y)=\beta\frac{y_+^2}{r+T}-\frac{y_+}{p-1}.
```

The term $`R_0`$ of (12) is at least $`\mathcal R(T-D)`$. When this quantity is positive, $`M_0\ge T-D`$ puts it on the increasing branch of the quadratic. Otherwise use $`R_0\ge0`$. Thus

```math
S_Q\ge a+\eta+D-2T-2J+\mathcal R(T-D)-4\delta.
```

Use the upper estimate $`S_Q\le a^2+\rho_p(q)`$ of (18)–(19), and put

```math
K(q)=(q-\eta)^2+\rho_p(q),\qquad \rho_p(q)=A+B(\mu-q)^2.
```

For $`11\le p\le47`$ take $`A,B`$ as in (18), including the full error in $`A`$. The program checks $`-0.006\le B\le0`$. For $`p\ge53`$ take $`A=0,B=1/(p-1)`$ from (10). The function $`K`$ is convex, and for $`0\le q\le x`$,

```math
K'(q)\le2(x-0.06)+0.012(1.068)
<\begin{cases}
  0.16 & x=0.13,\\
  0.28 & x=0.19,\\
  0.42 & x=0.258001.
\end{cases}
```

We have $`q\le0.19`$. If $`q_{\mathrm{end}}>0.19`$, the verifier checks $`q-K(q)>2\eta+10^{-6}`$ at $`0.19`$ and at $`q_{\mathrm{end}}`$. By concavity the same would hold on the entire interval, contradicting (10).

Combining the shifted-product estimates now gives

```math
q-K(q)+D-2T+\mathcal R(T-D)\le2J+4\delta. \tag{P2}
```


## 4. Eliminating the two overlap variables

Suppose $`r\ge0.015`$. With $`r,T`$ fixed, $`q=r+T+D`$. The left side of (P2) increases in $`D`$ between zero and its actual value. For $`D>T`$ the derivative is $`2-K'(q)>0`$. For $`D<T`$, write $`t=0.068001`$, so $`T\le\eta-J+\delta\le t`$. The derivative is at least

```math
2-0.28-\frac{22t/(0.015+t)-1}{10}>0,
```

using $`p\ge11`$ and $`(T-D)/(r+T)\le t/(0.015+t)`$. The expression $`(2p x-1)/(p-1)`$ at this last upper bound $`x>1/2`$ decreases with $`p`$. Thus set $`D=0`$ to obtain

```math
r\le K(r+T)+\beta\frac{Tr}{T+r}+2J+4\delta.
```

For $`q=r+T`$, the derivative on the right in $`T`$ equals $`K'(q)+\beta(r/q)^2`$. In the finite range it is at least $`2q+(r/q)^2-2\eta`$. For $`p\ge53`$ it equals $`\beta(2q+(r/q)^2-2\eta-2/p)`$. Both are positive since

```math
2q+(r/q)^2\ge3 r^{2/3}\ge3(0.015)^{2/3}>2(0.068+1/53).
```

Also the derivative stays below $`0.42+1.1<2`$ up to $`T=\eta-J+\delta`$. Replace $`T`$ by $`\eta-J`$ with an additional error at most $`2\delta`$. The resulting upper bound increases with $`J`$, so with $`u=\eta-J_1`$ we get

```math
r-\beta\frac{ur}{u+r}-K(r+u)\le 2J_1+6\delta. \tag{P3}
```


The left side increases for $`0.015\le r\le0.19`$. If $`r+u\le0.13`$ its derivative is at least $`1-1.1(t/(t+0.015))^2-0.16>0`$. Otherwise use $`u/(r+u)\le0.068/0.13<0.53`$ and derivative at least $`1-1.1(0.53)^2-0.42>0`$. The function *\_large* in [lifts.py](lifts.py) selects the first millionth in this range where the left side exceeds $`2J_1+10^{-6}`$, and directly checks the result with rational arithmetic. This value $`\alpha_p`$ bounds $`r`$, including $`r<0.015`$. For $`p\ge53`$ the left side of (P3) is nondecreasing in $`p`$, so the cap evaluated at $`2048`$ itself is valid simultaneously for all primes above $`2048`$.

## 5. Partial weights at the larger primes

Put $`R=r_\tau`$ and $`\theta=1-\tau`$. We claim

```math
R\le\alpha_p+\theta(\eta-J_0+10^{-6}), \tag{P4}
```

where $`\alpha_p`$ here is the bound at $`\tau=1`$ from (P3). For the rest of the argument we use $`\alpha_p`$ to denote the final upper bound for $`r_\tau`$, also taking the minimum with the [three simultaneous tests](triple/README.md) when available.

If $`R<0.015+\theta T`$, (P4) follows directly from $`T\le\eta-J+\delta`$. Otherwise hold $`R,T`$ fixed in (P2), writing $`q=R+\tau(T+D)`$ and $`r+T=q-D`$. For $`D\le T`$ we have

```math
0\le x=\frac{T-D}{q-D}\le\frac{T}{0.015+T}
  \le X:=\frac{0.068001}{0.083001}.
```

Indeed $`q-D\ge0.015+T-\theta D`$. In this range the derivative in $`D`$ of the left side of (P2) is

```math
1+\tau(1-K'(q))-\frac{2px-1}{p-1}
  +\frac{\theta p}{p-1}x^2
  \ge 1+0.72\tau-\frac{22X-1}{10}+1.1\theta X^2>0.
```

The last two terms on the left decrease in $`x`$ together, and at $`X`$ their sum increases in $`p`$ because $`2X-\theta X^2>1`$. Both strict inequalities hold at the endpoints $`\tau=0.8,1`$ by *prelim* in [core.py](core.py), hence throughout. For $`D>T`$ the derivative is $`1+\tau(1-K'(q))>0`$.

Thus we can again set $`D=0`$. Now $`r'=R-\theta T\ge0.015`$ and $`q=r'+T`$ at this new endpoint. The remaining proof of (P3) applies to $`r'`$ with its value held fixed, giving $`r'\le\alpha_p`$ and hence (P4). This reasoning uses (P2) only when $`q-D>0`$. In that case the argument for the bound on $`R_0`$ also works at $`r=0`$.
