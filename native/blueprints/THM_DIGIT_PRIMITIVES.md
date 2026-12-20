# THM_DIGIT_PRIMITIVES

[THM_DIGIT_PRIMITIVES](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_DIGIT_PRIMITIVE].** Let $`p\ge5`$ be prime and $`m=2p-d`$ with $`d\ge4`$. On the plane modulo $`p^2`$ take $`m`$ integral rows $`v_i`$ nonzero modulo $`p`$, at most $`p-1`$ per projective direction modulo $`p`$. Row $`i`$ forbids $`p`$ or $`p+1`$ consecutive residues of $`v_i X`$. Each longer interval has one residue modulo $`p`$ occurring twice. Its equation on $`x=X\bmod p`$ defines an extra line. Assume only that parallel extra lines coincide.

If these tests cover the grid then

```math
d(d-1)\le p. \tag{1}
```

There is no bound on the number of longer intervals. For example at radius $`(p+1)/(2p^2)`$ arbitrary phases in $`(1/(2p))\mathbb Z`$ produce such intervals by forbidding strictly smaller distances. Every extra line then passes through zero, with unrestricted individual high-digit translates.

**Step 2 [1, THM_WITT_JETS].** Assume a cover. As in [Jets](THM_WITT_JETS.md) Steps 2–4 use $`X=x+p y`$, directions $`L_s(Y)=sY_1+Y_2`$ and $`L_\infty(Y)=Y_1`$, multiplicities $`\mu_s`$, scaled forms $`v_i=u_iL_{s_i}\bmod p`$, high lines $`u_i L_{s_i}(y)+C_i(x)=0`$ from the first $`p`$ residues. Write

```math
F=\prod_s L_s^{\mu_s},\quad Z_s=[F/L_s],\quad D_s=\mu_s Z_s,\qquad
S(x)=\sum_i u_i^{-1} C_i(x)Z_{s_i}
```

with zero for missing directions. Brackets reduce modulo $`(Y_1^p,Y_2^p)`$ after polynomial division. If a direction is missing, send it to infinity by a linear change lifted modulo $`p^2`$. There is then an $`x`$ outside the extra lines since at most $`p`$ distinct ones occur, with different directions. Hence $`m\ge p`$ and $`[F]=0`$. On full support both follow from divisibility by $`Y_1Y_2^p-Y_1^pY_2`$.

Use the $`d`$ coordinates of Jets Step 4. Thus $`Z_{s,a}=z_s(-s)^a`$ at finite $`s`$, $`0\le a<d`$. By Jets Step 5 the functional on $`\deg H\le p`$

```math
\Lambda(H)=\sum_{s\ne\infty}D_s H(s)+D_\infty[z^p]H
```

is minus the monomial pairing of the homogeneous degree-$`p`$ part of $`S`$ with $`x_1^{p-2}H'(-x_2/x_1)`$ in the truncated $`x`$ ring.

**Step 3 [2].** First suppose infinity is missing and let $`q`$ be the number of other missing directions. Write $`f(z)=F(1,z)=z^p U+V`$ where $`\deg U=p-d`$ and $`\deg V\le p-d`$ by $`[F]=0`$. Every represented direction gives a root $`-s`$ of $`zU+V`$, a polynomial of degree $`p-d+1`$. Hence

```math
q\ge d-1. \tag{2}
```

In particular there are at most $`p-1`$ distinct extra lines, even though each may arise many times. By Jets Step 6, which needs just that bound,

```math
\Lambda(H)=\sum_s B_s H'(s)
```

with $`B_s=0`$ on missing points and $`L_s B_s=0`$ if $`\mu_s=1`$.

**Step 4 [3].** Write $`B_s=(b_0(s),\ldots,b_{d-1}(s))`$. For $`0\le a\le d-2`$ interpolate $`E_a(s)=s b_a(s)+b_{a+1}(s)`$ with degree at most $`p-1`$. Evaluate $`\Lambda_a(zQ)+\Lambda_{a+1}(Q)=0`$ for $`\deg Q\le p-1`$. Then

```math
\sum_s\big(b_a(s)Q(s)+E_a(s)Q'(s)\big)=0.
```

The derivative of any polynomial of degree at most $`2p-2`$ sums to zero over the field. Hence $`b_a(s)=E_a'(s)`$ by interpolation. Substituting into Step 3 gives $`E_a''(s)=-D_{s,a}`$.

By division $`z_s=U(-s)`$ for represented $`s`$. Consequently

```math
E_0''(-z)=(z^p-z)(U f'/f-U')
  =(z^p-z)(UV'-VU')/f.
```

Indeed the first expression on the right is polynomial and has the right evaluations. The last has degree at most $`p-d-2`$ by leading cancellation. So $`\deg E_0\le p-d`$, and $`E_0''\ne0`$ by the spanning property in Jets Step 4.

**Step 5 [4].** Polynomial interpolation gives $`E_{a+1}'=E_a-zE_a'`$ for $`0\le a<d-2`$, and so $`\deg E_a\le p-d+a`$. Form

```math
H_j(z)=\sum_{a=0}^j\binom ja z^{j-a}E_a(z)\quad(0\le j\le d-2).
```

