# THM_FOUR_STRANDS

[THM_FOUR_STRANDS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_FOUR_STRANDS].** Fix a prime $`p\ge5`$. Let $`F,H\subset\mathbb F_p`$ with $`H=-H`$, $`0\in H`$, and

```math
|F|\le a,\qquad |H|\le2E-1,\qquad
0\le a\le(p-1)/2,\quad 1\le E\le(p-1)/2,\qquad a+E\le\lceil3(p-1)/4\rceil.
```

We seek four points in cyclic order indexed by $`i\bmod4`$ at positions $`x_i\in\mathbb F_p`$, avoiding $`F`$ on each forward difference and $`H`$ on both opposite differences. This is possible **except** when

```math
p=4n+3,\quad a=2n+1,\quad E=n+1,\quad F=H=u[-n,n],\quad u\in\mathbb F_p^\times.
\tag{1}
```

Here and below intervals of residues include both endpoints. Indeed in (1), after dividing by $`u`$, every circular gap would have size at least $`n+1`$.

**Step 2 [uses 1].** It suffices first to take equality in all three cardinality bounds, increasing $`a,E`$ and adding elements as needed (opposite pairs in $`H`$). Write $`h=2E-1`$, $`x_0=0,x_1=x,x_2=y,x_3=z`$, $`r_i=x_{i+1}-x_i`$, $`d_0=y,d_1=z-x`$. Let $`f,g`$ be the monic root polynomials of $`F,H`$. In case of failure the polynomial
$`U=\prod_i f(r_i)\prod_j g(d_j),\qquad P=\prod_i r_i^a\prod_j d_j^h`$
vanishes on the whole field grid, with $`P`$ its highest homogeneous part. Each homogeneous term within degree loss $`<p-1`$ of the top belongs to $`I=(x^p,y^p,z^p)`$. Indeed reduction by $`x^p=x`$ and likewise decreases degree by multiples of $`p-1`$, and the reduced polynomial vanishes identically by interpolation. The same test works with two variables below.

**Step 3 [coefficient rule].** Define $`J_{c,b,e}`$ as the constant term in $`X,Z`$ of

```math
(XZ)^{-c}(1-X)^{c+b}(1-Z)^{c+b}
(1-X/Z)^e(1-Z/X)^e
```

for nonnegative integral indices. Then

```math
J_{c,0,e}=\binom{2e}e,\qquad
b(b+e)J_{c,b,e}=(c+b)(c+b+e)J_{c,b-1,e}\quad(b\ge1).
```

For the first use total degree zero. For the second let $`J=J_{c,b-1,e}`$ and $`A,B`$ the same constant term with factors $`X,XZ`$ inserted, respectively. Apply $`X\partial_X`$ to that Laurent integrand multiplied by $`1-X`$ and then to it multiplied by $`(1-X)Z`$. The constant terms are zero. Averaging interchanged variables in the contributions with $`(X+Z)/(X-Z)`$ gives
$`(b+e)A=-cJ,\qquad bB=-(c+e)A .`$
Thus $`J_{c,b,e}=J-2A+B`$ gives the rule. In particular $`J_{c,b,e}\ne0\bmod p`$ when $`c+b+e,2e<p`$.

**Step 4 [uses 2–3].** If $`p=4n+1`$, replace $`g`$ by $`t g(t)`$ before applying Step 2, so the opposite exponents are $`2E`$. Total degree is $`3(p-1)`$. In the top term the coefficient of $`(xyz)^{p-1}`$ equals, up to sign, $`J_{n,a-n,E}`$, by putting $`y=1`$ and extracting $`x^{p-1}z^{p-1}`$. Here $`a\ge n`$. This contradicts Step 2.

Suppose now $`p=4n+3`$. Write $`\Lambda`$ for this same coefficient functional on degree $`3(p-1)`$, the degree of $`P`$. It is unchanged by invertible linear substitutions over $`\mathbb F_p`$: modulo $`I`$ this is immediate on elementary additions, coordinate scalings and swaps. We have

```math
\Lambda(P\,d_0/d_1)=\pm J_{n+1,a-n-1,E-1}\ne0.
\tag{2}
```

Indeed $`a+E=3n+2,\ a\ge n+1`$.

**Step 5 [uses 2,4].** We claim $`F=-F`$. If $`j`$ is the first odd degree loss with nonzero coefficient in $`f`$, then since $`g`$ is odd, Step 2 gives

```math
\sum_i P/r_i^j\in I. \tag{3}
```

We reduce to $`j=1`$. For $`b=2,3`$ put $`D_b=\sum_{l=1}^3 x_l^b\partial_{x_l}`$. Each preserves $`I`$. The polynomial operator $`T_b=D_b-(D_bP)/P`$ does also because each difference $`L=x_l-x_{l'}`$ divides $`D_b L`$. On $`P`$ times a rational function it differentiates just that function. With $`v=x_l+x_{l'}, w=x_lx_{l'}`$,
$`D_2^2(L^{-j})=j((j-1)v^2+2w)L^{-j},\qquad D_3(L^{-j})=-j(v^2-w)L^{-j}.`$
Thus applying $`3T_2^2+(4j-2)T_3`$ in (3) reduces $`j`$ by two with factor $`-j(j+1)\ne0`$.

