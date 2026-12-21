# A divisor bound away from one rational direction

[Main results and proof index](README.md)

Fix an integer $`G>0`$, a real angle $`\theta`$ and a parameter $`0<\rho<1/2`$. For positive integer speeds $`w`$ write

```math
\frac wG=\frac{a_w}{e_w}\quad\text{in lowest terms},
  \qquad n_w=\operatorname{round}(w\theta).
```

Consider any list $`\mathcal W`$ of at most $`N`$ distinct such speeds satisfying

```math
w\le AG,\qquad |w\theta-n_w|\le\rho.
```

Take $`1\le A\le N^C`$ for fixed $`C`$, and let $`L\to\infty`$ with $`A\rho\le NL`$. There is no upper bound on $`G`$.

**Lemma.** There is a rational $`r`$, depending only on $`A,\rho,G,\theta`$, for which

```math
\#\{w\in\mathcal W:wr\ne n_w,\ e_w\le L^2\}\ll A\rho L^6, \tag{1}
```

and for every fixed $`\gamma>0`$,

```math
\frac1N\sum_{\substack{w\in\mathcal W:\ wr\ne n_w\\ e_w>L^2}}
\Pr_{n\bmod w}\big(\gcd(n,a_w)>e_w^\gamma\big)=o(1). \tag{2}
```

Here $`n`$ is uniform over the numerators of the centers of $`w`$ and is unrelated to $`n_w`$. All parameters except $`C,\gamma`$ may vary with $`N`$.

The distinction in (2) matters for a thin strip of integer points. Along its shortest direction every first coordinate can share the same large factor. Away from this direction, primes dividing that factor can be counted using the second coordinate in a lattice basis.

## 1. Two coordinates in the strip

Use the maximum norm after applying the linear map

```math
(a,t)\longmapsto
  \left(\frac aA,\frac{aG\theta-t}{\rho}\right).
```

Its absolute determinant is $`1/(A\rho)`$. Take a shortest nonzero integer vector $`u=(u_1,u_2)`$ in this norm, of length $`\lambda`$. It is primitive, and $`u_1\ne0`$ since $`(1,\operatorname{round}(G\theta))`$ is shorter than every nonzero vertical vector. Choose

```math
r=\frac{u_2}{G u_1}.
```

Complete $`u`$ to an integer basis $`u,v`$ of determinant one. In the transformed coordinates, choose a coordinate where the image of $`u`$ has magnitude $`\lambda`$. By adding a multiple of $`u`$ to $`v`$, make the same coordinate of the image of $`v`$ at most $`\lambda/2`$ in magnitude. The other coordinate has magnitude at most

```math
\lambda/2+1/(A\rho\lambda)
```

by the determinant. Minimality gives $`A\rho\lambda^2\le2`$.

Every vector $`x u+y v`$ of norm at most $`T`$ satisfies

```math
|y|\le Y=2A\rho\lambda T,\qquad
|x|\le T/\lambda+|y|/2\le X=3T/\lambda. \tag{3}
```

The first bound follows by taking the determinant with $`u`$ and the second by using its chosen coordinate. In particular $`Y\le4X/3`$ and $`XY=6A\rho T^2`$.

The integer vector $`(a_w,e_w n_w)`$ has norm at most $`e_w`$. Its second basis coordinate $`y`$ vanishes exactly when $`wr=n_w`$. With $`T=L^2`$, the number of vectors with $`y\ne0`$ is $`O(XY)`$, since $`Y\ge1`$ and $`X\ge 3/4`$ whenever there is one. Each vector gives at most $`T`$ speeds by specifying $`e_w`$. This proves (1).

## 2. Averages of reciprocals of large primes

Put $`J=\exp((\log\log N)^2)`$, for large $`N`$. For $`L^2\le E<J`$, take the group $`E\le e_w<E^2`$ with $`wr\ne n_w`$. Use (3) with $`T=E^2`$, so

```math
XY\le6NL E^4,\qquad a_w=u_1x+v_1y,\qquad y\ne0.
```

