# Averaging the progression steps before squaring

[Main results and proof index](README.md)

Use the [parameters](plane.md#2-parameters-and-fourier-formula) and the polynomials $`G_x`$ satisfying [the clipped-factor bounds](plane.md#3-proof-index) at one position. Suppress the position subscript. Write

```math
\mathcal B(\theta,u)=\frac1{IY}
\sum_{h\in\mathcal I}\sum_x e(hx\theta)G_x(h u),\qquad
A(u)=\frac1Y\sum_{h\in\mathcal I}W(h u)^2.
```

Here and below the short coordinates satisfy $`0<|x|\le I`$. We prove

```math
\frac{IY^2}{\sqrt J}
\int_{\ell(u)>Q_0}\int_{\mathbb T}
|\mathcal B(\theta,u)|^3\,d\theta\,du
  \ll H^{-2c}. \tag{6}
```

Hölder's inequality then handles the three positions of (1), including its subpower factor $`K^2`$.

## 1. Partition by rational approximation

Define

```math
\ell(u)=\min_{q\ge1}\max(q,YJ\|qu\|).
```

This is at most $`O(R_0)`$ by Dirichlet approximation with $`R_0=YD\asymp\sqrt{YJ}`$. On the range of (6) it exceeds $`Q_0`$. Partition this set into dyadic classes $`S_f`$ with

```math
\ell(u)\asymp R_0/f,\qquad
1\le f\ll R_0/Q_0.
```

For instance group $`\ell(u)>R_0/2`$ at $`f=1`$, then use $`R_0/(2f)<\ell(u)\le R_0/f`$ for $`f=2,4,\ldots`$. Each class is contained in the union of

```math
u=\gamma/q+w/(YJ),\quad (\gamma,q)=1,\quad
q\le C R_0/f,\quad |w|\le C R_0/(q f)
```

for an absolute $`C`$. In particular $`|S_f|\ll f^{-2}`$.

We use

```math
\int_{S_f} A(u)\,du\ll H^{2\rho+o(1)}/f. \tag{7}
```

To check it take the covering arcs above and split $`d=\gcd(q,h)`$ into dyadic intervals $`D_1\le d<2D_1`$. At a given arc the number of $`h`$ in this range is $`O(Y H^{o(1)}/D_1)`$ by divisibility and $`\tau(q)=H^{o(1)}`$. Thus one bound for this dyadic part is $`H^{o(1)}L/(D_1 f^2)`$ by $`W^2\le L H^{o(1)}`$ and the sum of the arc lengths.

For another bound let $`s=q/d`$ and $`a(s)`$ be the integral of $`W^2`$ in the union of the neighborhoods of primitive residues of denominator $`s`$ and radii $`5 C R_0/(f s J)`$. For fixed $`h,q`$ the centers of the arguments $`h u`$ run over these residues with multiplicity at most $`d`$ as $`\gamma`$ varies. The neighborhoods are disjoint at a fixed $`s`$ since $`R_0/J=o(1)`$. Thus the sum of the integrals of $`W(h u)^2`$ at this $`h,q`$ costs $`O(d H^{2\rho}a(s)/Y)`$ by the lower bound on $`|h|`$. There are $`O(Y/d)`$ such $`h`$, so including the normalization in $`A`$ gives total cost

```math
\ll \frac{D_1 H^{2\rho}}{Y}
\sum_{s\le C R_0/(f D_1)} a(s)
  \le H^{2\rho+o(1)}
  \left(\frac{D_1}Y+\frac1{f^2}\right).
```

Indeed in a dyadic range through $`S`$ the overlap is $`O(1+R_0 S/(f J))`$ by spacing $`1/S^2`$. The integral of $`W^2`$ is $`H^{o(1)}`$ and $`R_0^2\asymp YJ`$. Taking the smaller of the two estimates proves (7), since $`\min(L/(D_1 f^2),D_1/Y)\le1/f`$ by $`L\le Y`$.

Parseval in the short angle, with multiplicity $`H^{o(1)}`$ at each nonzero frequency $`hx`$, therefore gives

```math
\int_{\mathbb T}|\mathcal B(\theta,u)|^2d\theta\le
  \frac{H^{o(1)}}{IY} A(u),\qquad
\int_{S_f}\int_{\mathbb T}|\mathcal B|^2
  \le\frac{H^{2\rho+o(1)}}{IY f}. \tag{8}
```

## 2. Sampling two torus coordinates

Use the primes $`D\le b\le 2D`$, allowing at most $`m_*-1`$ of them to be omitted for $`m_*=\lceil4/\Delta\rceil`$. Denote this set by $`\mathcal P`$. It has size $`D H^{o(1)}`$ by the prime number theorem. Take integers $`-5Y\le s\le8Y`$ with $`(s,b)=1`$. Write $`\mathbb A_{s,b}`$ for summation over these pairs divided by $`Y|\mathcal P|`$, so its total mass is $`O(1)`$. For a trigonometric polynomial $`P(X,Z)`$ on $`\mathbb T^2`$ of degrees at most $`4J,4LJ`$ we have

```math
\int_{S_f}\mathbb A_{s,b}|P(su,-bu)|^2\,du
  \le H^{o(1)}f\,\|P\|_{L^2(\mathbb T^2)}^2. \tag{9}
```

Partition the two coordinates into rectangles of sides $`1/J,1/(LJ)`$. At any fixed $`s,b`$, the preimage of one rectangle has length $`O(1/(LJ b))`$. Indeed the second coordinate gives $`b`$ intervals of this length. At their centers the first coordinates have spacing $`1/b`$ by coprimality, and on each the variation of that coordinate is $`O(Y/(LJ b))=O(1/J)`$.

For a rectangle met by $`(su,-bu)`$ at $`u\in S_f`$ fix such $`s,b,u`$. For any other contributing $`s',b'`$ put $`m=b s'-b's`$. The common rectangle gives

```math
|m|\ll R_0,\qquad \|m u\|\ll D/J\ll1/R_0.
```

The number of such $`m`$ is $`O(f)`$. Consider the lattice of $`(m/R_0,R_0(m u-n))`$ with integral $`m,n`$. It has determinant one and shortest nonzero length $`\gg 1/f`$ by the definition of $`\ell(u)`$ and $`R_0^2\asymp YJ`$. In a fixed square if all points are collinear there are $`O(f)`$ possibilities. Otherwise triangulation using every point as a vertex bounds their number by a constant. For each $`m`$ the coprimality of $`s,b`$ fixes $`b'`$ modulo $`b`$, leaving boundedly many choices of $`b',s'`$.

Thus the measure on the left of (9) gives each rectangle mass at most

```math
\frac{H^{o(1)} f}{Y D^2 L J}\ll\frac{H^{o(1)} f}{LJ^2}.
```

Use [rectangular sampling](../dense-boxes/fourier.md#1-sampling-and-rational-boxes) on the displayed mesh, subdividing by a fixed factor if necessary. This proves (9).

## 3. An off-diagonal calculation on two independent circles

For $`1\le j,j'\le L`$, write $`d=j-j'`$. Fix $`\lambda\in\mathbb T`$ and put

```math
P_{p,n}(X,Z)=
  \sum_{\substack{x-x'=p,\;jx-j'x'=n\\1\le j,j'\le L,\ j\ne j'}}
e(d\lambda)G_x(X+j Z)\overline{G_{x'}(X+j' Z)}.
```

Then uniformly in $`\lambda`$

```math
\sum_{p,n}\|P_{p,n}\|_2^2\le I^2 L^2 H^{o(1)}. \tag{10}
```

Write $`g_{x,m}=\widehat G_x(m)`$. We have $`\sum_{x,m}|g_{x,m}|^2\le I H^{o(1)}`$ and $`\sum_x\sup_m |g_{x,m}|^2\le (I/L)H^{o(1)}`$. Group terms by their four indices

```math
p=x-x',\quad q=m-m',\quad
n=d x+j'p,\quad l=d m+j'q.
```

The squared norms on the left are obtained by summing the squared absolute values of the grouped coefficients $`e(d\lambda)g_{x,m}\overline{g_{x',m'}}`$ after addition within each group.

First suppose $`p l-q n\ne0`$. Then $`d\mid p l-q n`$, leaving at most $`H^{o(1)}`$ possible $`d`$ since the indices are polynomial in $`H`$. For fixed $`d`$, the two congruences on $`j'`$ give at most

```math
1+ L\gcd(d,p,q)/|d|
```

choices, each determining $`x,m,x',m'`$. Apply Cauchy–Schwarz first over $`d`$ and then over $`j'`$ with these respective losses. Sum the squared products in the original order. At each fixed $`x,m,x',m'`$ the total multiplicity factor after summing over $`j,j'`$ is at most

```math
H^{o(1)}\sum_{1\le |d|<L} L(1+L\gcd(d,p,q)/|d|)\le L^2 H^{o(1)}
```

by summing the divisors of $`\gcd(p,q)>0`$. This gives the required bound for these indices.

When $`p l-q n=0`$, $`x m'=x' m`$ by $`d\ne0`$. If $`(p,q)\ne(0,0)`$ the number of terms in the group is at most $`L H^{o(1)}`$ by summing the last $`j'`$ bound over $`d`$. When $`(p,q)=(0,0)`$ we have $`n=d x\ne0`$, so the same number bound follows by counting divisors of $`n`$ and then the $`L`$ choices of $`j'`$. Apply Cauchy–Schwarz with this loss. Since $`m'`$ is determined by $`x,x',m`$, the total cost here is at most

```math
L^3 H^{o(1)}
  \left(\sum_{x,m}|g_{x,m}|^2\right)
  \left(\sum_{x'}\sup_{m'}|g_{x',m'}|^2\right)
  \le I^2 L^2 H^{o(1)}.
```

This proves (10).

## 4. Averaging at a fixed modulation

With $`\mathbb A_{s,b}`$ as in §2 write

```math
U_{s,b}(\theta,u;\lambda)=
  \frac1{I L}\sum_{j=1}^L\sum_x
e(j\lambda+(s-j b)x\theta)\,G_x((s-j b)u).
```

The terms $`j\ne j'`$ in $`\mathbb A_{s,b}|U_{s,b}|^2`$ give

```math
\mathcal E(\theta,u;\lambda)=
  \frac1{I^2L^2}\mathbb A_{s,b}\sum_{p,n}
e((s p-b n)\theta)P_{p,n}(su,-bu).
```

At a fixed integer frequency $`a`$ of $`\theta`$ we have

```math
\mathbb A_{s,b}\#\{(p,n):sp-bn=a,\;P_{p,n}\not\equiv0\}
  \le (I/D)H^{o(1)}. \tag{11}
```

Indeed when $`b\nmid a`$, each of the $`O(I)`$ choices of $`p`$ either is impossible or fixes $`s\bmod b`$ since $`b`$ is prime. There are $`O(Y/b)`$ such $`s`$, and $`n`$ is then determined. For nonzero $`a`$ only $`H^{o(1)}`$ primes divide $`a`$ among those considered, since a frequency in the sum has polynomial size. Even counting $`O(I)`$ choices for each $`s`$ at these primes suffices after averaging. If $`a=0`$ then $`b\mid p`$ since $`s`$ is coprime to $`b`$, and $`p`$ cannot be zero since $`p=0`$ gives $`n=d x\ne0`$. This leaves $`O(I/b)`$ possible $`p`$.

Parseval in $`\theta`$ and Cauchy–Schwarz on the representations of each frequency now give

```math
\begin{aligned}
  \int_{S_f}\int_{\mathbb T}|\mathcal E|^2
  &\le\frac{(I/D)H^{o(1)}}{I^4 L^4}
    \sum_{p,n}\int_{S_f}\mathbb A_{s,b}|P_{p,n}(su,-bu)|^2\,du\\
  &\le \frac{H^{o(1)} f}{I D L^2}.
\end{aligned} \tag{12}
```

Here (9) applies at degrees $`4J,4LJ`$ before using (10). The saving $`1/D`$ comes from using (11) **before** the sampling argument.

We will use this bound also for $`1\le j\le L'\le L`$ with normalization $`1/(I L')`$ in $`U_{s,b}`$. The upper bound (12) increases by at most $`(L/L')^4`$, since all counting and degree bounds above hold with a shortened $`j`$ range. Restricting $`s,b`$ to any subset independent of $`\theta,u`$ with unchanged normalization in $`\mathbb A_{s,b}`$ is also allowed by the same proof.

## 5. Restriction to the multiplier interval

Put $`L'=\lfloor r^2 L/20\rfloor`$. Let

```math
A_0(u)=\frac1Y\sum_{r^2Y/4\le |h|\le 6Y} W(h u)^2.
```

This dominates $`A`$. We use

```math
\int_{\mathfrak m} A_0^2\le
  H^{4\rho+o(1)}\left(1+\sqrt{\frac{LJ}{YQ}}\right).
```

Indeed [the pair estimate](tail.md#1-a-pair-estimate) applies on this enlarged range with only fixed changes to its constants. The function $`W^2`$ is admissible there by sampling at degree $`2J`$ and $`\sum_x\|G_x\|_2^2\le I H^{o(1)}`$.

We derive the pointwise inequality

```math
|\mathcal B(\theta,u)|^2\le H^{o(1)}
  \left(\frac{A_0(u)}{L'}+\mathcal R(\theta,u)\right),
  \qquad \int_{S_f}\int_{\mathbb T}\mathcal R^2
  \le \frac{H^{8\rho+o(1)} f}{I D L^2} \tag{13}
```

with a nonnegative $`\mathcal R`$.

Choose an ordered tuple of $`m_*`$ distinct primes from $`[D,2D]`$ uniformly. Every $`h\in\mathcal I`$ misses at least one prime by $`D^{m_*}>5Y`$ for large $`H`$. Split the sum by the first prime missed, and average this identity over all tuples. For a given position and fixed preceding primes of product $`m`$ (possibly one), the current prime $`b`$ is uniform among all the others. The two additional conditions are $`m\mid h`$ and $`b\nmid h`$.

For each such $`b`$ write $`h=s-j b`$, averaging over $`1\le j\le L'`$. We have $`-5Y\le s\le8Y`$, and $`b\nmid h`$ becomes $`(s,b)=1`$. Use only $`s,b`$ admitting some $`1\le j\le L'`$ with $`s-jb\in\mathcal I`$. For these pairs **all** values $`s-j b`$ from the shortened block lie in the range for $`A_0`$ because the spread is at most $`2D L'\le r^2Y/10`$. The resulting block is $`U_{s,b}`$ with $`L'`$ replacing $`L`$, initially at zero modulation and with the two masks

```math
s-jb\in\mathcal I,\qquad s-j b\equiv0\bmod m.
```

The first mask cuts out an interval of $`j`$. Its Fourier representation on $`\mathbb T`$ has coefficient bounded by $`O(\min(L',1/\|\lambda\|))`$, an integrable envelope of mass $`O(\log(2L'))`$. The second mask selects one congruence class of $`j`$ modulo $`m`$ since $`(b,m)=1`$, so its representation uses frequencies $`a/m`$ with coefficients of magnitude $`1/m`$. Thus after taking absolute values the block is bounded by its unrestricted modulated absolute sums averaged against a common measure of mass $`H^{o(1)}`$. This measure, the convolution of the envelope and the uniform measure on these rational frequencies, is independent of $`s,b`$.

Cauchy–Schwarz over all these averages now bounds $`|\mathcal B|^2`$ up to $`H^{o(1)}`$ by averages of

```math
\mathbb A_{s,b}|U_{s,b}(\theta,u;\lambda)|^2
```

in the shortened range, with the stated restriction on $`s,b`$. The diagonal $`j=j'`$ costs $`O(A_0(u)/L')`$ because the square of the sum in $`x`$ divided by $`I^2`$ is at most $`2 W((s-j b)u)^2`$, and at each fixed $`j,b`$ each $`h`$ comes from just one $`s`$. For the other terms use the average of their absolute values **after** $`\mathbb A_{s,b}`$, as $`\mathcal R`$. The extension of (12) and the triangle inequality give (13).

## 6. The cubic estimate

Where the first term on the right of (13) dominates, use

```math
|\mathcal B|^3\le H^{o(1)}|\mathcal B|^2\sqrt{A_0/L'}.
```

On $`\mathfrak m`$, by (8), $`\int_{\mathbb T} A_0\le H^{o(1)}`$, and the squared integral bound in §5, the cost in (6) is at most

```math
\begin{aligned}
  &\frac{Y H^{o(1)}}{\sqrt{J L'}}
    \int_{\mathfrak m} A_0^{3/2}\,du
    \ll \frac{Y H^{3\rho+o(1)}}{\sqrt{JL}}
    \left(1+\sqrt{\frac{LJ}{YQ}}\right)^{1/2}\\
  &\qquad \ll H^{3\rho+o(1)}(Y/J)^{1/8}.
\end{aligned}
```

For the last step use $`Y\le Q`$ and $`L\asymp\sqrt{Y^3/J}`$.

On $`Q_0<\ell(u)\le Q`$ use the [repetition bound](rational.md#1-repetitions) on a band $`U/2<\ell(u)\le U`$ there. Since $`W^2`$ is admissible,

```math
A_0(u)\le H^{o(1)} J(Y^{-1}+U^{-1}).
```

Equation (7) also holds with $`A_0`$ and on these bands with $`f=R_0/U`$, since its proof only uses the fixed cutoff constants in the multiplier interval and the upper bound $`\ell(u)\le U`$. Consequently

```math
\int_{U/2<\ell\le U} A_0^{3/2}
  \le H^{2\rho+o(1)}(U/Y+\sqrt{U/Y})
  \le H^{2\rho+\xi+o(1)}. \tag{19}
```

The same estimate holds on a truncated band. Multiplication by $`Y/\sqrt{JL'}\ll H^\rho(Y/J)^{1/4}`$ gives a saving of more than $`H^{-2c}`$ since $`J/Y\ge H^\Delta`$ and $`\xi=\Delta/100`$. This finishes the first case on the whole range.

Where the second term of (13) dominates, bound $`|\mathcal B|^3`$ by $`H^{o(1)}|\mathcal B|\mathcal R`$. On each $`S_f`$, Cauchy–Schwarz with (8), (13) gives cost at most

```math
\frac{IY^2}{\sqrt J}\,
  \frac{H^{\rho+o(1)}}{\sqrt{IY f}}\,
  \frac{H^{4\rho+o(1)}\sqrt f}{\sqrt{I D}\, L}
  \ll H^{5\rho+o(1)}D^{-1/2}.
```

Here the power of $`f`$ cancels, and the factor $`Y^{3/2}/(L\sqrt J)`$ is bounded. Both bounds save more than $`H^{-2c}`$ even after summing over the dyadic classes. This proves (6).
