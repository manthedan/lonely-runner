# A projective large sieve by differentiating the Gaussian

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We bound discrepancy in averages of bounded projective tests over moduli. The bound for a set of primitive integer vectors of size $`M`$ in a planar box of area $`W`$ saves a power as soon as both $`D`$ and $`W/D`$ are smaller than $`M`$ by a power. Here $`D`$ is the modulus scale. Our argument applies at all integer moduli.

## 1. The theorem

Write $`\mathcal P_d`$ for the projective line of primitive pairs modulo $`d`$, taken up to multiplication by units. Primitive modulo $`d`$ means $`\gcd(x_1,x_2,d)=1`$. For $`d=1`$ take a singleton. Let $`f_d`$ be complex functions on $`\mathcal P_d`$, bounded by one and **primitive** in the sense of zero sum along every fiber over $`\mathcal P_{d/p}`$ for each prime $`p\mid d`$. Regard $`f_d`$ as functions of integer pairs by reduction, with value zero on pairs not primitive modulo $`d`$.

Write $`\mathbb Z^2_{\mathrm{prim}}`$ for the integer pairs of gcd one and let $`T`$ be a real invertible two by two matrix, with $`W=1/|\det T|`$. Use Euclidean length. Take $`D\ge1/2`$ and sum over integers $`d\in[D,2D]`$.

**Theorem 1.** For every $`\eta>0`$,

```math
\sum_{\substack{x\in\mathbb Z^2_{\mathrm{prim}}\\|T x|\le1}}
  \left|\frac1D\sum_d f_d(x)\right|^2
  \ll_\eta D^\eta\left(\frac W D+D\right). \tag{1}
```

The implicit constant is independent of the shape of $`T`$.

