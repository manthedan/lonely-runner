# Averaging over the denominators

[Main theorem](README.md) · [Applications](application.md)

## 1. The two approximations

We prove [Theorem 1](README.md#2-result). Keep a single list $`V=V_i`$ and abbreviate $`M=M_i`$, $`L'=L_i`$, $`A'=A_i`$. Take a fixed subpower $`C\ge1`$ large enough to put (2) in the form $`\max(I|a d t-r|,J|b d t-s|)\le C/A`$. Let $`\mathcal B`$ consist of the $`u\bmod 1`$ satisfying

```math
I|a u-r|,\ J|b u-s|\le C/A,\qquad br-as\ne0
```

for some integers $`r,s`$. Thus $`dt\bmod1\in\mathcal B`$ for $`t\in E_d`$.

Let $`U_1=\lfloor A I/(100C)\rfloor`$, $`U_2=\lfloor A J/(100C)\rfloor`$. For some $`u\in\mathcal B`$ we have the approximations, by (1). Any solution $`a x+b y=0`$ with $`|x|\le 2U_1`$, $`|y|\le2U_2`$ satisfies $`r x+s y=0`$ by rounding at $`u`$, so $`x=y=0`$. Hence the map onto

```math
\{a x+b y: |x|\le U_1,\ |y|\le U_2\}
```

with integer coordinates is injective. Each exponential $`e^{2\pi i(a x+b y)u}`$ has real part at least $`1/2`$ throughout $`\mathcal B`$. Parseval on their sum gives

```math
|\mathcal B|\lesssim\frac1{N A^2}. \tag{5}
```

For any positive integer $`w`$ and $`B>0`$, let $`\mathcal B(w,B)`$ be the subset of $`\mathcal B`$ with $`\|w u\|\le1/B`$. Define

```math
T(w,B)=\#\{(x,y,z)\in\mathbb Z^3:
ax+by+wz=0,\quad |x|\le U_1,\ |y|\le U_2,\ |z|\le B/100\}.
```

Using the squared absolute value of the sum of exponentials on this three-coordinate box gives

```math
|\mathcal B(w,B)|
  \lesssim\frac{T(w,B)}{N A^2\max(1,B)}. \tag{6}
```

Indeed all terms have real part at least $`1/2`$ on this set. For the integral use the box of half the indicated half-lengths, rounded down. It still has $`\gtrsim N A^2\max(1,B)`$ elements, and each difference giving frequency zero is counted at most the number of elements.

## 2. Uniformity in the speed

At $`u=d t\bmod1`$ write $`t=(u+j)/d`$, $`0\le j<d`$. Each hit on $`v`$ satisfies

```math
|v u-m|\le d/M,\qquad m=d n-j v.
```

With $`g=(d,v)`$ we have $`g\mid m`$. Each such $`m`$ permits at most $`g`$ choices of $`j`$, and then determines $`n`$. Even before any other restrictions this gives $`O(g+d/M)`$ hits over the $`d`$ lifts at $`u`$. A necessary condition is $`u\in \mathcal B(v/g,Mg/d)`$ on the events under consideration.

Normalize the total hit count, summed with integration over $`E_d`$, by **multiplying** by $`N A^2`$. The required lower bound is

```math
\gtrsim L N/L' \tag{7}
```

by (1). We will use $`E_d`$ only for this lower bound and (2).

First discard all speeds above a sufficiently large fixed power of $`N`$. Indeed for each such $`v`$, uniformly for $`d\lesssim L`$, we have

```math
v/g>|a|U_1+|b|U_2,
```

so $`T(v/g,Mg/d)=1`$ by §1. The contribution per $`d`$ and $`v`$ after normalization is therefore, by (6),

```math
\lesssim \frac{g+d/M}{d\max(1,Mg/d)}
  \lesssim 1/M.
```

This uses the integration weight $`1/d`$ per lift. Summing costs $`\lesssim L N/M`$, negligible in (7) since $`A'`$ grows by a power.

On the remaining polynomially bounded $`v`$ we have

```math
\sum_{d\lesssim L} \frac{(d,v)}{d}
  \le \sum_{e\mid v}\sum_{\substack{d\lesssim L\\ e\mid d}}
  \frac e d\lesssim1. \tag{8}
```

By (5), the previous lift bound $`O(g+d/M)`$ gives a total $`\lesssim N(1+L/M)`$. Thus $`L\lesssim L'`$ by (7).

## 3. The extra approximation

Let $`L_+\asymp_*L`$ bound all $`d`$ in use, and put $`B=M/L_+`$. This grows by a fixed power since $`L\lesssim L'`$. For a fixed label $`v`$ we can now impose $`\|v u\|\le1/B`$ for all the hits considered. By (8), $`d/M<1`$ and (6), its contribution is

```math
\lesssim\min(1,T(v,B)/B)
\,1_{\mathcal B(v,B)\ne\varnothing}. \tag{9}
```

When the set in (9) is nonempty, choose one such $`u`$ and write $`\|v u\|=|v u-n'|`$. Every solution counted by $`T(v,B)`$ also satisfies

```math
r x+s y+n' z=0
```

by rounding at this $`u`$. Thus they lie on a single line by $`br-as\ne0`$. Every nonzero one has $`z\ne0`$ by §1 and $`(x,y)\ne(0,0)`$ by $`v>0`$.

If $`T(v,B)\ge Q\ge2`$ the primitive vector on that line gives

```math
|x|\lesssim A I/Q,\quad |y|\lesssim A J/Q,\quad
0<|z|\lesssim B/Q. \tag{10}
```

Indeed all the solutions are integral multiples of this vector. For $`Q\ge A`$, the number of possible $`v`$ is

```math
\lesssim (A/Q)^2 I J+(A/Q)(I+J)
  \lesssim N A/Q.
```

For each nonzero pair $`(x,y)`$ from (10), $`v`$ divides the nonzero integer $`a x+b y`$ of polynomial size, so there are only subpower many choices. Together with the list size for $`Q<A`$, summing dyadically gives

```math
\sum_{v:\,\mathcal B(v,B)\ne\varnothing} T(v,B)\lesssim N A.
```

By (7) and (9) this implies $`L N/L'\lesssim N A/B`$, that is, $`A'\lesssim A`$. This proves (3). If $`L'/(A')^2\lesssim L/A^2`$, these two comparisons force $`L'\asymp_*L`$ and $`A'\asymp_*A`$ as claimed.

## 4. The labels

In the matched case $`B\asymp_*A`$, the normalized lower bound is $`\gtrsim N`$. After choosing a sufficiently small subpower multiple of $`A`$ as threshold, we can discard all labels with $`T(v,B)`$ below it. Indeed by (9) they then cost less than half the lower bound. The remaining labels with $`\mathcal B(v,B)\ne\varnothing`$ have, by (10), representations

```math
v=(a x+b y)/e,\qquad
|x|\lesssim I,\quad |y|\lesssim J,\quad 1\le e\lesssim1. \tag{11}
```

They number $`\gtrsim N`$ since each contributes $`\lesssim1`$ in (9). We may fix one representation per label.

We detail the optional center conditions, using the same removal with arbitrarily small relative loss in (7). With $`r,s`$ now chosen at $`dt`$ for any original time under consideration, a hit on a label (11) satisfies

```math
e d n=r x+s y. \tag{12}
```

Indeed $`|e d n-e v d t|\le e d/M\lesssim1/A`$ and the remaining error is also $`\lesssim1/A`$. All hits with $`y=0`$ have center $`r/(d a)`$. Thus when the hit lower bound survives a largest center deletion, (7) still holds for the hits outside this last center, before discarding labels. The retained contribution must have $`y\ne0`$.

If instead we use hits at one selected center, then all remaining pairs $`(x,y)`$ at that center are proportional by (12) and $`br-as\ne0`$. With $`y\ne0`$ there are $`\lesssim J`$ such hits, since fixing $`y,e`$ determines $`x,v`$ and then $`n`$. When $`J`$ is smaller than $`N/L`$ by a power, this term is negligible, so the retained contribution on $`y=0`$ alone is still $`\gtrsim N`$. This implies $`I\gtrsim N`$ and $`J\lesssim1`$ by (11).

Fix $`e`$ for each list by pigeonholing, and take $`D`$ their product. This proves (4). To pass to an integral progression take the lattice

```math
D\mid a x+b y
```

in $`\mathbb Z^2`$. As in [Cluster Planes, Common §4](../cluster-planes/common.md#4-integer-steps-and-the-transverse-part) it has an integral basis $`(c,0),(f,g)`$ with $`1\le c,g\le D`$ and $`0\le f<c`$. Then $`x=c i+f j`$, $`y=g j`$ give $`|i|\lesssim I`$, $`|j|\lesssim J`$ for all required labels, including the entire original progression by scaling its coordinates by $`D`$. The steps $`a'=ac/D`$, $`b'=(a f+b g)/D`$ satisfy the required bounds, since $`J\le I`$. Choose positive integer lengths $`I',J'`$ containing all these pairs with $`I'\asymp_*I`$, $`J'\asymp_*J`$. There is a factor $`R\asymp_*A`$ with

```math
R(c I'+f J')\le U_1,\qquad Rg J'\le U_2.
```

Consequently §1 proves injectivity on this dilation, which also forces both steps nonzero. This finishes the theorem.
