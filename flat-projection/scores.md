# The information in the spare part

[Main results and proof index](README.md)

Use the [incidence law and prime range](setup.md#2-conditioning-on-an-incidence). All primes in sums and lists are in $`\mathcal P`$. We will show that at a typical incidence in $`E`$ the whole vector of bits $`1_{p\mid n}`$ can be specified by a short code once $`x`$ is known.

## 1. A walk bounding extreme information

We claim that

```math
\Pr_\nu(\exists p\in\mathcal P:p\mid n,\ s_p(x)>6l)=O(e^{-l}).
\tag{5}
```

Use the stationary walk choosing $`x=c_i n`$ with fresh noise at label $`i`$, then a new label $`j`$ with law $`\pi_x`$. It is reversible because given $`x`$ the two labels are independent with law $`\pi_x`$. In the walk used below replace the transition by a loop if either of

```math
\frac{c_j}{(c_i,c_j)},\qquad
  \frac{c_i}{(c_i,c_j)}
```

exceeds $`N^3`$. This costs at most $`2N^{-2}`$ of the stationary transition probability. The first integer divides $`n`$, there are at most $`N`$ possibilities given $`i`$, and the reverse direction uses symmetry. The altered walk remains reversible. Call a strict increase of the $`p`$-valuation of $`c_i`$ an addition, and a strict decrease a deletion. Each step makes at most $`3e^l`$ distinct additions from $`\mathcal P`$ and at most that many deletions. Given any current state the probability of adding any prescribed $`p`$ is at most $`1/p`$.

Put $`J=\lceil e^{2l}\rceil`$. For each state $`j`$ make a fixed list $`\mathcal D_j`$ of primes of $`\mathcal P`$ whose probability of being deleted at least once in the next $`J`$ steps starting there is at least $`e^{-l}`$. The size is at most $`3Je^{2l}`$. At a step $`i\to j`$ mark one prime added outside $`\mathcal D_j`$ if there is one. Over $`J`$ steps the expected number of marks surviving without subsequent deletion to the last step is at least

```math
(1-e^{-l})J\,\Pr(\text{a stationary step is marked}).
```

The probability that a prime touched earlier is added is at most $`6J^2e^lN^{-e^{-l}}=o(e^{-l})`$ by the conditional bound and at most $`6Je^l`$ earlier primes per step. Otherwise all surviving marks are prime factors of $`c_{\mathrm{end}}/(c_{\mathrm{start}},c_{\mathrm{end}})`$.

With probability tending to one there are at most $`\lceil 2e^l\rceil`$ such marks. Indeed, given the starting label there are at most $`N`$ possible endpoints, and for one reachable endpoint that ratio is at most $`N^{3J}`$ by multiplication along the path. It has at most $`3Je^l`$ distinct prime factors in our range. For $`h=\lceil2e^l\rceil`$, a fixed prescription of $`h`$ distinct times and an added prime at each has probability at most $`N^{-h e^{-l}}`$ by successive conditioning. The union bound is

```math
N(3J^2e^l)^hN^{-he^{-l}}=o(e^{-l}).
```

Here $`he^{-l}\ge2`$ and $`h\log(3J^2e^l)=O(l e^l)=o(\log N)`$ by $`l\le(\log\log N)/2`$. Thus the expected number of surviving marks is at most $`h+o(Je^{-l})`$ and marks have stationary probability $`O(e^{-l})`$.

Finally in the original transition, if $`p\mid n`$ and $`s_p(x)>6l`$, then independently given $`x`$ the chance that $`p\mid x/c_j`$ is at most $`e^{-6l}`$. Apply this to one such $`p`$ chosen using $`i,x`$ before the draw of $`j`$. Unless this exception occurs, the valuation strictly increases. And the probability that there is any such $`p`$ belonging to $`\mathcal D_j`$ is at most $`3Je^{2l}e^{-6l}`$, by conditioning first on $`x,j`$ and then drawing $`i`$. The loop cost and the bound on marks prove (5).

## 2. Conditional information at a label

Order the primes increasingly. At an incidence $`(x,i)`$ let

```math
V_p=\operatorname{ord}_p(x/c_i),\qquad
d_p(x,i)=-\log\Pr_{\pi_x}(V_p\text{ has its realized value}
\mid (V_q)_{q<p}).
```

The condition specifies the earlier realized values. For Haar almost every $`x`$, the valuations are finite for every supported label and the probability at every step of a realized string is positive. Use

```math
w_p(x,i)=1_{\{V_p\ge1\}}d_p(x,i),\qquad
I(x,i)=\sum_p w_p(x,i).
```

The sum of all $`d_p`$ is the negative log of the probability of the entire realized string under $`\pi_x`$. $`I`$ is the part paid at its nonzero entries.

Write an incidence as $`z=c_i n`$. We claim that outside an exceptional event of $`\nu`$-probability $`o(l^{-4})`$, **simultaneously** for every $`p\mid n`$,

```math
\begin{aligned}
  s_p(z)&\le 6l,\\
  w_q(z/p,i)&=w_q(z,i)\qquad(q>p),\\
  \sum_q |w_q(z/p,i)-w_q(z,i)|
  &\ll s_p(z)+\log l+\sqrt{l(s_p(z)+\log l)}.
\end{aligned} \tag{A}
```

In particular the last bound is $`O(l)`$, and it is $`o(l)`$ when $`s_p(z)\le 2a`$.

Discard the event in (5), the event $`K(n)>4l`$ and any squared prime of the range dividing $`n`$. These cost $`o(l^{-4})`$ by the Bernoulli exponential moment and $`\sum_p p^{-2}`$. At fixed $`z`$ and $`p`$ with positive $`r_p(z)`$, use the conditional law of labels given $`p\mid n`$. This is exactly $`\pi_{z/p}`$ since it removes the labels with $`c_i\nmid z/p`$ and otherwise retains their relative weights. Its valuation strings at $`z/p`$ are those at $`z`$ with the coordinate $`p`$ decreased by one.

Let $`P,P'`$ be the laws on the original valuation strings at $`z`$, before and after conditioning on $`V_p\ge1`$. For a string realized under $`P'`$, write $`L_q`$ for the log ratio of its next-coordinate probabilities under $`P'`$ and $`P`$, given its prefix. Then

```math
L_q=d_q(z,i)-d_q(z/p,i),\qquad
\sum_q L_q=s_p(z),\qquad
L_q=0\quad(q>p).
```

The first identity uses the bijective shift on supported strings, the last that the full condition is in the prefix after $`p`$. Under $`P'`$ one has

```math
\mathbb E_{P'}\prod_q\left((1+e^{-L_q})/2\right)\le 1.
```

Each factor’s conditional expectation given the prefix is at most one by summing only over supported values under $`P'`$. Consequently except with conditional probability at most $`l^{-10}`$,

```math
\sum_q\log\cosh(L_q/2)\le s_p(z)/2+10\log l.
```

As $`\log\cosh(u/2)\gg\min(u^2,|u|)`$, Cauchy gives a bound
$`O(s_p(z)+\log l+\sqrt{l(s_p(z)+\log l)})`$ on $`\sum_{q\mid n}|L_q|`$ for $`K(n)\le4l`$.

The coordinate $`p`$ itself is lost from the positive entries since $`V_p=1`$. In this case $`d_p(z/p,i)`$ is the negative log of the conditional probability of value one under $`P'`$ given the prefix. The chance of seeing this specific value when its conditional probability is less than $`l^{-10}`$ is at most $`l^{-10}`$. Thus $`d_p(z,i)\le |L_p|+10\log l`$ except for this added cost. Average both conditional exceptions after multiplying by $`r_p(z)`$ and sum in $`p`$. The loss is $`O(l^{-9})`$ since $`\mathbb E_\nu\sum_p r_p(z)=l+O(1)`$. This proves (A).

## 3. The change of variables nearly preserves mass

Fix $`\alpha>0`$. Choose a deterministic $`\rho=o(l)`$ dominating the bound in (A) for $`s_p\le2a`$. By averaging choose $`\theta\in[\alpha/2,\alpha]`$ with

```math
\nu\{|I-\theta l|\le 2\rho\}=o(1).
```

Here $`\theta`$ may depend on $`N`$. Put

```math
F=\{(x,i):|\log S(x)|\le a,\ I(x,i)\ge\theta l\},
  \qquad A_p(x,i)=1_F\,w_p(x,i)/I(x,i)
```

with value zero off $`F`$. For a point of $`F`$ delete one prime from $`n=x/c_i`$ with probabilities $`A_p`$, keeping the same label. This sends the measure $`1_F\,d\nu`$ to the density

```math
Z(y,i)=\sum_p p^{-1} A_p(py,i)
```

with respect to $`\nu`$. This identity holds for tests of arbitrary events in the new incidence $`(y,i)`$ by Haar substitution at fixed label. We claim

```math
\|Z-1_F\|_2=o(1). \tag{B}
```

First the diagonal in $`\mathbb E_\nu Z^2`$ is at most $`\sum p^{-2}=o(1)`$. For distinct primes the substitution $`z=pq y`$ at fixed label gives the off-diagonal exactly as

```math
\mathbb E_\nu W(z,i),\qquad
W(z,i)=2\sum_{\substack{p,q\mid n\\p<q}}
A_q(z/p,i)A_p(z/q,i),\qquad z=c_i n.
```

For every point $`W\le K(n)`$ by summing over both orders and bounding one factor by one. Thus the exceptional event of (A) costs $`o(1)`$ by Cauchy.

Suppose (A) holds and $`W>0`$. Let

```math
T=\{p\mid n:(z/p,i)\in F\}
```

using just the primes of $`\mathcal P`$ as always. For each $`p\in T`$ we have

```math
-a\le \log S(z)\le a+6l,\quad
I(z/p,i)\ge\alpha l/2,\quad |I(z/p,i)-I(z,i)|\ll l.
```

For $`q>p`$ we have $`w_q(z/p,i)=w_q(z,i)`$. Consequently, summing first in the earlier prime and using $`\sum_p A_p(z/q,i)\le1`$,

```math
W\le \frac{2I(z,i)}{\min_{p\in T} I(z/p,i)}=O_\alpha(1).
```

By [the gap (4)](setup.md#4-a-further-restriction-on-the-parameter) we may therefore discard $`|\log S(z)|>a`$ at cost $`o(1)`$.

In the remaining range, $`s_p(z)\le2a`$ for every $`p\in T`$. Thus $`I(z,i)\ge\theta l-\rho`$. Discarding the narrow boundary in $`I`$ costs $`o(1)`$, leaving only $`(z,i)\in F`$. Here we obtain a bound with leading constant one. Write $`I=I(z,i)`$ and $`w_q=w_q(z,i)`$. Summing over the later prime and applying (A) to the sum on the earlier primes gives

```math
\begin{aligned}
  W&\le \frac{2}{(I-\rho)^2}\sum_{q\in T}
    w_q\sum_{\substack{p\in T\\p<q}} w_p(z/q,i)\\
  &\le \frac{2}{(I-\rho)^2}\sum_{q}
    w_q\left(\sum_{p<q}w_p+\rho\right)
    \le \frac{I^2+2\rho I}{(I-\rho)^2}=1+o(1).
\end{aligned}
```

It follows that $`\mathbb E_\nu Z^2\le\nu(F)+o(1)`$.

Finally $`\mathbb E_\nu Z=\nu(F)`$ and the mass sent outside $`F`$ is $`o(1)`$. Indeed, outside the exceptional set at the source in (A) all destinations satisfy $`-a-6l\le\log S(y)\le a`$. The destinations with $`|\log S(y)|>a`$ have $`o(1)`$ mass by Cauchy, [the gap (4)](setup.md#4-a-further-restriction-on-the-parameter) and the bound on $`\mathbb E_\nu Z^2`$. Otherwise the deleted prime has $`s_p(x)\le2a`$, so $`I(y,i)`$ differs from the source value by at most $`\rho`$. The exceptional source boundary has mass $`o(1)`$. This proves $`\mathbb E_\nu Z 1_F=\nu(F)+o(1)`$ and hence (B).

## 4. The flux across a fixed level

Since $`S(x/p)\le S(x)`$, deletion never crosses the threshold $`g`$ upwards. Applying (B) to the indicator of $`S\ge g`$ shows

```math
\mathbb E_\nu\sum_{p\mid n} A_p(x,i)\,
1_{\{S(x)\ge g>S(x/p)\}}=o(1). \tag{C}
```

But on the original event $`E=\{G\ge g,S\le C\}`$, every noncrossing deletion must have $`s_p(x)\le\log(C/g)`$. The expected total $`w_p`$ of such primes on $`E`$ is $`O_{g,C}(\sqrt l)`$.

To verify this last assertion, conditional on $`x`$ the expected cost of the specific value $`V_p=j`$ is at most

```math
-\Pr(V_p=j\mid x)\log\Pr(V_p=j\mid x)
```

by concavity applied over the prefixes. Summing for $`j\ge1`$ gives the upper bound

```math
-r_p\log r_p+
  r_p\,\operatorname{Ent}(V_p\mid x,\ V_p\ge1)
```

where $`\operatorname{Ent}`$ denotes entropy in nats, with the second term zero at $`r_p=0`$. The second terms summed in $`p`$ and averaged over all $`x`$ are $`o(1)`$ by conditioning reducing entropy. Indeed each is at most $`p^{-1}\operatorname{Ent}(V_p\mid V_p\ge1)`$ after averaging, and the conditional excess valuation is geometric with entropy $`O((\log p)/p)`$. For $`r_p\ge g/C`$ we have $`-r_p\log r_p\ll_{g,C} r_p(1-r_p)`$, so [the covariance bound (3)](setup.md#3-choice-of-prime-range) proves the assertion.

Divide by the minimum source $`I\ge\alpha l/2`$ on $`F`$. Thus only $`o(1)`$ of the mass in $`E\cap F`$ can avoid crossing. By (C) we conclude $`\nu(E\cap F)=o(1)`$. For large $`N`$, $`E`$ lies in $`|\log S|\le a`$. Hence for every fixed $`\alpha>0`$,

```math
\nu(E,\ I\ge\alpha l)=o(1).
```

The zero entries cost $`o(l)`$ in expectation on $`E`$ by the same concavity, the covariance bound and
$`-(1-r)\log(1-r)\le\xi r+O_\xi(r(1-r))`$ for every fixed $`\xi>0`$.

Consequently on conditioning on $`E`$ the full negative log probability of the realized valuation string is $`o(l)`$ in probability. Keep all strings of conditional probability at least $`e^{-\alpha l}`$, at most $`e^{\alpha l}`$ in number. By mapping these strings to their nonzero indicators, we obtain a list of at most $`e^{\alpha l}`$ bit vectors determined by $`x`$. The actual bit vector belongs to the list with probability $`1-o(1)`$, also when drawing the label by $`\omega_x`$ after conditioning on $`E`$, by [the domination (2)](setup.md#2-conditioning-on-an-incidence). This is the short list used in [the divisor-window argument](windows.md).
