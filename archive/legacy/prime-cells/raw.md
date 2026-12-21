# Central hits and the upper tail

[Main results and proof index](README.md)

Use the ordered triples and weights of the [raw surplus proposition](../triple-heights/central.md), in the setting of the [application](README.md). Fix $`1/2<\theta_0<1`$ and put

```math
A=A(\theta)=\frac{1+2\theta}{3},\qquad R_0=1+\theta,\qquad
F_*(\theta)=\log(1/A)-
  \frac12\int_A^{R_0-A}\log\!\left(\frac{R_0-v}{A}\right)\frac{dv}{v}.
```

The central weight where $`D>N^{2+\theta_0}`$ is at most

```math
\big(F_*(\theta_0)+o(1)\big)N^2.
```

## 1. From individual hits to the opposite divisor bounds

We recall the reduction in [the one-prime theorem, §9](../high-primes/main.md#9-central-hits). Write $`M=\max(x,y,z)`$, $`G=\gcd(x,y,z)`$, $`D=M/G`$ and $`h=\max(|a|,|b|,|c|)`$. A shortest relation is primitive and the construction gives nonzero coefficients and $`N^{\kappa/2-o(1)}\le h\le C_1N`$ for an absolute constant $`C_1`$. It gives $`D/H=N^{o(1)}`$ at every pair, where at $`x,y`$ we write

```math
H=\frac{\max(x,y)}{\gcd(x,y)},\qquad R=H/N,\qquad u=\gcd(x,y)/G.
```

Since $`D/H=uM/\max(x,y)`$, each pair gcd is $`G N^{o(1)}`$ and the two largest speeds agree up to a subpower factor.

For a central hit with numerators $`m_x,m_y,m_z`$ the determinant identity gives

```math
\frac{(x,y,z)}{G}\times(m_x,m_y,m_z)=k(a,b,c),\qquad
1\le |k|\le\frac{2D}{Nh}.
```

Here the parenthesized triples denote vectors and $`k`$ is an integer by primitivity of the relation. We have $`u\mid c`$ since $`\gcd(u,z/G)=1`$. The positive displacement at the first and second positions is

```math
d=\frac{|x m_y-y m_x|}{\gcd(x,y)}
  =\frac{|k||c|}{u},\qquad 1\le d\le 2R.
```

For **any** restriction of individual central hits, the weight at this fixed pair is bounded by the number of possible positive displacements divided by $`2R`$. The two signs have already been counted. This absolute bound holds also at the first and third positions. At the remaining pair it holds with an extra factor $`K=N^{o(1)}`$, where $`K\ge1`$.

At each of the three pairs discard hits with $`d<RN^{-\epsilon}`$. Taking $`\epsilon\to0`$ slowly enough that $`KN^{-\epsilon}\to0`$ costs $`o(N^2)`$ in total. The remaining hits satisfy

```math
|c|\ge hN^{-\epsilon}\frac{\max(x,y)}{2M}
```

and the analogous bounds at the other pairs, so all three absolute coefficients equal $`hN^{o(1)}`$.

For a positive integer $`n`$, if $`n\mid c`$ then $`n/\gcd(n,u)\mid d`$. With $`u\le U=N^{o(1)}`$, the number of possible displacements is at most

```math
\frac{2R}{n}\sum_{1\le u\le U}\gcd(n,u)\le \frac{2R}{n}U^2.
```

This gives the opposite divisor bound $`KU^2/n`$ even at the third pair. Summing the surviving hit contributions for each ordered triple gives one aggregate weight $`w\le1/h`$. The hypotheses for the pairing arguments now hold with any fixed positive lower height exponent below $`\kappa/2`$.

## 2. A prime in each coefficient

Pass to a large family with limiting exponents as in [the iteration](iteration.md). In the range $`\mu>5/2`$ the one-prime theorem gives $`|i|=p_i s_i`$, $`\gamma_i=[s_i]\le L=2\alpha+1-\mu`$, $`\pi_i=[p_i]=\alpha-\gamma_i`$ for $`i=a,b,c`$. In particular $`\mu\le2\alpha+1\le3`$. We claim

```math
\pi_i\ge 2\mu/3-1>2/3
```

for every coefficient.

If all cofactor exponents are positive, [Proposition 2](determinants.md) gives $`\gamma_i\le L/2`$. Hence $`\pi_i\ge\alpha-L/2=(\mu-1)/2=2\mu/3-1+(3-\mu)/6`$ and the last summand is nonnegative. If at least one cofactor exponent vanishes, [cofactor comparison](iteration.md) gives $`\gamma_i\le\min(L,1-\alpha)`$, so

```math
\pi_i\ge\max(\mu-1-\alpha,2\alpha-1)\ge
  \frac{2(\mu-1-\alpha)+(2\alpha-1)}{3}=2\mu/3-1.
```

A violation by any fixed margin on a large family with $`\mu>5/2+\delta`$ for fixed $`\delta>0`$ would persist on a subsequence with limiting exponents. Thus we get the uniform version with an $`o(1)`$ loss in the exponent after deleting $`o(N^2)`$ weight, taking the margin to zero sufficiently slowly.

## 3. Counting displacements

Apply §2 with $`\delta=\theta_0-1/2`$ and use the first and second positions throughout. Consider a sequence of contributing pairs $`x,y`$ with $`\log_N H\to2+\theta`$. Since $`D/H=N^{o(1)}`$, the limiting $`\theta`$ lies in $`[\theta_0,1]`$ and $`2R=N^{R_0+o(1)}`$. The lower prime exponent from §2 is $`2(2+\theta)/3-1=A`$. At each retained hit $`p_c>u`$ for large $`N`$, so $`p_c`$ divides $`d`$.

Enlarge the set of candidate primes to **all** primes with exponents in a common interval $`[A-o(1),1+o(1)]`$ containing the observed exponents. Count integers up to $`2R`$ divisible by some prime in this interval. No integer in this range has three such prime factors since $`3A-R_0=\theta>0`$. The count therefore equals the sum of the single divisibility counts less the sum over unordered pairs of distinct primes.

Divide by $`2R`$. The single counts have sum at most $`\log(1/A)+o(1)`$ by [Mertens' reciprocal prime estimate, Theorem 18.3](https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf#page=1), using fixed nearby endpoints and then taking limits. For the subtracted sum, take two distinct primes $`p,q`$ with exponents $`v,w>A+\epsilon`$ and $`v+w<R_0-\epsilon`$ for fixed $`\epsilon>0`$. Both exponents are below one since $`R_0-A=(2+\theta)/3\le1`$. All primes in this region are included in the enlarged count. Uniformly there,

```math
\frac{\lfloor 2R/(pq)\rfloor}{2R}=\frac{1+O(N^{-\epsilon+o(1)})}{pq}.
```

On fixed rectangles inside this region the reciprocal weights converge to the integral of $`dv\,dw/(vw)`$ by the same one-dimensional estimate. Approximate the region from inside by rectangles, omit the diagonal at cost $`o(1)`$ by summing $`1/p^2`$, and let $`\epsilon`$ decrease to zero. Dividing by two for unordered pairs gives a lower bound on the limiting subtracted sum of

```math
\frac12\int_A^{R_0-A}\log\!\left(\frac{R_0-v}{A}\right)\frac{dv}{v}.
```

This proves the upper bound $`F_*(\theta)+o(1)`$ at the pair. At $`\theta=1`$ both terms vanish.

For $`1/2<\theta<1`$, differentiation gives

```math
F_*'(\theta)=-A'/A+(A'/A-1/R_0)\log((R_0-A)/A)<0,
```

since $`1\le(R_0-A)/A\le5/4`$. Every sequence of contributing pairs has a subsequence with a limiting $`\theta`$ as above. The estimate $`F_*(\theta_0)+o(1)`$ thus holds uniformly. Apply the absolute displacement bound from §1, sum over at most $`N^2`$ ordered pairs and restore the negligible deletions. This proves the asserted upper tail.
