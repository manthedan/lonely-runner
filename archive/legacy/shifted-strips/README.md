# A dilation estimate on shifted strips

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Suppose a point on an integer winding enters a small translated box after multiplication by $`p`$. Measure a function at other multiples $`m`$ of the original time. We prove a square bound for this sampling operator, with a power saving for large reduced denominators of $`m/p`$ away from two kinds of rational approximation. Both the translation and the sampled function can be arbitrary. The proof counts two observations that use the same sample. Their integer difference usually determines the second multiplier up to a divisor bound.

## 1. The operator

Write $`\mathbb T=\mathbb R/\mathbb Z`$ with uniform probability measure. Fix the dimension $`k\ge1`$. Use a primitive integer vector $`s\in\mathbb Z^k`$, positive scales $`L_i`$ and the notation

```math
\|Lz\|=\max_i L_i|z_i|,\qquad L_{\min}=\min_i L_i,\qquad
\Omega=\|Ls\|.
```

Use a parameter $`H\to\infty`$. All of $`L_i,\Omega,h,D`$ are at least one and polynomially bounded in $`H`$. Write $`\lesssim`$ to permit a factor $`H^{o(1)}`$. Let $`A,B\ge1`$. Exclude the following subsets of $`t\in\mathbb T`$, allowing all rational points $`t_0\in\mathbb Q`$, $`V\in\mathbb Q^k`$ and using real lifts. Here $`\operatorname{den}`$ is the least positive common denominator.

```math
\begin{aligned}
  \operatorname{den}(t_0)(1+\Omega h|t-t_0|)&\le B,\\
  \operatorname{den}(V)(1+h\|L(st-V)\|)&\le h/A.
\end{aligned} \tag{1}
```

Fix any shift $`\gamma\in\mathbb T^k`$ and any constant $`C\ge1`$. Take integers $`p,m`$ with $`h/C\le |p|,|m|\le Ch`$. Use a term only when $`t`$ is outside both sets in (1) and

```math
\|L(ps t+\gamma-Z)\|\le C\quad\text{for some }Z\in\mathbb Z^k,
  \qquad D\le\operatorname{den}(m/p)<2D. \tag{2}
```

Use $`T f(p,t)=\sum_m c_{p,m}(t) f(m t)`$, with measurable coefficients of modulus at most one supported on the allowed terms.

**Theorem 1.** Suppose $`L_{\min}/D\to\infty`$. Then for $`f\in L^2(\mathbb T)`$,

```math
\frac1h\sum_p\int_{\mathbb T}|Tf(p,t)|^2\,dt
  \lesssim
  \left(\frac A D +\frac D{L_{\min}}+\frac{D^2}{\Omega}
  +\frac hB\right)\int_{\mathbb T}|f|^2. \tag{3}
```

The first term on the right may be replaced by $`\min(1,A/D)`$. In dimension one the first two terms together can be replaced by $`1/D`$ and the second exclusion omitted.

**Example.** Suppose $`h\le H^{1+o(1)}`$, $`L_{\min}\ge H^{1+\epsilon}`$, $`\Omega\ge H^{2+\epsilon}`$. Fix $`0<\lambda<\delta`$ and take $`A=H^\lambda,\ B=H^{1+\lambda}`$. The right side of (3) is at most $`H^{o(1)}\|f\|_2^2`$ with the indicated improvement. For $`D\ge H^\delta`$ it is $`O(H^{-c}\|f\|_2^2)`$ with any $`0<c<\min(\epsilon,\delta-\lambda,\lambda)`$. We may sum over dyadic bands using Cauchy–Schwarz. In particular for $`f(\tau)=N^{-1}\sum_{v\in W} b_v e^{2\pi i v\tau}`$ on any finite integer set $`W`$ with $`|b_v|\le1`$, the squared norm is at most $`|W|/N^2`$. This allows completely unrestricted sets of positive speeds in that input.

## 2. Counting shared samples

We may take all allowed coefficients equal to one, applying the bound to $`|f|`$. Use counting measure in $`p`$ and Haar measure in $`t`$. By positivity it suffices to bound $`TT^*1(p,t)/h`$ by the coefficient on the right of (3). Indeed the adjoint averages over preimages with nonnegative weights. Thus $`TT^*`$ has symmetric nonnegative integration measure on pairs of observations, and the bound follows from $`2|uv|\le |u|^2+|v|^2`$. Equivalently this is the Schur bound.

Fix a contributing row $`p,t`$ with $`0\le t<1`$. Write

```math
p=l d,\qquad m=l r,\qquad (r,d)=1,\qquad d>0.
```

Here $`d\asymp D`$, $`|r|\asymp D`$, $`|l|\asymp h/D`$, and $`D\ll h`$. There are only $`H^{o(1)}`$ choices of $`d\mid p`$. Fix one of them and put $`u=l t,\ U=s u`$, retaining these real lifts. Write $`dU+\gamma=Z+\zeta`$ with $`\|L\zeta\|\le C`$.

