# A base list and one additional direction

[Main results and proof index](README.md)

Write $`H_0=B/G`$, $`F=\max(2,H_0/N^2)`$, with $`B,G`$ as in [the result](README.md#1-the-grid). In this chapter $`V`$ almost covers, $`b\ge1`$ is fixed and

```math
X\to\infty,\qquad \log X=O(\log\log N),\qquad
\log\log(3F)=o(\log X),\qquad 0<\rho\le1/(NX). \tag{1}
```

Thus $`F=N^{o(1)}`$. For every speed write $`v/G=a_v/e_v`$ in lowest terms. Fix the angle $`\theta`$, write $`n_v=\operatorname{round}(v\theta)`$ and call a speed near when $`|v\theta-n_v|\le\rho`$.

## 1. The lists

Choose $`L\to\infty`$ with

```math
\log\log(3F)=o(\log L),\qquad
\log L=o(\log X)
```

so there are only $`o(N)`$ speeds with $`L<e_v\le L^2`$ or $`LB<v\le L^2 B`$. Average the sum of the two counts over strips in which $`\log L`$ doubles. Within each family the strips are disjoint. Start at $`\log L=\sqrt{(1+\log\log(3F))\log X}`$ and stop before $`\log L`$ exceeds $`\sqrt[4]{(1+\log\log(3F))(\log X)^3}`$. Put

```math
J=\exp((\log\log N)^2),\qquad
U=\{v\in V:v\le LB,\ e_v\le L\}.
```

Then $`L=(\log N)^{o(1)}`$, in particular $`L^2<J`$ eventually. As in [the list cutoff](../height-credit/grid.md#1-one-rational-direction), the simultaneous restriction theorem implies that $`U`$ almost covers.

Set $`A_0=b L H_0`$ and take a shortest nonzero integer vector $`(f_0,j_0)`$ with $`f_0>0`$ for the norm

```math
\|(a,t)\|_*=\max\big(|a|/A_0,|aG\theta-t|/\rho\big).
```

Such a vector exists as in [the strip lemma](../height-credit/strip.md#1-two-coordinates-in-the-strip). Write $`r_0=j_0/(G f_0)`$. Adjoin to $`U`$ the list

```math
T=\{w\in V\setminus U:w\text{ near},\
w\le bLB,\ e_w\le J,\ w r_0=n_w\},\qquad W=U\cup T.
```

## 2. Retaining the credit

The enlarged list satisfies

```math
C_b(W,W\cap S_\rho(\theta))
  \le C_b(V,S_\rho(\theta))+o(1),\qquad
S_\rho(\theta)=\{v\in V:v\text{ near}\}. \tag{2}
```

We record the change needed in [the strip estimate](../height-credit/strip.md#2-averages-of-reciprocals-of-large-primes). For every fixed $`\gamma>0`$,

```math
\frac1N\sum_{\substack{w\in S_\rho(\theta),\ w\le bLB,\ e_w>L^2\\
w r_0\ne n_w\ \text{or}\ e_w>J}}
\Pr_{n\bmod w}(\gcd(n,a_w)>e_w^\gamma)=o(1). \tag{3}
```

For $`e_w\ge J`$ this follows directly from $`a_w\le A_0 e_w`$ by the [large denominator calculation](../height-credit/strip.md#3-the-random-center), with no condition on the direction.

For the remaining terms group $`E\le e_w<E^2`$ starting at $`E=L^2`$ and squaring while $`E<J`$. Use the two basis coordinates of the strip estimate. The second is nonzero and the product of the two box sizes in (3) there is

```math
6 A_0\rho E^4\le6 b N L F E^4.
```

Replace $`R=(\log E)^2`$ by $`R=(\log(EF))^2`$. The proof of (5) there now bounds the number of speeds with $`\sum_{p\mid a_w,\,p>R}1/p>\eta`$ by

```math
O_b\left(N^{1/2}+N E^7 F \exp(-\eta R/2)\right)
```

for every fixed $`\eta>0`$. Indeed $`R=(\log N)^{o(1)}`$ uniformly by (1), so for $`P=(\log N)^2`$ the expansion error $`\exp(O(R\log P))`$ remains $`N^{o(1)}`$. The large-prime tail beyond $`P`$ is $`o(1)`$ since $`a_w\le A_0 J`$ here.

The bounds sum to $`o(N)`$, since $`E^7 F\le (EF)^7`$ and $`\log E`$ doubles. For every other speed the required probability is at most $`\eta+O(\log(2R)/(\gamma\log E))=\eta+o(1)`$, since $`\log\log(3F)=o(\log L)`$. Letting $`\eta`$ decrease to zero proves (3).

At a center $`z`$ charged in $`W`$ but free in $`V`$, the winner $`v`$ in $`W`$ lies in $`U`$ and there is a near $`w`$ outside $`W`$ giving that center with $`w\le b v`$. The strips $`L<e_w\le L^2`$ and $`LB<w\le L^2 B`$ cost $`o(1)`$ by the choice of $`L`$, since $`2/(Nv)\le 2b/(Nw)`$. Else $`w\le bLB\le L^2B`$ forces $`w\le LB`$, so $`e_w>L^2`$ as $`w\notin U`$. For $`w\le v/L^{1/4}`$ the charge is at most $`2/L^{1/4}`$ in total. In all other cases $`e_w>L^2`$ and $`w`$ occurs in (3). The [shared-center calculation](../height-credit/grid.md#1-one-rational-direction) gives

```math
\gcd(wz,a_w)\ge (w/v)e_w/e_v>e_w^{3/8}.
```

Apply (3) with $`\gamma=3/8`$ and sum over one choice of $`w`$ per center. This costs $`o(1)`$. A charge common to the two lists is no larger on the left of (2), which proves the claim.

## 3. Two reference rationals

If every near speed in $`U`$ satisfies $`v r_0=n_v`$, then the same holds on $`W`$. This is already the required line conclusion. Otherwise take a near speed $`v\in U`$ with $`v r_0\ne n_v`$, and put $`(f_1,j_1)=(a_v,e_v n_v)`$. Its norm is at most $`L`$. Hence the two distinct rationals $`j_i/f_i`$ satisfy

```math
1\le f_i\le b L^2 H_0,\qquad |f_i G\theta-j_i|\le L\rho
  \qquad (i=0,1).
```

Take

```math
S=\operatorname{lcm}\{e_v:v\in U\},\qquad
c=G/S,\qquad U'=U/c,\qquad U_*=\lceil bSL^2 H_0\rceil.
```

Here $`c`$ is a positive integer, $`U'`$ is integral and $`U'`$ has maximum at most $`U_*`$. Indeed $`v/c=S a_v/e_v`$. Also $`S\le\lfloor L\rfloor!`$, so

```math
U_*\le N^{2+o(1)},\qquad
\log\log(3\max(2,U_*/N^2))=O(\log L+\log\log(3F)).
```

Only $`U`$ is divided by $`c`$. The extra labels in $`T`$ need not be multiples of $`c`$.

For any positive integer $`D=X^{o(1)}`$ put $`\vartheta=D\theta`$. At the angle $`c\vartheta`$ the distinct rationals $`D j_i/(S f_i)`$ have positive integer witnesses $`S f_i\le U_*`$, since

```math
|S f_i c\vartheta-D j_i|\le D L\rho=o(1/N).
```

These are the hypotheses of [the primitive vector estimate](../height-grid/centers.md#1-a-strip-of-primitive-vectors). There one may use an upper bound $`U_*`$ for the maximum throughout. The proof uses only upper bounds for both the speeds and the two witnesses.
