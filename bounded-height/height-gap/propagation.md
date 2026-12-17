# Propagation along the real coordinate

[Main results and proof index](README.md)

## 1. Parity classes near a single center

Use the [reflection estimate (2)](sampling.md#3-reflection-estimate) and [spectral gap (3)](spread.md). Let $`g`$ denote projection onto real position and parity, with parity means $`A(x)`$ at even labels and $`B(x)`$ at odd labels. These letters here denote functions, distinct from the two total masses in the isolation lemma. By (2), (3) and Parseval,

```math
\begin{aligned}
  .028\|f-g\|_2^2
  &\le \sum_{\varphi}(1-|\widehat\nu(\varphi)|^2)|\widehat f(\varphi)|^2
    \le\epsilon,\\
  \int g(1-g)&\le(1+1/.028)\epsilon.
\end{aligned}
```

Reflection preserves the magnitude of each Fourier coefficient of a real function, and the random phase is the character evaluated at the center, up to conjugation. The sum is therefore the variance of $`R_{q'}f`$, bounded by its expected squared distance from $`1-f`$. The second estimate uses $`\int g(1-g)=\int f(1-f)+\|f-g\|_2^2`$. The projection commutes with reflection, so choose a single $`q'`$ in the allowed range for which $`\|g+R_{q'}g-1\|_2^2\le\epsilon`$. Write $`L=2-s`$ for this fixed center and $`\sigma=s+c<.000009`$.

On $`(0,L)`$ set $`a=A(x)`$ and $`b=B(L-x)`$ and define

```math
E=\{b<1/3\},\qquad Z=\{a<1/3\}.
```

Allow overlap. The bad positions outside their union have length $`\mu`$. With ordinary Lebesgue measure on this interval we have

```math
\begin{aligned}
  D_*&=\int_0^L [a(1-a)+b(1-b)+2(a+b-1)^2]\,dx\\
  &\le(4/.028+8)\epsilon<.00242,\qquad
    \mu\le(12/5)D_*<.00581.
\end{aligned}\tag{4}
```

Indeed the unnormalized variance integral costs at most $`4\int g(1-g)`$, and the unnormalized squared reflection error at most $`2\epsilon`$ by the change $`x\mapsto L-x`$ between the parities.
At bad positions the integrand is at least $`5/12`$. By concavity on every line of fixed sum $`a+b`$, it suffices to move one coordinate to $`1/3`$ or $`1`$. For $`b=1/3`$ the value is $`(a-5/6)^2+5/12`$, while for $`b=1`$ it is $`a+a^2\ge4/9`$. This proves the last inequality. We also have

```math
\int_{(0,L)\setminus Z}(1-a)\le3D_*,\qquad
\int_{(0,L)\setminus E}(1-b)\le3D_*,\qquad
\int_{(0,L)\setminus Z} b\le3D_*. \tag{5}
```

The third bound follows since the integrand defining $`D_*`$ dominates $`ab`$ by the identity $`a(1-a)+b(1-b)+(a+b-1)^2=ab+(1-a)(1-b)`$.

## 2. Tests on the two parity means

Write $`A_0=A,A_1=B`$. For a.e. real pair $`x,y>0`$ with $`x+y<2`$ and $`\min(x,y)>2-x-y+c`$ we have

```math
A_i(x)+A_j(y)+A_{i+j\bmod2}(x+y)\ge1 \tag{I}
```

for parities $`i,j`$ other than $`(0,0)`$.
Indeed for primitive labels the three individual densities already sum to at least one, by the [inverse test](README.md#3-limiting-inputs) with denominator their sum. Here $`x+y>2(2+c)/3>1`$ and the inequalities exclude all positive representatives besides the three displayed terms.

To take parity means, sample the two labels independently with specified parities at two, and independently on $`K`$. At each odd prime $`p`$, sample residues on each of the three lines $`X=0,Y=0,X+Y=0`$ with probability $`1/p`$ per line, uniformly on the line minus the origin. Use the remaining probability $`1-3/p`$ uniformly on the complement of the union. Lift the higher digits independently and use independent choices across primes. Each of $`X,Y,X+Y`$ is uniform modulo $`p`$ by scaling invariance and its probability at zero. All three compact marginals are consequently Haar in their designated parities. The pair is primitive almost surely. Its law is absolutely continuous relative to product Haar since the finite-prime modifications are, and the tail changes total variation by $`O(\sum_{p>P_0}1/p^2)`$ for cutoff $`P_0`$. Indeed each line minus the origin has gained $`1/p^2`$ of mass from uniform and is still uniform within itself. This proves (I).

For a.e. $`t\in(0,1/3)\cup(7/9,1)`$, the pure tests also give

```math
A(t)+2A(2t)\ge1. \tag{P}
```

Average over even labels at $`t`$. Their doubles are uniform at multiples of four, where the mean is at most twice the even mean.

## 3. Continuous propagation

Using (I), we obtain for almost every pair

```math
x\in Z,\ \tau\in E,\ x>\tau+\sigma,\ x+2\tau<L-\sigma
  \quad\Longrightarrow\quad x+\tau\notin E. \tag{6}
```

Indeed at even $`x`$ and odd $`L-x-\tau`$, membership of $`x+\tau`$ in $`E`$ would give three means strictly below $`1/3`$ in (I).

Put

```math
W=.065,\qquad T=.066,\qquad U=L-.066.
```

Consider $`T<x<y<U`$, $`y-x<W`$, $`x\in Z,\ y\in E`$. Write $`\tau=y-x`$. At least one of

```math
\tau,\quad\tau/2,\quad(x+y)/2
```

must be bad, up to null exceptions.
Otherwise $`\tau\in E`$ is impossible by (6), so $`\tau\in Z`$. Then $`\tau/2\notin Z`$ by (P) applied as $`A(\tau/2)+2A(\tau)\ge1`$, giving $`\tau/2\in E`$. Apply (6) twice via the good midpoint to contradict $`y\in E`$. The changes of the pair variables are invertible, so they preserve null exceptions. All size inequalities hold since $`T>W+\sigma`$ and $`U+W<L-\sigma`$.

For a.e. fixed $`x\in Z\cap(T,U)`$ the length of $`E`$ in $`(x,x+W)\cap(T,U)`$ is therefore at most $`5\mu`$. The three affine maps above give inverse length factors $`1,2,2`$. For a.e. fixed $`y\in E\cap(T,U)`$ the length of $`Z`$ in $`(y-W,y)\cap(T,U)`$ is likewise at most $`5\mu`$. We claim that for each such $`x`$, actually

```math
E\text{ is null on }(x+W,U). \tag{7}
```

Indeed $`r=W-11\mu>0`$ by (4). If $`x+W<U`$, then $`Z`$ in $`(x,x+W)`$ has length at least $`W-6\mu>5\mu`$. For $`x+W<y<\min(x+W+r,U)`$, the preceding window still has more than $`5\mu`$ of $`Z`$, proving $`E`$ null there. Iterate with $`x`$ increased by $`r`$ each time the window fits. Each new window still has $`E`$ of length at most $`5\mu`$ by the preceding step, so the argument repeats. This proves (7).

## 4. Exclusion of a third profile

Suppose neither standard profile holds. The two quantitative bounds of [isolation](isolation.md) give

```math
\int_0^{7/9}(2-A(x)-B(x))\,dx>.15,\qquad
\int_0^{2+c} B(x)\,dx>.2, \tag{8}
```

where $`B`$ is extended above two by the odd mean of $`F`$.

First $`Z`$ is null on $`(T,7/9)`$. Otherwise by (7) $`E`$ is null on both $`(.85,.9)`$ and $`(1.7,1.8)`$.
Removing lengths at most $`\mu+\mu/2`$ still gives a positive length of $`t`$ with $`t,2t\in Z`$ on the first interval, impossible by (P) there. Hence $`E`$ has positive length in $`(L-7/9,U)`$, since otherwise (5) bounds the first integral of (8) by $`2T+6D_*<.15`$. Applying (7) again shows that $`Z`$ is null in $`(.9,1.1)`$, since $`1.1+W<L-7/9`$.

Now $`Z`$ must be null in $`(1.84,L)`$. For a.e. $`z`$ there, take $`x+y=z`$ with both $`L-x,L-y\in(.9,1.1)`$ outside $`Z`$ and outside the bad set. The length available for $`x`$ is at least

```math
.2-|2L-z-2|-2\mu>0.
```

Both positions therefore belong to $`E`$ and $`B(x),B(y)<1/3`$. Since $`\min(x,y)>2-z+c`$, (I) at two odd inputs forces $`A(z)>1/3`$. Here Fubini in the coordinates $`x,z`$ removes null exceptions.

By the second bound in (8) and (5), $`Z`$ now has positive length in $`(T,1.84)`$, since $`T+3D_*+\sigma<.2`$. Thus (7) gives $`E`$ null throughout $`(1.84+W,U)`$. But $`Z`$ is also null there and the length $`U-1.84-W`$ exceeds $`\mu`$. This excludes every profile except the two prescribed templates and [proves Theorem 1](README.md#3-limiting-inputs).
