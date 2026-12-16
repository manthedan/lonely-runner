# Iteration with two distinguished small primes

[Main theorem](README.md) · [Density penalty](penalty.md) · [Triple weights](weights.md) · [Checker](check.py)

Use the hypotheses and notation of the main theorem. Suppose
$`A`$ has no primitive triple on the chosen subgroups and $`|A|\ge B`$.
We prove that its ordinary triple density satisfies

```math
\tau=\Pr_{x,y\in G}[x,y,x+y\in A]<
\begin{cases}
  10^{-7}&\lambda>0,\\
  10^{-8}&\lambda=0.
\end{cases} \tag{1}
```

Each unqualified probability in this proof uses independent uniform
inputs. Put $`S=\{13,19\}`$. The tested primes in $`S`$ are called
small and all remaining tested primes are called tail primes.
We keep track of a possible exclusion on the second input.
For example, when $`x`$ is in $`H_{13}\cap H_{19}`$ and
$`y\in H_{19}\setminus H_{13}`$, we use the information that
$`x+y`$ is also outside $`H_{13}`$. This saves a term at the next step.

## 1. Conditional counts

For $`K\subseteq\mathcal P`$ put $`H_K=\bigcap_{p\in K}H_p`$.
Write $`p\in K`$ and $`q\in\{0\}\cup((K\cap S)\setminus\{p\})`$.
Use $`P_0=G`$ and $`P_q=G\setminus H_q`$ for $`q\ne0`$. Write

```math
\begin{aligned}
  U(K,p,q)&=\Pr[x,y,x+y\in A,\ y\in P_q\mid x\in H_K,\ y\in H_p],\\
  C(K,p,q)&=\Pr[x,y,x+y\in A,\ x\in P_q\mid x\in H_K,\ y\notin H_p].
\end{aligned}
```

In particular the exclusion in each line is part of the event
being measured, with no renormalization. Put
$`B_p=C(\{p\},p,0)`$. We will also use $`C(\{p\},p,q)`$ with
$`q\in S\cap\mathcal P`$ different from $`p`$, using the same definition
even though $`q\notin\{p\}`$.

Writing $`p'=p`$ for $`p\in S`$ and $`p'=0`$ otherwise, we have

```math
C(K,p,q)\le\frac{p}{p-1}
\sum_{r\in\mathcal P\setminus\{p,q\}}
  \frac{U(K\cup\{r\},r,p')}{r^{1+\mathbf1_{r\notin K}}}. \tag{2}
```

Indeed some $`H_r`$ contains both inputs of every counted triple.
Neither $`p`$ nor $`q`$ is possible. The different prime labels
are independent by their relatively prime indices. Thus the
condition on $`y`$ costs the prefactor when we first return to
uniform $`y\in G`$. For small $`p`$ retain $`y\notin H_p`$ in the
event, and for tail $`p`$ drop it. Drop $`x\in P_q`$ after excluding
$`r=q`$. For $`r\notin K`$ both inputs must meet the new test. For
$`r\in K`$ only $`y`$ must, giving the claimed factors.

