# Arbitrary marks and intervals

Use the [setting](README.md#1-setting) and the [marked theorem](README.md#3-marked-intervals). Keep (1) and (3) there throughout. We may suppose $`0<\eta\le\delta<1/2`$ by decreasing the parameters. Write $`\lesssim`$ for estimates up to subpower losses. Fix

```math
\theta=\eta/100.
```

Sections 1–2 still work with pointwise pair load $`N^{o(1)}`$.

## 1. A short Fourier expansion

Follow [the positive square construction](../high-steps/planes.md#2-positive-mask-approximation), with the following choice of losses. Let $`L\to\infty`$ be subpower and so large that all divisor counts of the labels and the pair load are $`L^{o(1)}`$. The scores involving $`\gcd(v,n_v)>L`$ in any position cost $`o(1)`$. Indeed for each $`d\mid v`$ the condition $`d\mid n_v`$ gives a pair bound $`O_K(1/(d N^2))`$ as in [the proof at (4)](centered.md#2-only-subpower-coefficients-remain). Sum over $`d>L`$, over the label pairs and over completions with the pair cap.

For each label put

```math
\begin{aligned}
  w_v(n)&=\left(\sum_{\substack{d\mid(v,n)\\ d\le L}}
    (\mu_{\mathrm{ar}}*\sqrt{p_v})(d)\right)^2
    =\sum_{\substack{l\mid(v,n)\\l\le L^2}}c_{v,l},
\end{aligned}
```

with $`\mu_{\mathrm{ar}}`$ the Möbius function and divisor convolution. The square is nonnegative and exact at all remaining numerators. We have $`\sum_l |c_{v,l}|\le L^{o(1)}`$ from the divisor count. Its numerator mean differs from the original one by $`O(L^{-1+o(1)})`$, since only a fraction $`L^{-1+o(1)}`$ of numerators was changed.

Take a nonnegative smooth majorant $`\psi_v`$ for each interval, supported on a fixed compact set with integral excess $`O(1/L)`$ and derivatives $`O_j(L^j)`$ of order $`j`$, by widening and smoothing. Upper bound the score at each triple by the product of

```math
\sum_{n\in\mathbb Z} w_v(n)\psi_v(N(vt-n))
```

over the three labels and reinstate all times. The zero modes over $`\mathcal T`$ give the required product sum up to $`o(1)`$ by the numerator means and the uniform integral excess.

For each $`l`$ the term with coefficient $`c_{v,l}`$ has frequencies $`m v/l`$, $`m\in\mathbb Z`$, and Fourier coefficients

```math
\frac{c_{v,l}}{N l}
\widehat\psi_v\left(\frac m{N l}\right).
```

Keep just $`|m|\le M=N^{1+\theta}`$. The omitted absolute tail per label is smaller than any fixed negative power by integration by parts, using $`L=N^{o(1)}`$. All absolute sums and label and divisor counts cost at most fixed powers of $`N`$, so this costs $`o(1)`$ in total. The retained coefficients are $`\lesssim N^{-1}`$.

## 2. A line is necessary

After expansion, a term in the integral satisfies

```math
m_1 x'+m_2 y'+m_3 z'=0,\qquad
x'=x/l_1,\quad y'=y/l_2,\quad z'=z/l_3.
```

Outside the zero vector, all three multipliers are nonzero by (3). Dividing labels by the $`l_i`$ can lower a pair height by at most a subpower factor, so a two-coordinate relation of height at most $`M`$ is impossible.

Fix $`x,y,c,l_1,l_2,l_3`$ at cost $`N^{2+o(1)}`$. With $`c'=c/\gcd(c,l_3)`$ we have $`c'\mid z'`$. The pair $`(m_1,m_2)`$ belongs to

```math
\Lambda=\{(s,t)\in\mathbb Z^2:c'\mid s x'+t y'\},
  \qquad \det\Lambda=\frac{c'}{\gcd(c',x',y')}\gtrsim N^{1+\delta}.
```

Each such pair leaves a nonzero prescribed product $`m_3 z'`$, so gives only subpower choices of $`m_3,z`$. If $`\Lambda\cap[-M,M]^2`$ spans the plane, its cardinality is $`\lesssim N^{1+2\theta-\delta}`$ as in [the centered count](centered.md#2-only-subpower-coefficients-remain). If it is contained in a line and the shortest nonzero lattice vector has norm above $`N^{\eta/2}`$, its cardinality is $`O(1+N^{1+\theta-\eta/2})`$. Multiplying by the costs of the fixed choices and the three coefficients shows both cases cost $`o(1)`$.

In the remaining case, for any contributing term write

```math
(m_1,m_2)=r(P,Q)
```

for the shortest vector $`(P,Q)`$ of that line in $`\Lambda`$ and an integer $`r`$ with $`1\le |r|\le M`$. Both $`P,Q`$ are nonzero. Put

```math
a=P l_2,\qquad b=Q l_1,\qquad
W=a x+b y,\qquad q=\gcd(W,z).
```

Then $`|a|,|b|\le N^\eta`$ and $`c'\mid W`$, so $`c'\mid q`$ and $`c/\gcd(c,q)\le l_3`$.

Moreover

```math
r l_3 W=-m_3 l_1 l_2 z\ne0,
```

whence $`|W|/q\le |m_3| l_1 l_2`$ and $`z/q\le |r| l_3`$, both at most $`N^{1+\eta}`$. This is precisely (4) of the [marked theorem](README.md#3-marked-intervals). Its exclusion completes the proof.

## 3. Removing sparse exceptions

For the corollary take

```math
0<\eta<\min(\delta,\epsilon,1/2)/100
```

using the original parameters. It suffices to show that the score on the exceptional triples (4) costs $`o(1)`$ before any Fourier expansion. Apply Theorem 1 to the same scores with enclosing centered intervals and unit marks. Thus any $`o(N^3)`$ exceptional triples contribute $`o(1)`$. Indeed Theorem 2 then applies to the other triples, whose product sum is no larger. In all four cases below we get a fixed power saving in the number of exceptional triples.

First fix $`y,z`$ and the choices of $`a,b,c,q`$ in (4), at a cost of at most $`N^{2+2\eta+o(1)}`$ by the divisor bound. Observe that

```math
q\ge \frac q{\gcd(q,x,y)}
  \ge \frac{c/\gcd(c,x,y)}{c/\gcd(c,q)}
  \ge N^{1+\delta-\eta}.
```

The middle bound follows by replacing $`q`$ by $`\gcd(c,q)`$ in the first quotient, which can only decrease it.

1. With the additional divisor $`g`$ of $`x`$, we have $`kq\equiv b y\bmod g`$. As $`\gcd(g,q)`$ divides both $`b y`$ and $`z`$, we have

```math
\frac g{\gcd(g,q)}
  \ge \frac{g}{|b|\gcd(g,y,z)}
  \ge N^{\epsilon-\eta}.
```

Thus there are $`O(1+N^{1+2\eta-\epsilon})`$ choices of $`k`$, each giving at most one $`x`$. The number of choices of $`g`$ is subpower, proving the first case.

2. Write $`x=g u`$ on its assigned grid. Then $`a g u\equiv-b y\bmod q`$. Put $`d=\gcd(q,a g)`$. We have $`d\mid a x`$ and $`d\mid b y`$, so $`d\le |a b|\gcd(q,x,y)`$ by comparing prime powers. Thus $`q/d\ge N^{1+\delta-3\eta}`$. There are at most $`1+N^{1-\delta+3\eta+o(1)}`$ choices of $`u`$ in that residue class. Sum over the subpower choices of $`g`$.

3. For fixed data the possible $`x=(k q-b y)/a`$ lie on a single translated progression of step $`q/\gcd(q,a)\ge N^{1+\delta-2\eta}`$ and half-length at most $`N^{1+\eta}`$ after choosing its midpoint. Indeed the admissible $`k`$ occupy a single class modulo $`|a|/\gcd(q,a)`$. The hypothesis leaves at most $`N^{1-\epsilon}`$ possibilities.

4. Instead fix $`x,y,a,b`$ and the divisor $`q`$ of the nonzero integer $`a x+b y`$ at cost at most $`N^{2+2\eta+o(1)}`$. Since $`q\ge N^{1+\delta-\eta}`$, the grid $`q[1,N^{1+\eta}]`$ has at most $`N^{1-\epsilon}`$ eligible labels $`z`$.

In all cases multiplying the choice counts gives $`o(N^3)`$, as required. In case 2 we could instead fix $`y,a,b,c`$ and impose the same argument modulo $`\gcd(c,q)`$, with only subpower choices of this divisor. This removes $`o(N^2)`$ pairs $`x,y`$ by the same count. Thus case 2 alone does not need sparsity.
