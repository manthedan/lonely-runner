# THM_PUNCTURED_PERIOD

[THM_PUNCTURED_PERIOD](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_PUNCTURED_PERIOD].** Let $`p=4n+3\ge7`$ be prime, $`u`$ a unit modulo $`p`$. On $`\mathbb Z/(4p)`$ take any symmetric forbidden difference set $`D`$ with $`0\notin D`$. Suppose all its differences outside $`4\mathbb Z`$ project into $`u[-n,n]\bmod p`$. Then there is a proper $`p`$-coloring omitting some unit increment if and only if $`D`$ does **not** contain

```math
C_u=\{d\ne0\bmod4p:d\bmod p\in u[-n,n]\}. \tag{1}
```

For necessity even an arbitrary independent set has at most three vertices if $`C_u\subseteq D`$, by [Four Strands](THM_FOUR_STRANDS.md) Step 15.

**Step 2 [uses 1, THM_FOUR_STRANDS].** Use masks $`F,H`$ there for differences $`1,2\bmod4`$. If $`2p\notin D`$, reduce to period $`2p`$ and pair residues $`2i,2i+s`$, $`i\bmod p`$, for an odd $`s`$ with projection outside $`u[-n,n]`$. Equal colors never occur at a forbidden difference and unit increments use at most two residues. Otherwise $`0\in H`$. If either mask is a proper subset of $`u[-n,n]`$, apply Four Strands with $`a=2n+1,E=n+1`$ and use its Step 14 coloring. Thus to prove sufficiency it remains to allow a missing projection $`ud`$ on $`4\mathbb Z`$, $`1\le d\le n`$.

**Step 3 [uses 2].** Identify vertices $`s`$ by column $`y=s/(ud)\bmod p`$ and row $`s\bmod4`$. Put $`B=(n+1)/d\bmod p`$, replacing it with $`-1-B`$ if necessary to have

```math
2\le B\le(p-3)/2.
```

Indeed $`n+1, n+1+d, 2n+2+d`$ are nonzero modulo $`p`$, and $`d<n+1`$, $`2d+n+1<p`$. For each color $`t\bmod p`$ assign it to

```math
t,\quad t+1,\quad t+B+1,\quad t-B \tag{2}
```

as column indices. Its first two placements use a single row. The last two use two other rows distinct from each other. This makes all color classes independent, since the tied pair uses the missing projection, and the other differences project, up to sign and multiplication by $`u`$, to $`n+1,n+1+d,2n+2+d\in[n+1,3n+2]`$. Every unit increment then lies in a translate of the difference set of the pattern (2), of size at most nine. For $`p=7`$ we verify the omission directly in Step 10.

**Step 4 [uses 3].** We show that (2) fills every column once per row. The argument works for any odd $`p\ge7`$ with $`2\le B\le(p-3)/2`$ and $`k=2B+1`$ invertible modulo $`p`$. Choose the tied row $`f(t)`$ from one of five templates indexed by $`c=0,1,2,3,7`$. At $`0\le t<p`$ use $`f(t)=(t+c1_{t>B})\bmod2`$ except as follows.
* For $`c=0,1,7`$ set $`f(0)=2,\ f(B)=3,\ f(B+1)=2`$. At $`c=7`$ set also $`f(1)=f(p-1)=3`$.
* For $`c=2,3`$ set $`f(0)=2,\ f(1)=f(B+1)=3`$.

Skip template 7 when $`B=2`$. The adjacent values are then different. At column $`y`$, remove $`f(y), f(y-1)`$ and denote the two remaining rows in increasing order by $`V_y[0],V_y[1]`$. Put a bit $`e_y`$ there. Use $`V_y[e_y]`$ for color $`y-B-1`$ and $`V_y[1-e_y]`$ for color $`y+B`$. The entire condition is that for every $`y`$

```math
V_{y-k}[1-e_{y-k}],\quad V_y[e_y],\quad f(y-B-1)
  \quad\text{are distinct}. \tag{3}
```

**Step 5 [uses 4].** This gives a two-state transition matrix at each $`y`$, with incoming bit $`e_{y-k}`$ and outgoing bit $`e_y`$. In the cyclic order of step $`k`$ the product must have positive trace. All matrices are the identity except possibly at

```math
S=\{-1,0,1,2,B,B+1,B+2\},\qquad Y=S\cup(S+k).
```

Indeed outside $`Y`$ both lists are $`[2,3]`$ and $`f(y-B-1)\in\{0,1\}`$. Evaluate the matrices just on $`Y`$, retaining each distinct position once.

**Step 6 [uses 5].** Let $`a\in[1,p-1]`$ represent $`k^{-1}`$. Write each candidate in $`Y`$ as $`y=iB+j`$ with $`(i,j)`$ in