Use $`a_p,D_p`$ of [the density estimate](penalty.md#2-consequences-at-a-tested-prime).
For each of the nine tables of [weights.md](weights.md#3-nine-rational-tables)
we have

```math
U(K,p,q)\le
  X C(K,p,0)+Y C(\{p\},p,q)+\frac{Z(D_p,\lambda)}{1-\lambda/2}.
\tag{3}
```

To apply that proof take $`F=H_p`$, $`H=H_K`$, $`C=A\cap H_p`$ and
$`P=P_q\cap H_p`$. The set $`P`$ is invariant under $`H_K`$.
For the family take the other $`p-1`$ fibers of $`A`$, translated
to $`H_p`$ as in [penalty.md](penalty.md). Then
$`\phi(u)=\Pr[y,y+u\in A\mid y\notin H_p]`$ on $`H_p`$.
This gives precisely the two charges in (3). We also have the
simple bound

```math
U(K,p,q)\le\Pr[y\in A\mid y\in H_p]=(1+\lambda+a_p)/3. \tag{4}
```

## 2. Seven cases for the prime sum

Choose a row of the following table so that
$`\lambda_-\le\lambda\le\lambda_+`$ and every tested tail prime
is either one modulo three or at least the cutoff $`c`$.

```math
\begin{array}{c|cc|r|r}
  c&\lambda_-&\lambda_+&10^6 M&\text{rounds used}\\\hline
  29&1/23&1/5&8450&76\\
  29&1/29&1/29&8450&94\\
  41&1/41&1/41&7250&59\\
  47&1/59&1/47&6660&62\\
  59&1/101&1/59&5850&60\\
  101&0&1/101&5100&334\\
  \infty&0&0&4140&388
\end{array}
```

Use the last row exactly when $`\lambda=0`$. The rows cover all
possibilities by the list of primes two modulo three. In each
case let $`t_1<t_2<\cdots`$ be all primes from 29 on that are one
modulo three or at least $`c`$. The checker verifies

```math
\sum_i 1/t_i^2\le M
```

by rounding each summand through $`10^5`$ up to a multiple of
$`10^{-14}`$ and adding $`10^{-5}`$ by comparison with the integral
over all larger integers.

## 3. Finite iteration

A state of the iteration stands for all $`U(K,p,q)`$ with given

```math
(F,j,u,q)=
  \big(K\cap S,\ |K\setminus S|,\ p',\ q\big).
```

Here $`F`$ denotes the set of small primes in $`K`$.
Take every $`F\subseteq S`$, $`0\le j\le8`$, and $`u\in F`$, also
allowing $`u=0`$ when $`j>0`$. Take $`q\in\{0\}\cup(F\setminus\{u\})`$.
Some states can have no examples. For each state maintain a
common upper bound $`V(F,j,u,q)`$, starting at one. Out of range
take the bound one throughout.

To bound (2), write $`l=u`$ for $`u\ne0`$ and $`l=t_1`$ for $`u=0`$,
so $`p\ge l`$. Use the following expression $`C^*(F,j,u,q)`$,

```math
\begin{aligned}
  w&=V(F,j+1,0,u),\qquad v=V(F,j,0,u),\\
  C^*(F,j,u,q)&=\frac l{l-1}\left[
    \sum_{r\in S\setminus\{u,q\}}
    \frac{V(F\cup\{r\},j,r,u)}{r^{1+\mathbf1_{r\notin F}}}
    +Mw+
    \sum_{i=1}^{j-\mathbf1_{u=0}}
    \max_{r\ge t_i}\left(\frac vr-\frac w{r^2}\right)\right].
\end{aligned} \tag{5}
```

The value $`v`$ is only needed if the last sum is nonempty.
The small-prime terms in (5) allow both small primes even if
one or both are untested. For the tail, first charge $`w/r^2`$
at every prime, including $`p`$ if it is a tail prime.
For each tail prime in $`K`$ other than $`p`$, correct that charge
to $`v/r`$. The $`i`$-th such prime in increasing order is at least
$`t_i`$. For the resulting upper bound take a maximum over real
$`r\ge t_i`$, namely

```math
\begin{cases}
  v/t_i-w/t_i^2 &t_i v\ge2w,\\
  v^2/(4w)&t_i v<2w.
\end{cases}
```

When $`v=0<w`$ use a supremum in this formula. It follows that
$`C(K,p,q)\le C^*(F,j,u,q)`$, also for the singleton cases in (3).

Use $`B^*(u,q)`$ for the singleton form of (5), taking
$`F=\{u\},j=0`$ if $`u\ne0`$ and $`F=\varnothing,j=1`$ otherwise.
Define $`d`$ at $`u`$ as the nonnegative root

```math
(l-1)d\big((l-6)d+5\lambda_-\big)
=\begin{cases}
  50 B^*(u,0)&\lambda>0,\\
  65 B^*(u,0)&\lambda=0.
\end{cases}
```

Then $`D_p\le d`$ and $`a_p\le(l-1)d`$ by
[the density penalty, (4)–(5)](penalty.md#2-consequences-at-a-tested-prime).
Indeed the root decreases with $`l`$ and with the coefficient
$`\lambda_-`$ when the right side is fixed. Its product with
$`l-1`$ also decreases, by writing the quadratic in that product
and noting that $`(l-6)/(l-1)`$ increases.

At each state keep the least of the previous bound, the mass
bound $`(1+\lambda_++(l-1)d)/3`$ from (4), and the nine values

```math
X C^*(F,j,u,0)+Y B^*(u,q)
  +\frac{Z(d,\lambda_-)}{1-\lambda_+/2}. \tag{6}
```

This last bound follows from (3) since the function $`Z`$ is
nondecreasing in its first argument and nonincreasing in its
second. Use only the previous round in computing these values.
The new bounds are therefore valid by induction. At the end
of any round we have

```math
\tau\le M V(\varnothing,1,0,0)
  +\sum_{r\in S} V(\{r\},0,r,0)/r^2 \tag{7}
```

by the same union bound on failing tests.

## 4. Exact arithmetic

The function `iteration` in [check.py](check.py) evaluates these
updates until (7) proves (1). The round counts are in §2.
All computations use integers. In the checker the set $`F`$ of
small primes is written `K` and the state entry $`u`$ is written `p`.
The cutoff $`\infty`$ is encoded by 100001 in the finite prime list.

The coefficients $`X,Y,W_i`$ of [weights.md](weights.md#3-nine-rational-tables)
are rounded up to multiples of $`10^{-10}`$. For the iteration take
$`U_0=10^{16}`$ and store bounds in units of $`1/U_0`$, rounding
up, except that the lower bound $`\lambda_-`$ is rounded down.
In the root calculation let $`b`$ be five times the stored lower
bound on $`\lambda`$, $`a=l-6`$, and $`c'`$ the stored right side
after division by $`l-1`$ rounded up. Take

```math
D^*=\left\lceil
  \frac{\lfloor\sqrt{b^2+4ac'U_0}\rfloor+1-b}{2a}
\right\rceil.
```

This is an upper bound on $`U_0d`$. The checker also tests the
quadratic inequality directly. For the residual in (6), the
list `ends` uses the positive parts at the grid endpoints
in units of $`1/(120U_0)`$. Thus the divisor $`60(2U_0-\lceil U_0\lambda_+\rceil)`$ used in `loss` accounts for both 120
and $`1-\lambda_+/2`$. The final division by $`10^{10}`$
combines all three charges in the same units. These upward
bounds suffice for (1).