The [earlier moment method](../homogeneous-amplification/README.md#1-the-moment-estimate) gives $`W/D+\sqrt{W D}`$ apart from small losses and an additive constant. This leaves a gap when $`D<W<D^3`$. On passing from all lattice points to primitive points, we use a radial weight whose sums on positive integer multiples are positive and bounded. The same weight changes sign under Gaussian duality. Consequently the leading term of the transformed sum can be discarded in an upper bound.

## 2. The radial weight

Set

```math
G(r)=e^{-\pi r^2},\qquad
\psi(r)=(-r\partial_r-1)G(r),\qquad
L(r)=\sum_{n=1}^\infty\psi(nr)\quad(r>0).
```

Then $`L>0`$, with a uniform lower bound on $`0<r\le1`$. It is bounded and decays faster than any power at infinity, along with every fixed number of derivatives in $`\log r`$. These derivatives are also bounded near zero. In fact for $`r\ge1`$ each summand is positive. For $`0<r\le1`$, one-dimensional Poisson summation followed by differentiation gives

```math
L(r)=\frac12-\frac{2\pi}{r^3}
\sum_{n\ge1}n^2 e^{-\pi n^2/r^2}.
```

The second term is increasing up to $`r=1`$ and is smaller than $`0.3`$ there. This follows for instance from $`n^2\ge 1+3(n-1)`$ for $`n\ge1`$. The claimed derivative bounds follow as well. In particular for each fixed $`j`$,

```math
|(r\partial_r)^j L(u r)|\ll_j L(r/4),\qquad 1/2\le u\le 2. \tag{2}
```

For coprime $`d,d'`$ with $`q=dd'>1`$ we have the exact identity

```math
\sum_{x\ne0}\psi(|Tx|)f_d(x)\overline{f_{d'}(x)}
  =-\frac Wq\sum_{x\ne0}\psi(W|Tx|/q)f_d(x)\overline{f_{d'}(x)}. \tag{3}
```

Indeed the product is primitive modulo $`q`$ and vanishes at zero. The [finite Fourier identity and planar Gaussian transformation](../projective-composite/identities.md#2-the-finite-fourier-transform) give the formula with $`G`$ and positive sign, before any line removal. Apply $`-u\partial_u-1`$ at $`u=1`$ to that identity with $`T`$ replaced by $`u T`$. The prefactor scales by $`u^{-2}`$ and the dual argument by $`u^{-1}`$, giving (3).

For later use rearrange either sum in (3) by writing each nonzero point uniquely as $`n y`$ with $`n\ge1`$, $`y\in\mathbb Z^2_{\mathrm{prim}}`$. The summand's product of tests is multiplied by $`1_{(n,dd')=1}`$ relative to its value at $`y`$. Thus the line weight at radius $`r`$ is

```math
\sum_{(n,dd')=1}\psi(n r)=\sum_{c\mid dd'}\mu(c)L(c r). \tag{4}
```

All infinite sums just used are absolutely convergent at fixed data.

## 3. Restricting the moduli

For the moment allow only moduli with prime divisors above a fixed $`P`$, to be chosen in terms of $`\eta`$. Fix a constant $`0<\delta<1/100`$. Allow any support in $`[D,(1+\delta)D]`$. A vanishing function at a modulus outside the support is understood throughout.

Suppose $`0<\eta\le1`$ and fix an arbitrary $`B\ge2`$. Define $`\mathcal M`$ as the supremum over the permitted tests, $`T`$ and $`1/2\le D\le B`$ of

```math
\frac1{R(D,W)} \sum_{y\in\mathbb Z^2_{\mathrm{prim}}}
L(|T y|)\left|\frac1D\sum_d f_d(y)\right|^2,\qquad
R(D,W)=D^\eta(W/D+D). \tag{5}
```

It is finite, since the corresponding mass of all primitive points is $`O(W+1)`$. Indeed only two lie on a shortest line, with the complementary Gaussian bound in [Identities §4](../projective-composite/identities.md#4-two-geometric-bounds). In particular $`D\le2`$ contributes $`O(1)`$ to the supremum.

For $`g\ge1`$ with no prime divisor at most $`P`$, put

```math
F_g(y)=\frac1D\sum_{g\mid d} f_d(y).
```

We claim

```math
\sum_{y\in\mathbb Z^2_{\mathrm{prim}}}L(|T y|)|F_g(y)|^2
\ \le\ \mathcal M\,\frac{|\mathcal P_g|}{g^2}
R(D/g,W/g) \tag{6}
```

whenever $`D/g\ge1/2`$. For larger $`g`$ the sum vanishes.

Fix a class in $`\mathcal P_g`$. The lattice of integer pairs reducing to arbitrary scalar multiples of its representative modulo $`g`$ has index $`g`$. Use a basis $`A`$ of this lattice. Every primitive $`y`$ of the given class is $`A z`$ for a primitive $`z`$. On these points $`f_d(A z)`$ with $`g\mid d`$ is the restriction of a bounded primitive projective test in $`z`$ at $`d/g`$. To see this, use the product of the projective lines at the prime powers exactly dividing $`d`$. At $`p\nmid g`$ the substitution is invertible. For $`p^a\Vert g,\ p^b\Vert d`$, $`b\ge a>0`$, the substitution in local invertible coordinates has the form

```math
(z_1,z_2)\mapsto (z_1,p^a z_2).
```

This follows by choosing output coordinates in which the class has representative $`(1,0)`$ at $`p^a`$ and then factoring out the diagonal matrix on the left. For $`b=a`$ just fix this local class. For $`b>a`$, assign value zero on the directions with $`p\mid z_1`$, and for $`p\nmid z_1`$ use the direction $`(1,p^a z_2/z_1)`$ modulo $`p^b`$. This uses only the class modulo $`p^{b-a}`$. It preserves fiber cancellation, since each last lift at a unit first coordinate corresponds to a last lift at $`p^b`$. When $`b-a=1`$ the extra direction at $`p\mid z_1`$ contributes zero. The substitutions are local so these facts hold simultaneously for all factors, even for tests not given by products.

Apply (5) to $`T A`$ and scale $`D/g`$, enlarging to all primitive $`z`$ by positivity. The coefficient in $`F_g`$ differs from that normalization by $`1/g`$. Summing the $`|\mathcal P_g|`$ bounds proves (6).

## 4. A common estimate for the errors

Fix $`D>2`$ and consider a sum

```math
\frac1{D^2}\sum_{\substack{d,d'\\ (d,d')=1}}\,
\sum_{c\mid dd'}\mu(c)\!
\sum_{y\in\mathbb Z^2_{\mathrm{prim}}}
K_{d,d'}(c|T y|) f_d(y)\overline{f_{d'}(y)}. \tag{7}
```

We permit any family of kernels with a separated representation

```math
K_{d,d'}(r)=\sum_i A_i(d)\overline{B_i(d')}\, K_i(r),\qquad
|A_i|,|B_i|\le1,\qquad |K_i(r)|\le C_i L(r/4),\qquad \sum_i C_i\le C_*.
```

For fixed $`P`$ use

```math
E_\eta(P)=\prod_{p>P}(1+30p^{-1-\eta/2})-1.
```

It tends to zero as $`P\to\infty`$.

In (7) one may drop $`(d,d')=1`$ and keep just $`c=1`$ at cost

```math
O\big(C_* E_\eta(P)\,\mathcal M\, R(D,W)\big), \tag{8}
```

with an absolute implied constant.

Indeed first write $`c=c_1 c_2`$, $`c_1\mid d`$, $`c_2\mid d'`$, $`(c_1,c_2)=1`$, using coprimality of the moduli. Then expand the coprimality indicator by $`\sum_{h\mid (d,d')}\mu(h)`$. We only need squarefree $`c,h`$, and they have primes above $`P`$. Write

```math
a=[h,c_1],\qquad b=[h,c_2]
```

for the resulting two divisors, using brackets for least common multiple. For each separated term, bound by Cauchy–Schwarz with weight $`L(c|T y|/4)`$ and use (6) for each factor with the tests multiplied by $`A_i,B_i`$ respectively. The $`a`$ factor before taking its square root is at most

```math
\begin{aligned}
  \mathcal M\,\frac{|\mathcal P_a|}{a^2}
    R\left(\frac D a,\frac{16 W}{a c^2}\right)
  &\le \mathcal M R(D,W)\,
    \frac{\rho(a)}{a^{2+\eta}}(1+16a/c^2),\\
  \rho(a)&=|\mathcal P_a|/a=\prod_{p\mid a}(1+1/p).
\end{aligned}
```

Use $`a,b\le h c`$ and $`ab=h^2 c/(c,h)`$, and write $`k=c/(c,h)`$. The two square roots multiplied together are bounded by

```math
17\mathcal M R(D,W)
  \frac{\rho(h)\rho(k)}{h^{1+\eta} k^{1+\eta/2}}.
```

At given $`h,k`$ each prime of $`h`$ has three choices (neither $`c_i`$, first, second) and each prime of $`k`$ two choices. The term $`hk=1`$ is precisely the requested sum. At $`hk>1`$ the Euler product for all choices with the displayed bounds is at most $`E_\eta(P)`$ after taking out the constant and $`\mathcal M R(D,W)`$, proving (8).

We will also use that after dropping the restrictions, the unrestricted $`c=1`$ sum is bounded in absolute value by

```math
16 C_*\,\mathcal M\, R(D,W). \tag{9}
```

This follows directly by (5) and Cauchy–Schwarz with $`L(|T y|/4)`$.

## 5. The negative dual term

Apply (3) to all coprime pairs in the interval, with the coefficient $`D^{-2}`$. On the original side, (4) gives (7) with $`K_{d,d'}=L`$. The bound (2) gives $`C_*\ll1`$. By (8) the sum is the numerator in (5) up to $`O(E_\eta(P)\mathcal M R(D,W))`$.

On the transformed side take

```math
T'=\frac W{D^2} T,\qquad
W'=\frac{D^4}W,\qquad
\lambda=\frac{D^2}{dd'}.
```

After pulling out $`-W/D^2`$, this side has the form (7) for $`T'`$ with kernel

```math
\lambda L(\lambda r)= L(r)
  + \big(\lambda L(\lambda r)-L(r)\big).
```

The first summand costs the error (8), then contributes with nonpositive sign after reinstating the prefactor. We have used

```math
\frac W{D^2} R(D,W')=R(D,W).
```

For the difference we have $`C_*\ll\delta`$. To verify this put $`d=D(1+\delta u)`$, $`d'=D(1+\delta v)`$ and use a fixed smooth cutoff on $`(-2,2)^2`$ equal to one on $`[0,1]^2`$. By (2) and the mean value theorem, the cutoff difference and its derivatives in $`u,v`$ through total order four are $`O(\delta L(r/4))`$. Its Fourier series of period four in each variable gives the representation, with summable decay by integration by parts. Thus (8) and (9) bound the difference after restoring the prefactor by

```math
O\!\left(\delta(1+E_\eta(P))\mathcal M R(D,W)\right).
```

Dividing through by $`R(D,W)`$ and taking the supremum yields absolute constants $`C_0,C_1`$ with

```math
\mathcal M\le C_0+C_1\big(\delta+E_\eta(P)\big)\mathcal M.
```

Here $`C_0`$ handles $`D\le2`$. Choose $`\delta`$ sufficiently small and then $`P`$ sufficiently large. We obtain $`\mathcal M\ll1`$ for every $`B`$, giving the desired bound in the restricted case.

## 6. All moduli

There is no restriction on the prime factors of the original $`d`$ now. In one short interval write $`d=s d_0`$ with $`s`$ supported on the primes at most $`P`$ and all prime factors of $`d_0`$ above $`P`$. Fix $`s`$. The sublattice argument of §3 applies with $`g=s`$ since the remaining moduli $`d_0`$ are permitted. Hence the square root of the numerator in (5) for this contribution is

```math
\ll \sqrt{R(D,W)}\frac{\sqrt{\rho(s)}}{s^{(1+\eta)/2}}.
```

Sum these bounds using the triangle inequality. The sum converges because it uses only finitely many primes. A bounded number of short intervals covers $`[D,2D]`$ with comparable normalizations throughout. The lower bound for $`L`$ in §2 now proves (1).

In particular for any $`\mathcal X\subset\mathbb Z^2_{\mathrm{prim}}`$ in the box with $`|\mathcal X|=M`$ and any phases or weights $`|b_y|\le1`$, Cauchy–Schwarz after choosing one phase per modulus gives

```math
\frac1D\sum_{D\le d\le2D}\left|\sum_{y\in\mathcal X} b_y f_d(y)\right|
  \ll_\eta D^{\eta/2}\sqrt{M(W/D+D)}. \tag{10}
```

## 7. Checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) uses the projective decomposition tests from the [composite-modulus calculation](../projective-composite/check.py). For the change of variables it checks 158,022 evaluations, 241 omitted directions and 756 fiber sums. It also checks 54,339 signed terms and 43,200 exact coprimality identities. In floating point it compares the two series for $`L`$ at 127 radii and checks the sign and scale of (3) in 68 examples. These diagnostics concern finite calculations and leave the estimates to independent review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