```math
(0,[-1,2]),\quad (1,[0,2]),\quad (2,[0,3]),\quad (3,[1,3]).
```

Sort by $`2(ay\bmod p)`$, the least nonnegative residue modulo $`2p`$ of

```math
(2j-i)a+i+(i(1-a)\bmod 2)p. \tag{4}
```

To resolve the order, including coincidences, only the parity of $`a`$ and signs (allowing zero) of $`r a+s-zp`$ with $`|r|\le6,\ |s|\le3,\ z\in\mathbb Z`$ matter. This follows by taking differences in (4), since $`-2\le 2j-i\le4`$. Likewise (3) needs only the parity of $`B`$ and signs of $`rB+s-zp`$ with $`|r|\le3,\ |s|\le4`$. Indeed the arguments of $`f`$ have coefficient in $`[-2,3]`$ and constant in $`[-3,3]`$. Determine their reductions by these signs, then compare to $`0,1,p-1,B,B+1`$ and take parity using that $`p`$ is odd.

**Step 7 [uses 6].** Call the parameters regular if

```math
|rB-zp|>4\quad(1\le r\le3),\qquad
|ra-zp|>3\quad(1\le r\le6),\qquad z\in\mathbb Z.
```

On this range the two parities and the intervals of $`B/p,a/p`$ between successive fractions of denominators at most $`3,6`$ respectively suffice for Step 6. There are at most $`2\cdot 12\cdot4=96`$ signatures since $`B/p<1/2`$. All are realized by odd $`7\le p\le200`$ with $`k`$ invertible, by the check below.

**Step 8 [uses 6–7].** Every nonregular test with $`p>200`$ likewise reduces to this finite range. If $`rB-zp=s`$ with $`1\le r\le3, |s|\le4`$ then

```math
(r+2s)a-wp=r
```

for an integer $`w`$, by the inverse condition, so $`r+2s\ne0`$. If instead $`ra-zp=s`$ with $`1\le r\le6,|s|\le3`$, then $`s\ne0`$ and

```math
2sB-wp=r-s.
```

In each case write $`B=(b p+c)/d,\ a=(e p+f)/h`$ with the indicated signed denominators, so $`|dh|\le36`$ and $`(2c+d)f=dh`$. Also

```math
\frac{(2B+1)a-1}{p}
  =\frac{2be p+2bf+(2c+d)e}{dh}.
```

Take $`100<p'\le200`$ congruent to $`p\bmod 2|dh|`$ and use the same formulas. Both $`B',a'`$ are integers with preserved parities and $`(2B'+1)a'\equiv1\bmod p'`$. The signs in Step 6 are unchanged. Indeed clearing denominators leaves linear functions of $`p`$ with integral slopes and constant terms of absolute value at most $`51`$ by

```math
3|c|+4|d|\le51,\qquad 6|f|+3|h|\le51.
```

The range conditions for $`B',a'`$ are among these comparisons.

**Step 9 [uses 4–8].** The exact check verify_punctured_period visits all odd $`7\le p\le200`$ and all indicated $`B`$ with $`(2B+1,p)=1`$, taking one representative per regular signature. At each of 1,159 tests including all 96 signatures, at least one of the five products in Step 5 has a closed bit path. This proves the placement lemma. The finite computations use only sets of at most 14 positions and two-state Boolean transitions.

**Step 10 [uses 3,9].** At $`p=7`$ we have $`B=2`$. For $`b=(ud)^{-1}\in\{1,2,3\}`$ use the following periodic words indexed starting at zero. Use their reversals for $`-b`$.
~~~text
1 2142141431365605653056020423
2 2466330663310241115550245024
3 2534516006223443510016216453
~~~
The checker verifies that for every pair of distinct positions of equal color, either the difference is nonzero modulo four and its product with $`b`$ modulo seven lies outside $`\{0,\pm1\}`$, or the difference is divisible by four with that product in $`\{\pm1\}`$. It also checks omission of an increment. This finishes Step 1.

**Step 11 [uses 1, THM_FOUR_PERIODS].** Thus any failure of OPEN_W14C_UNIVERSAL_RUNG for a set $`V`$ of $`p-1`$ positive integers avoiding $`1`$ at prime $`p\ge5`$ without a speed divisible by $`4p`$ forces $`p=4n+3`$, a multiple of $`3p`$ among the speeds, and

```math
(\pm V\bmod 4p)=C_u
```

for some $`u`$. Indeed the masks must each be the full interval by Four Periods. Therefore Step 1 forces containment, and $`C_u`$ already uses all $`p-1`$ available opposite pairs including the singleton $`2p`$.