Pascal's identity and that recurrence give $`H_j'=(j+1)H_{j-1}`$ for $`j>0`$. Hence $`H_{d-2}`$ is nonzero with degree at most $`p-2`$. Every missing finite point has multiplicity at least $`d+1`$ there, since all $`E_a`$ vanish there and also $`E_0',E_0''`$ vanish. Each singleton point ($`\mu_s=1`$) has multiplicity at least $`d-1`$. Writing $`b`$ for the number of singletons, we get

```math
p-2\ge(d+1)q+(d-1)b\ge d^2-1. \tag{3}
```

**Step 6 [2].** Suppose instead all directions occur. Then $`b\ge d+2`$ by the row count. Send a singleton to infinity, and put $`G(z)=F(1,-z)/((-z)^p+z)`$. This is polynomial of degree $`p-d-1`$, since infinity occurs once. At each finite singleton $`s`$, $`z_s=G(s)`$ by division as in Step 4. At repeated directions both vanish. Thus $`D_{s,0}=G(s)`$ at all finite points.

**Step 7 [6].** Choose any $`d-2`$ finite singletons $`J`$, put $`P(z)=\prod_{s\in J}(z-s)`$ and $`R(z)=(z^p-z)/P(z)`$. Set

```math
B(Y)=Y_1\prod_{s\in J} L_s(Y).
```

Let $`K(x)`$ be the product of one low affine equation per finite direction outside $`J`$, using its extra line whenever present and otherwise any parallel line. Then $`K(x) B(Y) S(x)=0`$ in the truncated $`Y`$ ring at every $`x`$. Indeed if $`K(x)\ne0`$, only the singletons in $`J`$ and at infinity can contribute extra forbidden lines. Multiply the high line product by those lines and dummy linear factors for the remaining directions of $`B`$. The degree $`2p-2`$ part of this vanishing function still vanishes modulo $`(Y_1^p,Y_2^p)`$ since reduction of degree $`2p-1`$ drops at least $`p-1`$ degrees. Added constants multiply $`[F]=0`$.

**Step 8 [2,7].** By leading degree in $`x`$ as in Jets Step 6 we obtain

```math
B\Lambda(H)=0 \quad\text{if } R\mid H'.
```

Indeed $`K`$ has degree $`p-d+2\le p-2`$ with leading term proportional to $`x_1^{p-d+2}R(-x_2/x_1)`$. On $`R_{m-1}`$ the top coefficient after multiplication by $`B`$ sends $`D_s`$ to $`(-1)^{d-2}P(s)G(s)`$ for finite $`s`$, killing $`D_\infty`$. Therefore

```math
\sum_{s\in\mathbb F_p} P(s)G(s)H(s)=0
  \qquad (H'=R Q,\ \deg Q\le d-4).
```

Such $`H`$ exist by termwise integration, with degree at most $`p-1`$.

**Step 9 [8].** Let $`A'=PG`$, so $`\deg A\le p-2`$. Summing $`(AH)'`$ gives

```math
\sum_{s\in J} A(s) Q(s)/P'(s)=0
```

since $`R(s)=-1/P'(s)`$ there and vanishes elsewhere. Consequently $`A`$ is constant on $`J`$. This follows from the leading coefficient in Lagrange interpolation on $`J`$ and $`\deg Q\le |J|-2`$.

For any two finite singletons $`a,b'`$ this yields

```math
\int_a^{b'} G(z)(z-a)(z-b')Q(z)\,dz=0\qquad(\deg Q\le d-4). \tag{4}
```

The integral denotes endpoint difference of formal primitives. Indeed vary $`J`$ through sets containing $`a,b'`$. The other $`d-4`$ factors span all such $`Q`$: choose $`d-3`$ further finite singletons and omit one in turn.

**Step 10 [9].** Take a third primitive $`U_3`$ of $`G`$ of degree at most $`p-d+2`$. With $`Q=1`$, integration by parts in (4) gives

```math
2(U_3(b')-U_3(a))=(b'-a)(U_3'(a)+U_3'(b')).
```

Summing on triples shows $`U_3'`$ agrees with an affine function on the finite singletons by the collinearity determinant. Subtract a quadratic to make $`U_3'`$ vanish there and then a constant to do the same for $`U_3`$.

**Step 11 [10].** Continue with $`U_{j+1}'=U_j`$ up to $`U_{d-1}`$. At step $`\ell=4,\ldots,d-1`$ use $`Q=z^{\ell-3}`$ in (4). In repeated integration by parts the endpoint terms using $`U_3''`$ vanish by the factors at $`a,b'`$, and those using $`U_3',U_3,\ldots,U_{\ell-1}`$ vanish by induction. Hence $`(\ell-1)!(U_\ell(b')-U_\ell(a))=0`$. Subtract a constant to make $`U_\ell`$ vanish there too. All primitives and boundary products have degree at most $`p-2`$.

Thus the nonzero $`U_{d-1}`$ has degree $`p-2`$ and each of the $`b-1`$ finite singletons is a root of multiplicity at least $`d-2`$. This gives

```math
p-2\ge (d-2)(b-1)\ge (d-2)(d+1),
```

proving (1). The method is formal over the prime field and assumes no nonvanishing of Bernoulli numbers.


**Step 12 [checks].** The exact replay tests all full-support multiplicity patterns with a singleton at infinity for primes from 5 through 11 and samples through 31 in the range $`4\le d<p`$, $`d(d-1)>p`$. Across 13,295 patterns it checks 29,677 identities from Step 9, finding a nonzero boundary sum for each pattern. It checks 10,224 Pascal derivative identities and searches 872 grids with both support types and translated windows.
