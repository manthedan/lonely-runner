# Signed adjacency on a subgroup of the torus

[THM_SIGNED_ADJACENCY](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [OBJ_THREE_ATOM].** Put $`p=33/500,q=1-2p`$, $`H(x)=\cos(2\pi x)-\frac14\cos(4\pi x)`$. For every compact subgroup $`G\subset\mathbb T^m`$ with Haar probability, as $`m\to\infty`$ uniformly in $`G`$,

```math
\Pr_{x\in G}\left(\frac1m\sum_i H(x_i)\ge\frac{19}{50}\right)
  \ge\exp(-(h+o(1))m),\qquad
h=-2p\log p-q\log q<\frac12.
```

In particular finite subgroups on which only zero passes have order at most $`\exp((h+o(1))m)`$.

2. **Step 2 [local inequality].** Write $`c=355/1000,d=225/1000,e=890/1000`$, $`J(u,v)=uv/(u+v)`$, $`J(0,0)=0`$. For $`a,u,w,v,b\ge0`$ let $`U=u+v`$ and take nonnegative square roots

```math
A^2=qw+pU,\qquad B^2=qu+p(a+w),\qquad C^2=qv+p(b+w).
```

We claim

```math
2A(B+C)-BC+\tfrac p2(a+b)\ \ge\
ew+cU+d\{J(w,a)+J(w,b)-2J(u,v)\}. \tag{1}
```

Adding $`qU/2+pw`$ makes the left side $`2A(B+C)+(B-C)^2/2`$.

3. **Step 3 [2].** If $`0<U\le2w`$, drop the square after that addition. Apply twice

```math
2\sqrt{pq}\,(\sqrt{1+z+(q/p)t}-1)
  \ge (c+q/2)t+d z/(1+z)
```

with $`(z,t)=(a/w,u/w),(b/w,v/w)`$ and use $`4\sqrt{pq}>e+p`$. Concavity reduces this to $`t=0,2`$. Use $`\sqrt{1+z}-1\ge z/(2+2z)`$ at zero and $`z=0`$ on the left, $`z/(1+z)\le1`$ on the right at two. The same proves $`U=0,w>0`$, and $`U=w=0`$ is immediate.

4. **Step 4 [2].** For $`U>0`$ fixed minimize the difference in (1) over $`0\le w\le U/2`$, $`a,b\ge0`$ with $`u,v`$ fixed. It tends uniformly to infinity as $`a+b\to\infty`$. At a minimum $`|B-C|\le2A`$, since otherwise increasing the parameter of the smaller root improves the result. If $`w>0`$ put $`R=(B+C)/A`$. The derivative in $`w`$ is at least

```math
qR+p\left(\frac{A+(B-C)/2}B+\frac{A-(B-C)/2}C\right)-(p+e+2d)
  \ge qR+2p/R-(p+e+2d).
```

Here $`R\ge(\sqrt{qt+p}+\sqrt p)/\sqrt{pt+q}`$ for $`t=U/w\ge2`$, by concavity at fixed $`U`$. For $`2\le t\le4`$ the first summand of this bound is $`>134/100`$, the second $`>24/100`$. For $`t\ge4`$ the first alone exceeds $`158/100`$. Thus the derivative is positive and $`w=0`$.

5. **Step 5 [2,4].** At $`w=0`$ normalize $`U=1`$. Put $`x=|\sqrt u-\sqrt v|`$, $`y=\sqrt{2-x^2}`$. The larger root stays at its minimum, the smaller increases only to cap the difference at $`2\sqrt p`$. Thus we need

```math
2\sqrt{pq}\,y+\tfrac q2 x^2
  -\tfrac12(\sqrt q\,x-2\sqrt p)_+^2
  -(c+q/2)+\tfrac d2(1-x^2)^2\ge0.
```

At zero use $`2\sqrt{2pq}>c+q/2-d/2`$. Up through $`2\sqrt{p/q}`$ the derivative is nonnegative by $`y>13/10`$ and $`q>20\sqrt{pq}/13+2d`$. Afterwards use $`1-x/y=2(1-x^2)/(y(y+x))`$ and $`xy(y+x)\le2`$. This proves (1).

6. **Step 6 [2–5].** On the dual group of $`G`$ let $`\gamma_i`$ be the coordinate characters, $`S=\sum_i Y_i\gamma_i`$, where $`Y_i`$ are independent with probabilities $`(p,q,p)`$ at $`(-1,0,1)`$. Write $`s_\xi=\Pr(S=\xi)`$, $`F=\sum_\xi\sqrt{s_\xi}\,\xi`$. Orthogonality gives $`\|F\|_2=1`$. For a fixed $`i`$ use (1) with the five probabilities of $`S-Y_i\gamma_i`$ at $`\xi+j\gamma_i`$, $`j=-2,\ldots,2`$. Then $`A,B,C`$ are the three adjacent square roots of $`s`$, even for a character of small order. Sum over $`\xi`$. The $`J`$ terms telescope and

```math
\int_G |F|^2 H(x_i) \ge(e+2c-p)/4=767/2000>19/50.
```

7. **Step 7 [1,6].** Discard words of probability less than $`\exp(-mh-m^{2/3})`$ before taking square roots. Their total probability is $`o(1)`$ by Chebyshev for the sum of independent log probabilities. By $`(\sqrt s-\sqrt t)^2\le |s-t|`$ this changes $`F`$ by $`o(1)`$ in $`L^2`$. Thus the strict gap above $`19/50`$ persists after truncation. The remaining polynomial has squared supremum at most $`\exp(mh+m^{2/3})`$ by Cauchy and the support bound. Since $`|H|\le5/4`$, comparing the integral on the event in Step 1 and its complement proves the estimate. The entropy bound follows for instance by the exponential series.

8. **Step 8 [1, coprime lift].** Let $`U`$ consist of $`m=N-2`$ odd integers prime to all $`1\le r\le N/2`$, and $`M`$ an integer divisible by all such $`2r`$, coprime to each $`u\in U`$. Suppose $`L(U\cup\{M\})<1/N`$. Apply Step 1 to $`(ju/M)_{u\in U}`$ with $`j`$ uniform modulo $`M`$. For every passing $`j`$ write $`t=1/2+j/M`$ and $`X_r=\#\{u:\|ut\|<r/N\}`$. Whenever $`1\le r\le N/2`$ and $`r\nmid j`$, all $`r`$ preimages of $`t`$ under multiplication by $`r`$ clear the even speed. Indeed $`Mt=M/2+j`$ and $`r`$ divides $`M/2`$. Each $`u`$ hits at most one preimage, so $`X_r\ge r`$.

9. **Step 9 [8].** Let $`D=\max_{0\le r\le N/2}(r-X_r)`$ over integers. For $`0\le z\le1/2`$ the number of $`\|ut\|<z`$ is at least $`Nz-1-D`$. The increasing function $`g(z)=H(1/2-z)`$ ranges from $`-5/4`$ to $`3/4`$ with integral zero on this interval. By integration against $`g'`$,

```math
19m/50\le\sum_u g(\|ut\|)\le3m/4-3N/8+2(1+D).
```

Thus $`D\ge m/400-1`$. At the maximizing $`r`$ every integer in $`(X_r,r]`$ divides $`j`$ by monotonicity and Step 8.

10. **Scope [7–9].** This forces $`M\exp(-(h+o(1))m)`$ or more indices with a long consecutive divisor block and a simultaneous signed trigonometric bias. For a coprime failure, testing time $`1/(2r)`$ forces $`2r\mid M`$, so every assumption follows. The entropy cost is below the natural exponential rate $`1/2`$ of $`\operatorname{lcm}(1,\ldots,\lfloor N/2\rfloor)`$ by the prime number theorem. Divisibility by a short block alone can be much cheaper than divisibility by that full lcm. This does not settle all-$`N`$ clearance.
