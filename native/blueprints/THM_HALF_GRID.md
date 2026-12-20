# THM_HALF_GRID

[THM_HALF_GRID](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_HALF_DIGIT].** Let $`p`$ be an odd prime and $`v_i`$ be $`m\le 2p-2`$ integral plane rows nonzero mod $`p`$, of multiplicities at most $`p-1`$ in projective directions mod $`p`$. Give them arbitrary individual phases $`\theta_i\in\{0,1/2\}`$. There is $`X`$ modulo $`p^2`$ with

```math
\|v_i X/p^2+\theta_i\|\ge(p+1)/(2p^2)\quad\text{for all }i \tag{1}
```

if $`p\le13`$, or $`m`$ minus the number of represented directions is at most $`p-1`$. In particular two rows per direction suffice for every $`p`$.

After adjoining arbitrarily many further rows in $`p^2\mathbb Z^2`$ all taking odd values on a common integer column $`\xi`$, the same clearance **without phases** holds at denominator dividing $`2p^2`$. Indeed apply (1) with phases $`v_i\xi/2\bmod1`$ and take $`X/p^2+\xi/2`$.

**Step 2 [1, THM_WITT_JETS].** At $`p=3`$ use [Jets](THM_WITT_JETS.md) Step 11. Henceforth take $`p\ge5`$ and pad to exactly $`2p-2`$ rows with phase-zero rows, keeping the cap. Use missing directions first, so in the second case at least $`p-1`$ directions occur after padding.

Write $`X=x+p y`$ for digits on the plane. On $`z=v_i x`$ use the carries

```math
C_0(z)=\lfloor(z+(p-1)/2)/p\rfloor,\quad
C_{1/2}(z)=\lfloor z/p\rfloor+\tfrac12\,1_{p\nmid z}
  \quad\bmod p.
```

Each forbidden set on $`y`$ is the line $`v_i y+C_{\theta_i}(z)=0`$, except for $`\theta_i=1/2`$ and $`p\mid z`$ when the right side is instead $`\pm1/2`$. Indeed the half-shifted forbidden residues run from $`(p^2-p)/2`$ through $`(p^2+p)/2`$. Thus all extra low lines pass through zero.

**Step 3 [2, THM_WITT_JETS].** Suppose (1) fails. Write $`L_s=sY_1+Y_2,\ L_\infty=Y_1`$, $`v_i=u_iL_{s_i}\bmod p`$. Let $`\mu_s`$ be the multiplicities, $`F=\prod_s L_s^{\mu_s}`$ and $`Z_s=[F/L_s]`$ with zero for missing directions. Brackets reduce modulo $`(Y_1^p,Y_2^p)`$. We have $`[F]=0`$ by [Jets](THM_WITT_JETS.md) Steps 2–3 if some direction is missing, by taking $`x`$ nonzero in its kernel. With full support $`F`$ is divisible by $`Y_1^pY_2-Y_1Y_2^p`$.

Write $`Z_s=z_s(1,-s)`$ and $`Z_\infty=z_\infty(0,1)`$ in the two coordinates of Jets Step 4. Put

```math
S(x)=\sum_i u_i^{-1}C_{\theta_i}(v_ix) Z_{s_i}.
```

If at most one half-shifted row occurs at direction $`s`$, then for nonzero $`x`$ with $`L_s(x)=0`$ we have $`L_s S(x)=0`$. With no such row we have $`S(x)=0`$. These are again the next degrees of the high line product. Replacing the midpoint by either of the two actual intercepts changes $`S`$ only by a multiple of $`Z_s`$, killed by $`L_s`$.

**Step 4 [2].** Write $`Q(z)=(z-z^p)/p\bmod p`$. Then $`D_e=Q-C_e`$ is periodic modulo $`p`$ and odd, hence a polynomial of degree at most $`p-2`$. Its coefficient $`c_e`$ of degree $`p-2`$ equals $`1/24`$ for $`e=0`$ and $`-1/12`$ for $`e=1/2`$. Indeed

```math
D_0(z+1)-D_0(z)=(z+1/2)^{p-1}-1-\sum_{j=1}^{p-1}\frac1p\binom pj z^j
```

has coefficient $`1/4-1/3`$ in degree $`p-3`$. Also $`D_{1/2}-D_0`$ equals $`-1/2`$ on $`1,\ldots,(p-1)/2`$, with opposite values on the negatives. Its top coefficient is minus its first moment over the field, namely $`-1/8`$.

**Step 5 [3–4].** For any fixed integer lift of a nonzero column $`x`$, vary it as $`t x`$, $`t\in\mathbb F_p^\times`$. The coefficient of $`t^j`$ in $`S(t x)`$ for $`3\le j\le p-2`$ is

```math
-\sum_i [z^j]D_{\theta_i}(z)\ u_i^{j-1} L_{s_i}(x)^j Z_{s_i}. \tag{2}
```

Indeed $`Q(bt)=bQ(t)+Q(b)t^p`$, and the common $`Q(t)`$ term cancels by differentiating $`[F]=0`$. This polynomial of degree below $`p-1`$ does not depend on any higher digits of the row for these coefficients.

Set $`\gamma_r=z_r\sum_{i:s_i=r}c_{\theta_i}/u_i^2`$, reversing its sign at infinity. For each $`s`$ with at most one half-shifted row take $`x=(1,-s)`$ or $`(0,1)`$ at infinity. Multiplying (2) at $`j=p-2`$ by $`L_s`$ gives

```math
\gamma_s=\sum_r\gamma_r. \tag{3}
```

