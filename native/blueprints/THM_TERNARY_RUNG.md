# THM_TERNARY_RUNG

[THM_TERNARY_RUNG](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_TERNARY_RUNG].** Let $`p\ge61`$ be prime, $`V`$ a set of $`p-1`$ positive integers, with exactly one multiple $`M`$ of $`p`$. Suppose no proper $`p`$-coloring of the integers at distances $`V`$ omits a residue among its unit increments. Put

```math
V_d=\{v\in\pm V:v\equiv d\bmod p\},\quad d\ne0.
```

All $`V_d`$ are nonempty, and some $`d`$ satisfies $`|V_d|=1`$, $`|V_{2d}|\le2`$. For **each** such $`d`$, replacing it by its negative if necessary, we have

```math
V_d=\{v\},\qquad V_{2d}=\{2v+2M,2v+3M\}.
```

For $`m=M/(v,M)`$ and $`r=v/(v,M)`$, both are odd and $`3\nmid r(r+m)`$.

**Step 2 [uses 1].** If $`V_d`$ is empty, $`s+d(\lfloor s/M\rfloor\bmod2)`$ works modulo $`p`$, since $`M`$ toggles the bit. Otherwise on nonzero residues modulo sign the sizes sum to $`p-2`$, one short of twice the number of classes. Thus more sizes equal one than exceed two. Doubling permutes these classes. Choose any $`d`$ as in Step 1 and list $`V_{2d}=\{w_1,w_2\}`$, repeating if needed. Put

```math
a_i=w_i-2v,\qquad i=1,2.
```

All $`a_i,M`$ are divisible by $`p`$. A coloring $`s+d f(s)`$ modulo $`p`$ works if $`f`$ takes values in $`\{0,1,2\}`$ and

```math
f(s+M)\ne f(s),\qquad f(s+v)-f(s)\ne-1,\qquad
f(s+w_i)-f(s)\ne-2. \tag{1}
```

Indeed no other signed difference can collide. Unit increments take at most five values.

**Step 3 [uses 2].** Use rational times $`t`$ and phases

```math
z=\{Mt\},\quad \alpha_i=\{a_i t\},\quad\theta=\{vt\}.
```

With $`z,\alpha_i`$ fixed we can move $`\theta`$ on a grid of mesh $`1/p`$ by adding $`j/p`$ to time. Negating $`d`$ and all $`v,w_i`$ together negates both $`\alpha_i`$ modulo one and leaves $`z`$ unchanged.

Here are two sufficient tests when $`1/4\le z\le1/2`$.

* For $`z\ge1/3`$ partition $`[0,1)`$ into successive half-open intervals of lengths $`(1-z)/2,z,(1-z)/2`$ giving $`f(s)=0,1,2`$ respectively at $`\{st\}`$. This satisfies (1) if

```math
0\le\theta\le(1-z)/2,\qquad
2\theta+\alpha_i\in[-z,0]\pmod1. \tag{2}
```

Indeed the shift $`z`$ misses each interval itself. Forward shift by $`\theta`$ cannot go from one to zero or two to one. A backward shift by at most $`z`$ cannot go from two to zero.
* Set $`x=\min(z,\|\theta\|)`$, $`y=\max(z,\|\theta\|)`$, where $`\|\cdot\|`$ denotes distance to integers. Suppose

```math
2x+y\ge1,\qquad \|\theta+\alpha_i\|\ge x. \tag{3}
```

Put $`A=\{s:\{st\}<x\}`$. Use two on $`A`$, zero on $`A+v`$, one elsewhere. These two sets are disjoint, each misses its own $`M`$-translate, and $`A`$ misses its translates by $`w_i-v`$. The sets together with their translates by $`-M`$ cover since the four starting phases up to translation are $`0,x,y,x+y`$, with gaps at most $`x`$ as $`x\ge1/4`$. Thus ones cannot repeat at $`M`$ either, and the placement of zeros gives both remaining conditions.