**Step 6 [uses 5].** Write $`A=\Lambda(r_1P/r_0)`$. The vector of $`\Lambda(r_lP/r_0)`$ over $`l=0,1,2,3`$ equals $`(0,A,-2A,A)`$. Indeed $`\Lambda(P)=0`$, $`\sum r_l=0`$, and the reflection $`(01)(23)`$ preserves $`P`$ and exchanges $`r_1,r_3`$ up to sign while negating $`r_0`$. Reanchor by subtracting the new first position after each permutation. Cyclic rotation negates $`P`$ because $`h`$ is odd. Consequently multiplying (3) at $`j=1`$ by $`r_0`$ and applying $`\Lambda`$ gives $`-4A=0`$. But $`\partial_x P\in I`$, and
$`0=\Lambda(y\partial_x P)=2a A-h\Lambda(Pd_0/d_1)`$
contradicts (2). This proves the symmetry.

**Step 7 [uses 6].** In two variables
$`f(x)f(x+y)f(x-y)g(y)`$
must vanish at all inputs by taking positions $`0,x,y,x+y`$. Its top is $`x^a(x^2-y^2)^a y^h`$. If $`E\ge n+2`$, taking $`n+1`$ copies of $`x^2`$ from the middle power gives both exponents at most $`p-1`$ and a nonzero coefficient. This is impossible by Step 2. Hence $`E=n+1,\ a=h=m=2n+1`$.

**Step 8 [uses 7].** Put

```math
L=x^m y^m(x^2-y^2)^m,\quad A_i=(-1)^i\binom mi,\quad
D_j=L(x^{-2j}-y^{-2j}),\quad 1\le j\le n.
```

Then $`D_j\notin(x^p,y^p)`$. Indeed the coefficients of $`y^{m-2j+2i}`$ with both exponents $`<p`$ are $`A_{i-j}-A_i`$ for $`n+1\le i\le n+j`$. At $`j=1`$ use $`A_n=-A_{n+1}`$. For $`j\ge2`$ equality at consecutive indices is impossible by the distinct ratios $`A_{i+1}/A_i=(2i+1)/(2i+2)`$ in the field. Add Step 7's polynomial to the version with $`x,y`$ interchanged. If $`f`$ and $`g`$ first differ at degree loss $`2j`$, the top of the sum is a nonzero multiple of $`D_j`$, contradicting Step 2. Thus $`f=g`$.


**Step 9 [uses 8].** In (1) with $`u=1`$ the polynomial
$`f_1(t)=t\prod_{i=1}^n(t^2-i^2)`$
works for both masks. Its coefficient at degree loss two equals $`-n(n+1)(2n+1)/6\ne0`$. Choose $`d`$ in the algebraic closure so that $`f_d(t)=t\prod_{i=1}^n(t^2-d^2i^2)`$ agrees with $`f`$ at this loss, allowing $`d=0`$. The homogeneous components of Step 7's polynomial for $`f_d,g_d=f_d`$ at losses $`<p-1`$ still vanish modulo $`(x^p,y^p)`$, by scaling each component for $`d=1`$ by $`d`$ to the power of the loss. If $`f`$ first differs from $`f_d`$ at loss $`2j`$, $`2\le j\le n`$, subtraction then gives

```math
L\big(x^{-2j}+y^{-2j}+(x+y)^{-2j}+(x-y)^{-2j}\big)\in(x^p,y^p). \tag{4}
```

For $`j=2,3`$ make the substitution $`(x,y)\mapsto(x+y,x-y)`$. This scales $`L`$ by $`4^m`$ and exchanges the two pairs of terms with factor $`4^{-j}`$ on one pair. Since $`4^j\ne1\bmod p`$ by $`p\ge4j+3`$, the axes pair alone vanishes. The consecutive ratio test of Step 8 with $`A_{i-j}+A_i`$ forbids that.

**Step 10 [uses 9].** For $`j\ge4`$ put $`b=2j`$ and $`u_r=[t^r](1-t)^{m-b}(1+t)^m`$. At $`y^{m+2k}`$, $`n+1-j\le k\le n`$, the exponents are both $`<p`$, so (4) gives
$`A_k+A_{k+j}+2u_{2k}=0 .`$
By differentiation $`(r+1)u_{r+1}=bu_r+(r+b)u_{r-1}`$ since $`2m=p-1`$. Eliminating odd terms gives, at $`r=2k`$ for interior $`k`$,
$`(r+1)(r+2)u_{r+2}-[b^2+r(r+b)+(r+1)(r+b+1)]u_r+(r+b)(r+b-1)u_{r-2}=0.`$
Substituting $`A_k`$ and $`A_{k+j}`$ as sequences in place of $`u_{2k}`$ gives respectively $`A_k b(b+1)/(r-1)`$ and $`-A_{k+j} b(b+1)/(r+b+2)`$ by the adjacent ratios. Hence $`A_{k+j}/A_k=(r+b+2)/(r-1)`$. Compare two consecutive interior indices using the same ratios. This yields $`(r+b+4)(r-1)=(r+b+1)(r+2)`$, impossible since $`3(b+2)\ne0`$. All denominators here are units since $`2\le r`$ and $`r+b+2\le4n`$ on the interior.

