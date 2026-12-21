# A further correction to the upper tail

[Main results and proof index](README.md)

Use [main §9](main.md#9-central-hits) throughout, in particular the same function $`F`$ and absolute raw cap. For $`1/2<\theta<1`$, put

```math
w=\frac{\theta}{1+\theta},\qquad
I(w,v)=\iint_{\substack{1-w-v<a,b<w\\v<a+b<1-v}}
  \frac{da\,db}{ab},\qquad
B(\theta)=\frac12\int_w^{1/2} I(w,v)\frac{dv}{v}.
```

**Proposition.** For every fixed $`1/2<\theta_0<1`$, the central weight where $`D>N^{2+\theta_0}`$ is at most

```math
\big(F(\theta_0)-B(\theta_0)+o(1)\big) N^2.
```

Here $`B(\theta)>0`$ throughout the open interval. The extra saving uses a necessary divisor of the residual displacement after removing the large prime.

## Proof

As in main §9 fix a pair with the absolute bound and take a sequence with $`\log_N R\to1+\theta`$, $`\theta_0\le\theta\le1`$. We may take $`\theta<1`$, since the original bound tends to zero at one. Measure exponents now on the scale $`\log_R`$, so the opposite prime $`p_c`$ has exponent

```math
v\in[w-o(1),1-w+o(1)].
```

The positive displacement $`d\le2R`$ is divisible by $`p_c`$, and $`d/p_c`$ must have a divisor $`|k|`$ of exponent between $`w-o(1)`$ and $`v+o(1)`$. Indeed $`|k|\le p_c N^{o(1)}`$ by the main theorem, and $`|k|\ge (D/(Nh))N^{-o(1)}`$ after small-displacement truncation, with $`h\le N^{1+o(1)}`$.

Consider $`d`$ divisible by distinct primes $`p,q,r`$ of exponents $`v,a,b`$ with

```math
w<v<1/2,\quad 1-w-v<a,b<w,\qquad v<a+b<1-v.
```

For now require a fixed small margin in all strict inequalities. The residual $`d/(pqr)`$ has exponent at most $`1-v-a-b+o(1)<1-w-v`$, so $`p`$ is the only possible prime in the required interval. Also $`q,r`$ are the unique unordered pair in the specified exponent range. But a divisor of $`d/p`$ with exponent at least $`w-o(1)`$ must contain $`q`$, since $`1-v-a<w`$, and likewise $`r`$. This would require exponent at least $`a+b>v`$. Thus these displacements are counted in the original upper bound but cannot contribute.

Counting multiples of each $`pqr`$ costs a relative error $`o(1)`$ uniformly by the margin in $`a+b<1-v`$. The reciprocal prime estimate on rectangular boxes, followed by approximation of this region, gives the excluded proportion tending to the corresponding triple integral with factor $`1/2`$ for the ordering of $`q,r`$. The diagonal costs $`o(1)`$. Letting the margin decrease to zero gives $`B(\theta)`$, and hence the pair bound $`F(\theta)-B(\theta)+o(1)`$. The integration region has positive volume. For example at any $`w<v<1/2`$, choose $`a,b`$ just below $`(1-v)/2`$, which lies strictly between $`1-w-v`$ and $`w`$ since $`2w+v>1`$.

Finally the corrected expression is decreasing. View $`F,B`$ as functions of $`w`$ using $`\theta=w/(1-w)`$. The derivative in main §9 yields

```math
F_w'=-\frac1w\left(\frac1{1-w}-\log\frac{1-w}w\right).
```

For fixed $`v`$ the region in $`I(w,v)`$ grows with $`w`$. Therefore for $`1/3<w_1<w_2<1/2`$,

```math
B(w_2)-B(w_1)\ \ge\
  -\frac12\int_{w_1}^{w_2} I(w_1,v)\frac{dv}{v}
\ \ge\ -\frac12\int_{w_1}^{w_2} I(v,v)\frac{dv}{v},
```

writing the arguments on this new scale.

For $`v\le3/8`$, $`I(v,v)\le \log^2(v/(1-2v))\le\log^2(3/2)`$. For $`v\ge3/8`$, retain only $`0<a,b<v,\ a+b>v`$, to get

```math
I(v,v)\le\int_0^1-\log(1-t)\frac{dt}{t}
  =\sum_{j\ge1}j^{-2}<2.
```

In both cases

```math
\tfrac12 I(v,v)<\frac1{1-v}-\log\frac{1-v}v
```

since the right side increases and its values at $`1/3,3/8`$ are $`3/2-\log 2,\ 8/5-\log(5/3)`$ respectively. Integrating proves strict decrease of $`F-B`$. This permits the uniform bound at $`\theta_0`$ and summation over at most $`N^2`$ pairs.