Put $`R=(\log E)^2`$. For any fixed $`\eta>0`$, the number of speeds in this group with

```math
\sum_{\substack{p\mid a_w\\p>R}}\frac1p>\eta \tag{4}
```

is

```math
O\big(N^{1/2}+NE^7\exp(-\eta R/2)\big), \tag{5}
```

where $`p`$ denotes a prime.

If $`X<N^{1/5}`$, the group has size $`O(E^2XY)=O(N^{1/2})`$ since $`Y\le4X/3`$ and $`E=N^{o(1)}`$. Assume $`X\ge N^{1/5}`$ and $`Y\ge1`$. We need only primes in $`(R,P]`$ for $`P=(\log N)^2`$. Larger primes contribute $`o(1)`$ uniformly to (4), since $`a_w\le A E^2\le N^{C+1}`$.

For $`p\mid u_1`$ the condition $`p\mid a_w`$ is equivalent to $`p\mid y`$, by $`\gcd(u_1,v_1)=1`$. Put $`c_p=\exp(R/p)-1\ll R/p`$ for $`p>R`$. The sum over $`0<|y|\le Y`$ of

```math
\prod_{\substack{R<p\le P\\p\mid u_1}}
(1+c_p\mathbf1_{p\mid y})
```

is at most $`2Y\prod_{p>R}(1+c_p/p)\ll Y`$. Indeed expand the product and count multiples of the squarefree product of primes in each term. The product bound uses $`\sum_{p>R}R/p^2=O(1)`$.

For the other primes, fix $`y`$ and sum over $`|x|\le X`$ the product

```math
\prod_{\substack{R<p\le P\\p\nmid u_1}}
(1+c_p\mathbf1_{p\mid u_1x+v_1y}).
```

Each term in the expansion with product of primes $`d`$ requires one residue of $`x\bmod d`$, giving at most $`2X/d+1`$ choices. The resulting bound is

```math
2X\prod_{p>R}(1+c_p/p)+\prod_{R<p\le P}(1+c_p)\ll X.
```

In fact the second product is at most $`\exp(O(R\log P))=N^{o(1)}`$, since $`R\le(\log\log N)^4`$. This calculation uses no size bound on $`u_1,v_1`$.

Multiplying the two products at each pair $`(x,y)`$ and summing gives $`O(XY)`$. At any vector from (4) the product exceeds $`\exp(\eta R/2)`$ eventually. Allowing at most $`E^2`$ speeds per vector proves (5), since $`L\le E`$.

## 3. The random center

Take the groups of §2 starting at $`E=L^2`$ and repeatedly squaring $`E`$ while $`E<J`$. These groups cover all $`L^2<e_w<J`$, and there are $`O(\log\log N)`$ groups. The bound (5) sums to $`o(N)`$ for each $`\eta>0`$, since $`\log E`$ doubles and starts at a quantity tending to infinity.

The integer $`a_w`$ divides $`w`$. For uniform $`n\bmod w`$, the expected contribution of primes up to $`R`$ to $`\log\gcd(n,a_w)`$ is at most

```math
\sum_{p\le R}\frac{\log p}{p-1}\ll\log(2R)
```

by the elementary Chebyshev estimate. For speeds outside (4), the probability that any larger prime contributes is at most $`\eta`$. Thus in the groups just considered the probability in (2), outside $`o(N)`$ exceptions, is at most

```math
\eta+O\left(\frac{\log(2R)}{\gamma\log E}\right)
  =\eta+o(1).
```

For $`e_w\ge J`$ use instead $`R_w=(\log(N e_w))^2`$. Since $`a_w\le N^C e_w`$, the reciprocal sum above $`R_w`$ is $`O_C(1/\log(N e_w))`$. The small-prime estimate gives probability $`O(\log(2R_w)/(\gamma\log e_w))=o(1)`$ uniformly by the choice of $`J`$. This includes arbitrarily large $`e_w`$. Letting $`\eta`$ tend to zero proves (2).