**Step 11 [uses 9–10].** Thus $`f=f_d`$. Since its roots are distinct and lie in $`\mathbb F_p`$, $`d\in\mathbb F_p^\times`$. If an initial mask was enlarged in Step 2, vary one added element of $`F`$ or one added opposite pair of $`H`$, keeping the other mask unchanged. This is possible since $`a\le(p-1)/2`$ and $`h\le p-2`$. All enlargements would have to give $`F=H`$ by Step 8, a contradiction. This proves the exception list exactly.


**Step 12 [uses 1–11, THM_PAIRED_RESIDUES, THM_W13A_PALETTE].** Let $`V`$ contain $`p-1`$ distinct positive integers, none divisible by $`4p`$. A proper $`p`$-coloring of $`\mathbb Z`$ at distances $`V`$ can omit a unit increment, as in OPEN_W14C_UNIVERSAL_RUNG, unless (1) holds and $`3p\mid v`$ for some $`v\in V`$. Here let $`a,E,N`$ count odd speeds, speeds $`2\bmod4`$, and multiples of four. Use the residues

```math
F=\{v\bmod p:v\in\pm V,\ v\equiv1\bmod4\},\quad
H=\{v\bmod p:v\in\pm V,\ v\equiv2\bmod4\}.
```

Assuming failure, the paired test forces a $`2p`$ multiple, hence $`0\in H`$ and $`|H|\le2E-1`$. The palette tests at $`2,4`$ give $`a\le(p-1)/2`$, $`N\ge\lfloor p/4\rfloor`$, hence $`a+E\le\lceil3(p-1)/4\rceil`$.

**Step 13 [uses 12].** Also $`E\le t=(p-1)/2`$. Otherwise give the classes $`0,1\bmod4`$ the palette $`[0,t-1]`$ and $`2,3\bmod4`$ the palette $`[t,2t-1]`$. Greedily color left to right on finite intervals. Every $`2\bmod4`$ speed goes across palettes so at most $`t-1`$ colors are ruled out by earlier speed neighbors.
* If a positive speed is $`1\bmod4`$, forbid unit increment $`t`$. This costs nothing within a palette. At each palette change that speed crosses palettes too, saving one more color.
* If a positive speed is $`3\bmod4`$, one may instead forbid unit increment zero. This speed crosses at each unit step staying within one palette.
* If all speeds are even, greedily color the even integers then give each odd integer its predecessor's color permuted by a fixed derangement of each palette. The two paths are proper separately, and consecutive colors always differ.
Pass to all integers by compactness.

**Step 14 [uses 12–13].** A successful choice in Step 1 gives color $`s-x_{s\bmod4}\bmod p`$ at integer $`s`$. This is proper since the masks handle all interclass edges and $`4p`$ divides no speed. There are at most four unit increments. Thus (1) is necessary. It forces an odd and an even multiple of $`p`$. If no $`3p`$ multiple occurs, these contribute just one value to
$`F'=\{v\bmod p:v\in\pm V,\ v\equiv1\bmod3\}.`$
The palette test at $`3`$ forces at least $`\lfloor p/3\rfloor`$ speeds divisible by three, so $`|F'|\le p-2-\lfloor p/3\rfloor`$. For the monic root polynomial $`f'`$ of $`F'`$ of degree $`b`$, the top term of $`f'(x)f'(y)f'(-x-y)`$ has a nonzero coefficient at exponents $`b+\lfloor b/2\rfloor,b+\lceil b/2\rceil`$, both $`<p`$. Step 2 gives three allowed consecutive differences summing to zero. Using them modulo three as above solves the problem, a contradiction.

**Step 15 [uses 1,12].** There is a genuine obstruction to fixing period $`4p`$ in (1). At each such prime take one positive representative from each opposite pair of nonzero residues modulo $`4p`$ projecting into $`[-n,n]\bmod p`$, including the singleton $`2p`$, avoiding the integer $`1`$. There are $`4(2n+1)-1`$ signed residues and hence exactly $`p-1`$ speeds. They give (1), and each independent set in the period projects injectively to a subset of the $`p`$-cycle with gaps at least $`n+1`$. Thus each color can cover at most three of the $`4p`$ vertices, impossible. This leaves unrestricted periods open.

**Step 16 [checks].** verify_four_strands checks the top coefficients in all 662 saturated parameter pairs over primes through 157, including 329 odd-loss tests, and tests the symmetric and equal-mask coefficient obstructions at all 311 and 293 respective indices. The 18 obstructions of Step 15 are checked directly. Over $`p=5,7,11`$ exhaustive enumeration of all 23,535 eligible pairs of masks leaves just eight failures, exactly (1).