Indeed each other finite direction contributes the ratio $`(s-r)/(r-s)=-1`$ for finite $`s`$. A ratio involving infinity is $`+1`$.

**Step 6 [5].** On full support $`Z_s\ne0`$ exactly for singleton directions. A surviving full set of factors kills the class, whereas deleting a singleton gives a nonzero class by sending it to infinity and taking the middle coefficient of $`(z^p-z)G(z)`$, $`G`$ of degree $`p-3`$ with nonzero leading term, in the variable $`z=Y_2/Y_1`$. There are between four and $`p`$ singletons. Their $`\gamma_s`$ are nonzero, so (3) forces their count to equal one modulo $`p`$, impossible.

Otherwise send one missing direction to infinity by an invertible change lifted modulo $`p^2`$. Then (3) forces $`Z_s=0`$ at every singleton. Put

```math
f(z)=F(1,z)=\prod_s(z+s)^{\mu_s},\qquad \deg f=2p-2.
```

Its middle coefficient vanishes. If no finite direction is missing then $`f=(z^p-z)G`$ with $`G`$ monic of degree $`p-2`$, impossible. If just one more direction is missing send it to zero, giving $`f=(z^{p-1}-1)G`$ with $`G`$ monic of degree $`p-1`$ and $`G(0)=1`$. At each singleton $`s`$ the coefficient of $`z^{p-1}`$ in $`f/(z+s)`$ is zero, so $`G(-s)=G(0)=1`$. Elsewhere off zero $`G`$ vanishes. Thus minus one, the sum of $`G`$ over the field, is one plus the singleton count modulo $`p`$. This forces $`p-2`$ singletons and one direction of multiplicity $`p`$, impossible. This proves the second case in Step 1.

**Step 7 [3,6, THM_WITT_JETS].** Let $`q\ge2`$ finite directions be missing. Use [Jets](THM_WITT_JETS.md) Steps 4–6, which need only $`\sum t_s\le p-1`$ and (1) there. Those conditions hold by Step 3 here since $`t_s\le1`$ counts distinct low lines and the only simultaneous intersection is at zero where $`S(0)=0`$. Thus for all $`\deg H\le p`$,

```math
\sum_s\mu_s Z_s H(s)=\sum_s B_s H'(s),
```

with $`B_s=0`$ if no half-shifted row occurs there and $`L_sB_s=0`$ if just one occurs. Write $`B_s=(b_s,c_s)`$ and interpolate $`E(s)=s b_s+c_s`$ with $`\deg E\le p-1`$. Using $`H=zQ`$ in coordinate one and $`H=Q`$ in coordinate two gives

```math
\sum_s b_s Q(s)+E(s)Q'(s)=0 \qquad(\deg Q\le p-1),
```

where the sum includes both terms. Since a polynomial of degree at most $`2p-2`$ has derivative summing to zero, interpolation gives $`b_s=E'(s)`$ and then $`-\mu_s z_s=E''(s)`$. Thus $`E`$ has triple roots at all $`q`$ missing points and vanishes at every singleton. At any direction where $`E(s)\ne0`$ at least two rows have phase $`1/2`$.

**Step 8 [7].** Write $`f=z^p U+V`$, degrees at most $`p-2`$. Then $`z_s=U(-s)`$ at represented directions by division. We have

```math
E''(-z)=(z^p-z)(UV'-VU')/f=(z^p-z)(U f'/f-U').
```

Indeed the right side is polynomial by the last expression, has degree at most $`p-4`$ by the middle one, and agrees at every field element by Step 7. It is nonzero by the spanning assertion of Jets Step 4. Thus $`\deg E\le p-2`$ and $`3q+\#\{\text{singletons}\}\le p-2`$, ruling out $`p\le7`$.

**Step 9 [6–8, oracle].** For $`p=11,13`$ send two finite missing directions to $`0,1`$. Enumerate all other missing directions and all multiplicities allowed by Step 8. For each pattern test the middle coefficient, all singleton deletions and the conditions on $`E`$ in Step 7, fixing $`E(0)=E'(0)=0`$ to recover $`E`$ uniquely. The [oracle](../oracle.py) computes each coefficient of degree $`p-1`$ as minus the sum over the field, subtracting also the leading term for degree $`2p-2`$. Only three patterns remain, all at eleven. On directions $`2`$ through $`10`$ they have multiplicity two, increased to three at one of $`\{7,8\},\{4,5\},\{3,9\}`$.

**Step 10 [5,7,9, oracle].** For each remaining pattern assign to every direction $`s`$ the possible vectors

```math
a_{s,j}=\sum_{i:s_i=s} ([z^j]D_{\theta_i}(z))u_i^{j-1},
  \qquad j=9,7,5.
```

Take every unordered list of pairs $`(\theta_i,u_i)`$ with $`1\le u_i\le5`$ (sign disappears), imposing the last condition of Step 7. Ignore directions with $`Z_s=0`$. For each $`j`$ impose (2) equal to zero simultaneously at the three columns $`(0,1),(1,0),(1,-1)`$ by Step 3. Row reduce the six equations, enumerate values for the free variables, and filter each direction's vector list by the resulting forced entries before proceeding to the next degree. This exhausts the necessary choices. At each pattern the successive numbers of surviving branches are $`8260,15,0`$. This proves (1).

**Step 11 [checks].** The exact replay tests 728 individual carry cases and 1,862,893 multiplicity patterns in Steps 9–10. It also verifies the two leading carry coefficients at these primes and at five and seven. The degree extraction in Step 10 uses $`[z^j]D_e=-\sum_{x\ne0}x^{-j}D_e(x)`$ by field power sums.