**Step 4 [uses 3].** Choose $`t`$ uniformly on $`z=1/2`$, modulo one. We claim $`a_2-a_1`$ is an odd multiple of $`M`$. If $`M\mid a_1`$, $`\alpha_1`$ is identically zero or $`1/2`$. If $`M\nmid a_2`$, choose $`\alpha_2`$ within $`1/4`$ of $`\alpha_1`$ since its range is a coset of order at least two. This works also if both phases are constant and equal. If $`\alpha_1=0`$, negate as necessary and take $`\theta\in[1/4,3/8]`$ for (3). If $`\alpha_1=1/2`$, use (2) since the eligible $`\theta`$ interval has length at least $`1/8`$. Thus the only remaining case with either $`M\mid a_i`$ has the claimed odd difference.

**Step 5 [uses 4].** Assume neither $`a_i`$ divisible by $`M`$. Put

```math
X=\sin(2\pi\alpha_1)\sin(2\pi\alpha_2).
```

We have $`X<1/8`$ everywhere. Otherwise, after negation and sorting, $`0<\alpha_1\le\alpha_2<1/2`$. Test (3) works for $`\theta\in[1/4,(1-\alpha_2)/2]`$ and (2) for $`\theta\in[1/4-\alpha_1/2,1/4]`$. Since neither interval contains a grid point, $`\alpha_1,1/2-\alpha_2<2/p`$, giving $`X\le (4\pi/p)^2<1/8`$.

Write $`c(u)=\mathbb E\cos(2\pi ut)`$, equal to $`(-1)^{u/M}`$ if $`M\mid u`$ and zero otherwise. Then

```math
4\mathbb EX^2=1-c(2a_1)-c(2a_2)
  +\tfrac12(c(2a_1+2a_2)+c(2a_1-2a_2))\ge1/2.
```

Indeed $`c(2a_i)\le0`$ and both last terms cannot equal $`-1`$, since then $`2a_i/M`$ are integers of opposite parity. As $`X\ge-1`$, averaging $`(1+X)(1/8-X)`$ gives $`\mathbb EX<0`$ (not all $`X=-1`$ unless the claim holds already).

Now $`2\mathbb EX=c(a_2-a_1)-c(a_2+a_1)`$. If the claim fails then $`a_1+a_2`$ is an even multiple of $`M`$, so $`\alpha_2=-\alpha_1`$ modulo one. If the range of $`\alpha_1`$ has order at least three choose $`\alpha_1`$ within $`1/6`$ of $`1/2`$. Then (2) has a $`\theta`$ interval of length at least $`1/12`$. If the order is two then $`\alpha_1=\pm1/4`$, giving the claimed odd difference. This proves Step 4.

**Step 6 [uses 4–5].** Sort $`a_1<a_2`$, with $`a_2-a_1=cM`$. Suppose $`c\ge3`$. Choose $`z=(c-1)/(2c)`$, so $`\alpha_1=\alpha_2=\alpha`$. If $`\|\alpha\|\ge1/8`$ the interval in (2) has length at least $`1/16`$, since twice its length is $`\min(z,1-z,\alpha,1-\alpha)`$. Otherwise negate if needed so $`0\le\alpha<1/8`$. For $`c=3`$ use (3) with $`\theta\in[1/3,1/2]`$. For $`c\ge5`$ use (3) with $`\theta\in[3/10,2/5]`$. Hence $`c=1`$.

**Step 7 [uses 6].** Write $`a_1/M=e/D`$ in lowest terms with $`D>0`$. Negating and reordering replaces $`e`$ by $`-D-e`$, so take $`e\ge-D/2`$. Put $`\rho=1/61`$. For $`1/4\le z\le1/3`$, represent $`\alpha_1`$ by $`-\gamma`$ modulo one. Condition (3) works on

```math
[1-2z,2z]\cap[z+\gamma,1-2z+\gamma]
```