A second observation has $`p'=l'd',\ m'=l'r'`$ in the corresponding ranges. At the common sample $`\tau=r u\bmod1`$ the adjoint takes the fraction of the $`|m'|`$ preimages with $`m't'=\tau\bmod1`$ satisfying its tests. For uniform choice of such a preimage, $`u'=l't'\bmod1`$ is uniform over the $`|r'|`$ roots with $`r'u'=ru\bmod1`$. Choose a lift of $`u'`$ and put $`j=r'u'-ru\in\mathbb Z`$. We need

```math
d'su'+\gamma=Z'+\zeta',\qquad \|L\zeta'\|\le C.
```

Subtracting the two strip equations after multiplication by $`r'`$ gives

```math
\begin{aligned}
  w U-z&=r'(\zeta'-\zeta),\\
  w&=d'r-dr',\qquad z=r'(Z'-Z)-d'js.
\end{aligned} \tag{4}
```

Thus $`|w|\ll D^2`$ and $`\|L(wU-z)\|\ll D`$. At each $`w`$ there is at most one such $`z`$ for large $`H`$. Given $`r,d',r'`$ this leaves at most one root, because $`z\equiv-d'js\bmod |r'|`$, $`s`$ is primitive and $`(r',d')=1`$. In particular $`r'`$ divides every two by two minor of $`(s,z)`$.

There are $`O(h/D)`$ possible $`l'`$. The contribution for the chosen $`d`$ to $`TT^*1(p,t)/h`$ is therefore at most a constant times

```math
D^{-2}\#\{(r,d',r'):\text{the preceding necessary conditions hold}\}.
\tag{5}
```

## 3. Counting the differences

We use the elementary fact that a planar parallelogram centered at the origin containing two independent integer points has at most a constant times its area many integer points. For instance, triangulate the convex hull using all its lattice points. Every nondegenerate triangle has area at least $`1/2`$.

**A nonzero minor.** Each $`w`$ then specifies $`H^{o(1)}`$ possible $`r'`$ by the divisor bound, since $`z`$ and the minors have polynomial size. Now

```math
d'r=w+dr'\ne0
```

leaves only $`H^{o(1)}`$ pairs $`d',r`$. Hence it suffices to count $`w`$, of which there are trivially $`O(D^2)`$.

If the points $`(w,z)`$ have rank at least two, project onto $`w`$ and one coordinate of $`z`$ giving rank two. The parallelogram bound gives $`O(D^3/L_{\min})`$ choices. If the points lie on a line with primitive generator $`(a,b)`$, $`a\ne0`$, and there are $`P>0`$ points, some multiple of magnitude at least $`P/2`$ occurs. Thus

```math
|a|\ll D^2/P,\qquad \|L(aU-b)\|\ll D/P.
```

Taking $`V=b/(al)`$ gives

```math
\operatorname{den}(V)(1+h\|L(st-V)\|)
  \le |al|+h\|L(aU-b)\|\ll hD/P.
```

By (1), $`P\ll AD`$. This part of (5) costs $`\lesssim\min(1,A/D+D/L_{\min})`$.

**All minors zero.** This includes all observations in dimension one. When $`w=0`$ the reduced fractions coincide, giving $`O(D)`$ triples. Otherwise $`z=s k_0`$ with $`k_0`$ integral by primitivity, so

```math
|w|\ll D^2,\qquad |wu-k_0|\ll D/\Omega.
```

For fixed $`w`$ allow all $`O(D)`$ choices of $`r'`$. The same factorization as above leaves $`H^{o(1)}`$ remaining choices. If these pairs $`(w,k_0)`$ have rank two, their number is $`O(D^3/\Omega)`$. If they lie on a line with primitive generator $`(a,b)`$ and number $`P>0`$, then

```math
|a|\ll D^2/P,\qquad |au-b|\ll D/(\Omega P).
```

Choosing $`t_0=b/(al)`$ gives $`\operatorname{den}(t_0)(1+\Omega h|t-t_0|)\ll hD/P`$. Thus $`P\ll hD/B`$. The contribution in (5) is $`\lesssim 1/D+D^2/\Omega+h/B`$. This proves the theorem, since $`A\ge1`$.

## 4. Finite checks

Run [the checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

There are 480 preimage comparisons on 6,480 points and 411,840 tests of roots for a second observation. Of 12,010 accepted roots, 5,472 have the same reduced ratio, 176 give a nonzero minor and 6,362 have zero minors with a different ratio. The script verifies the lift identities including signs, uniqueness and the integer factorization, and makes 7,500 planar counting tests. These are checks of the finite steps of the argument.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The proof builds on a collaborating agent's observation about divisibility in the winding. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
