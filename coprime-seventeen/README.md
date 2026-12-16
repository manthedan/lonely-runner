# Coprime sums at density six seventeenths

**AI-assisted preprint for independent review, 16 December 2026.**
We address [Eberhard and Mellon, Problem 1.2 and Remark 5.5](https://arxiv.org/pdf/2410.06999#page=13)
when the least prime factor congruent to two modulo three is
seventeen. The argument allows arbitrarily many other prime
factors and arbitrary exponents. A finite certificate forms
part of the proof. There is no formal verification.

The [application to alternating groups](alternating.md) determines the normal
covering number at sufficiently large multiples of seventeen prime to 330.
Its [second part](graphs.md) gives sharp costs for changes to minimum covers.

## 1. The theorem

Write $`\mu`$ for uniform probability on $`G=\mathbf Z/n\mathbf Z`$.
An additive triple $`a,b,a+b`$ is **primitive** if
$`\gcd(a,b,n)=1`$. Equal entries are allowed. Put $`T=6/17`$.

**Theorem.** Suppose $`\gcd(n,330)=1`$ and $`A\subseteq G`$ contains
no primitive triple. Then $`\mu(A)\le T`$. Equality holds precisely
when $`17\mid n`$ and $`A`$ is the inverse image modulo seventeen
of a nonzero dilate of $`\{6,7,8,9,10,11\}`$.
If $`\mu(A)=T-\epsilon`$ with $`0\le\epsilon\le1/20000000`$, then
$`17\mid n`$ and one such inverse image $`F`$ satisfies

```math
\mu(A\triangle F)\le14\epsilon.
```

These inverse images are ordinary sum-free. Thus when $`17\mid n`$
the coprime-sum-free and ordinary maxima coincide. The bound
need not be sharp for orders without seventeen. See also the
cases of [five](../coprime-six/) and [eleven](../coprime-eleven/).

The proof extends the [four-elevenths argument](../coprime-eleven/).
It combines two different thresholds in a rounding of the
averaged set. This gives room for a weaker estimate on the
residues completing two points to a primitive triple. A second
change is that we remove prime tests while deleting some points.
Enough points remain to force an ordinary sum-free pattern,
which in turn controls every deleted point.

## 2. Seven primes

Put $`P=(7,13,17,19,23,29,31)`$. Let $`D`$ be cyclic with precisely
these seven distinct prime factors in its order. Suppose
$`X\subseteq W\subseteq D`$ and no primitive triple in $`W`$ has any
position in $`X`$. Let $`U(X)`$ consist of the labels that **do not**
complete two points of $`X`$ to a primitive triple in any of the
three positions. Thus $`W\subseteq U(X)`$. Let $`x,w,u`$ denote
the densities of $`X,W,U(X)`$, put $`b=(2x+w)/3`$ and write
$`v_+=\max(v,0)`$.

**Seven-prime lemma.** We have

```math
u\le T+27(T-b)+\frac{19}{100}(w-T)_+. \tag{S}
```

If $`x>3505/10000`$, the set $`U(X)`$ is contained in an inverse
image $`F`$ of a nonzero dilate of $`\{6,7,8,9,10,11\}`$ modulo
seventeen.

The proof occupies [§§5–7](bounds.md), [§8](split.md) and
[§§9–10](lattice.md). We record three consequences. As
$`u\ge w\ge b`$, we cannot have $`b>T`$. Write $`\delta=T-b`$.
Then (S) and $`w\le u`$ give

```math
\delta\ge0,\qquad (u-T)_+\le\frac{100}3\delta,
  \qquad x\ge T-\frac{109}6\delta. \tag{1}
```

The last bound uses $`2x=3b-w`$.

## 3. Using two rounding times

Adjoin to $`n`$ one copy of every missing prime of $`P`$ and take the
inverse image of $`A`$. Density is preserved and any primitive
triple in the inverse image would project to one in $`A`$.
The enlarged group is $`D\times H`$, with $`D`$ containing the full
prime powers of $`P`$. Every prime of $`|H|`$ is at least thirty-seven.

For each $`i\in D`$ let $`f_i`$ be the fiber density of the enlarged
set. Put

```math
z_i=L_{37}(f_i),\qquad
L_Q(v)=\min\left(Qv-1,\frac{Qv-1}{Q-1}\right).
```

Every primitive triple $`i,j,k=i+j`$ in $`D`$ satisfies

```math
z_i+z_j+z_k\le1. \tag{2}
```

Indeed on the full group $`L_{37}`$ sends the indicator to values
$`1,-1`$, giving the corresponding inequality. Average away one
prime power of $`H`$ at a time. With the other labels fixed to a
primitive triple, the test at the prime $`p`$ being removed passes
at all first-digit solutions except the pair $`(0,0)`$. For passing
digits every compatible choice of higher digits is allowed.
Average from highest to lowest digit by the
[rank lemma, §1](../coprime-thirds/rank.md) with $`Q=37\le p`$.
A carry from lower digits merely translates the output row.
Only the lowest digit has an exception, the pair $`(0,0)`$.
This proves (2), including for repeated labels.

Put $`h_i=(z_i)_+`$ and $`s_i=1+\min(0,z_i)`$, so $`37f_i=36h_i+s_i`$.
For $`0\le t\le1`$ define

```math
X_t=\{i:h_i>1-2t/3\},\qquad W_t=\{i:h_i>t/3\}.
```

Then $`X_t\subseteq W_t`$. A primitive triple in $`W_t`$ meeting
$`X_t`$ would violate (2). Denote the quantities of §2 by
$`x_t,w_t,u_t,b_t,\delta_t`$ and let $`r_t=(u_t-T)_+`$.
We have

```math
\mathbb E h=\int_0^1 b_t\,dt,\qquad
\mathbb E s\le\frac43\int_0^{3/4}u_t\,dt. \tag{3}
```

For the equality, the times spent in $`W_t,X_t`$ by a point of
value $`h\le1/3`$ are $`3h,0`$. For $`h>1/3`$ they are $`1,(3h-1)/2`$.
For the inequality, $`i\notin U(X_t)`$ implies
$`z_i<-1+4t/3`$ by (2). Thus $`i\in U(X_t)`$ at every $`t<3s_i/4`$.

There is also an inclusion between different times,

```math
W_t\subseteq U(X_{(3+t)/4}).
```

Indeed the threshold for that later set $`X`$ is $`1/2-t/6`$.
Two entries above this threshold and one above $`t/3`$ would
contradict (2). Applying (S) and then (1) gives

```math
\begin{aligned}
  \int_0^{3/4}(u_t-T)\,dt
  &\le 27\int_0^{3/4}\delta_t\,dt
    +\frac{19}{100}\int_0^{3/4}r_{(3+t)/4}\,dt\\
  &\le 27\int_0^{3/4}\delta_t\,dt
    +\frac{76}3\int_{3/4}^{15/16}\delta_t\,dt.
\end{aligned}
```

Since $`(4/3)(76/3)=36\cdot76/81`$, combining with (3) yields

```math
37(T-\mu(A))\ge36\frac5{81}
\int_{3/4}^1\delta_t\,dt. \tag{4}
```

In particular $`\mu(A)\le T`$.

## 4. Stability and equality

Suppose $`\epsilon=T-\mu(A)\le1/20000000`$. By (4) choose
$`3/4<t<19/25`$ with $`\delta_t\le1665\epsilon`$. By (1),

```math
x_t\ge T-\frac{109}6\,1665\epsilon
  >3505/10000.
```

Fix this time. The seven-prime lemma gives $`X_t\subseteq F`$
for an inverse image $`F\subseteq D`$ as in the theorem.

For each $`k\notin F`$ there are two of the six residues modulo
seventeen summing to $`k\bmod17`$, as one checks for the interval
$`[6,11]`$. In the full inverse images of this pair of residues,
the number of ordered primitive representations $`i+j=k`$ is at
least $`c|D|`$, where

```math
c=\frac1{17}\prod_{p\in P,\ p\ne17}(1-1/p).
```

Indeed $`i`$ varies freely off seventeen, and when $`p\mid k`$
we exclude the zero digit at $`p`$. Losing either entry to
$`F\setminus X_t`$ costs at most $`2(T-x_t)|D|`$ representations.
Hence more than $`\rho|D|`$ remain with both inputs in $`X_t`$, where

```math
\rho=c-2(T-3505/10000)>34/1000.
```

On $`X_t`$ put $`d_i=1-h_i`$. We have $`h_i>37/75`$ there. For any
of the indicated representations (2) gives

```math
1+z_k\le d_i+d_j,\qquad z_k<1/75.
```

If $`z_k\le0`$, then $`37f_k=1+z_k`$. Otherwise
$`37f_k=1+36z_k<37/25`$. In both cases

```math
37 f_k\le(37/25)(d_i+d_j).
```

Sum over $`k\notin F`$ and all these representations. Each input
in $`X_t`$ appears at most $`2T|D|`$ times counting both positions.
Since $`(37/25)\cdot2T/\rho<31`$, we get

```math
37\sum_{k\notin F} f_k\le31\sum_{i\in X_t}d_i
  \le\frac{31}{36}\,37\sum_{i\in F}(1-f_i).
```

The last step uses $`37(1-f_i)=36d_i`$ on $`X_t`$.

Thus the mass outside $`F`$ is at most $`31/36`$ of the missing
mass inside $`F`$. The latter minus the former equals $`\epsilon`$,
so their sum is at most $`67\epsilon/5\le14\epsilon`$. If seventeen
had to be adjoined, the pulled-back set would be independent
of the seventeen digit and its symmetric difference from $`F`$
would have density at least $`T`$, impossible. Thus seventeen
was already present, and projecting back preserves the distance
to this inverse image. This proves stability and equality.

## Verification

The mathematical inputs are the
[rank lemma](../coprime-thirds/rank.md) and
[Kneser's addition theorem](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf).
Keep [check.py](check.py) and [covers.dat](covers.dat) together and
run Python 3.10 or later with

    python3 -IB check.py

The checker uses standard-library exact arithmetic. It checks
the successive prime removals, the six-point sets modulo seventeen,
701 density intervals and two lattice covers with 5,134 positive
weights and 2,186 assignments of primes to groups. See the
[certificate description](lattice.md).

OpenAI Codex and collaborating AI agents developed this proof and its finite certificates under human direction. Independent checks are welcome.