for $`\theta`$. Indeed $`x=z`$ and $`\theta+\alpha_1,\theta+\alpha_2`$ lie between $`z`$ and $`1-z`$ modulo one. This intersection has length at least $`\rho`$ if

```math
(1+\rho)/4\le z\le(1-\rho)/3,\qquad
\rho\le\gamma\le z-\rho.
```

As $`Mt`$ varies by integers we may realize this latter condition exactly when

```math
[ez+D\rho,(e+D)z-D\rho]
\text{ contains an integer}. \tag{4}
```

For $`D\ge5`$ take $`z=2/7`$ by length. For $`D\le4,e<0`$ take the same $`z`$ and integer zero. For $`D\le4,e\ge0`$ the union in (4) as $`z`$ varies is the entire interval from the least left to the greatest right endpoint, by continuity. Its length exceeds one for $`e\ge16`$. The exact checks at $`e<16`$ leave only

```math
(D,e)=(1,0),(1,1),(1,2),(1,4),(1,5),(1,8),(2,1).
```

**Step 8 [uses 7].** For either sign choice write $`E=e`$ or $`E=-e-D`$, with signed $`v`$ accordingly. Impose $`\{(M/D)t\}=z/D`$. Then the equations

```math
(1+E/D)z\le j\le1+(E/D)z,\qquad
\theta=(j-(1+E/D)z)/2
```

for integer $`j`$ imply (2). For every remaining pair except $`(1,2)`$ use the following data in order. The last column gives $`j`$ for $`E=e`$. For the opposite sign take $`1-j`$.

```math
\begin{array}{c|c|c}
  (D,e)&z&j\\\hline
  (1,0),(1,1),(2,1)&[1/3,1/2]&1\\
  (1,4)&[1/3,2/5]&2\\
  (1,5)&[2/5,1/2]&3\\
  (1,8)&[3/8,4/9]&4
\end{array}
```

Let $`g=(v,M/D)`$, $`b=M/(Dg)`$, $`r'=v/g`$. Such $`t`$ exists whenever $`b\theta-r'z/D`$ is integral by coprimality. On the two sign choices this expression has slopes with sum $`-b/2`$. Thus one absolute slope is at least $`b/4\ge p/4`$ as $`p\nmid v`$. Every interval in the table has length at least $`1/15`$, so one choice attains an integer. This leaves only $`(1,2)`$.

**Step 9 [uses 8].** Work on each coset modulo $`(M,v)`$ separately for (1), so the distances become $`m,r,2r+2m,2r+3m`$. If $`r`$ is even, use parity. If $`m`$ is even, write an integer as $`ir+jm`$. On even $`i`$ set

```math
F(i,j)=(j+r\lfloor i/m\rfloor)\bmod2,
```

and on odd $`i`$ set $`F(i,j)=2-F(i+1,j)`$. These descend to a well-defined function since adding $`(m,-r)`$ preserves them. The $`m`$ shift changes the value. The $`r`$ shift either does not decrease it or takes two to zero. The remaining shifts preserve $`i`$ parity, precluding two to zero.

Finally if $`3\mid r`$ or $`3\mid r+m`$, choose a third-integer time in the divided system with $`z=1/3`$. If $`3\mid r`$, use (2) with $`\theta=0`$. If $`3\mid r+m`$, reverse all signs except $`m`$, giving $`\theta=1/3`$ and $`\alpha_i`$ equal to $`0,1/3`$ in some order. Use (2) again. This proves Step 1.


**Step 10 [checks].** verify_ternary_rung validates 987 arc and 1,132 set patterns on cyclic groups through order 18. Of 33,078 half-phase pairs at $`M\le36`$, exactly 666 lack an interval of width $`1/61`$ in the tests of Steps 4–5, all with odd difference in units of $`M`$. It checks all 42 reduced pairs in Step 7 and every endpoint in Step 8, then 3,036 instances of the even-$`m`$ formula in Step 9.
