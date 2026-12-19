# Small shared overlap on polynomial images

[Main results and proof index](README.md)

Here $`N`$ is the original budget and $`S,R`$ are arbitrary disjoint sets of positive integer speeds with $`|S|+|R|\le N`$. Assume $`Q`$ divides every label in $`S`$. Use $`C(S,R)`$ and $`q_w=Q/\gcd(Q,w)`$ from [the finite comparison](README.md). No coverage hypothesis or speed bound is needed.

**Proposition.** Fix $`A\ge1`$ and positive integers $`d,k`$. Suppose $`S`$ is in the image of

```math
f:[L_1]\times\cdots\times[L_k]\longrightarrow\mathbb Z,
  \qquad \prod_i L_i\le A N,
```

where $`[L]=\{1,\ldots,L\}`$ and $`f`$ is an integer-coefficient polynomial of total degree at most $`d`$. Repeated representations and unused image points are allowed. If $`q_w\ge D\ge2`$ on $`R`$, then for some $`c_k>0`$,

```math
C(S,R)\ll_{A,d,k}(\log D)^{-c_k}. \tag{12}
```

In particular when $`\delta=o(1)`$ and $`R`$ has no multiples of $`Q`$ the overlap is $`o(1)`$. Indeed $`q_w<D`$ holds for at most $`D\delta N`$ labels, at cost at most $`2D\delta`$ by the interval sum. Take $`D`$ to infinity sufficiently slowly. These conclusions allow bounded unions by subadditivity, and the qualitative conclusion permits approximation to within any prescribed fraction of $`N`$ labels.

## 1. A scale of reduced ratios

At each shared center $`z`$ choose $`v\in S,w\in R`$ giving the largest length within their respective sets. Take

```math
r=\frac{v}{\gcd(v,w)},\qquad s=\frac{w}{\gcd(v,w)}.
```

For $`n_v=vz`$, $`n_w=wz`$, we have $`r\mid n_v`$ and $`s\mid n_w`$. Also $`q_w\mid r`$ since $`Q\mid v`$ and $`v/w=r/s`$.

Fix a dyadic scale $`T\le\log r<2T`$ with $`T`$ sufficiently large. Centers with $`|\log(w/v)|>\sqrt T`$ cost at most $`2\exp(-\sqrt T)`$ on this scale by charging the shorter length to the longer one.

For a positive $`\alpha`$ to be specified, freeze all variables in the box with $`L_i<T^\alpha`$. This gives at most $`T^{k\alpha}`$ layers. Choose a single representing tuple for each label and use its layer. Discard layers with identically zero polynomial since they give no positive labels. On each other layer divide the polynomial by the positive gcd $`g`$ of all its coefficients to obtain $`F`$. Put $`J=\operatorname{lcm}(Q,g)`$, so that for every chosen $`v`$ on the layer

```math
v=J a,\quad a\mid F(\text{tuple of }v),\qquad
  \frac{w}{J}=\frac{b'}{q'}\quad\text{in lowest terms}.
```

Here $`q'=J/\gcd(J,w)`$ depends just on the layer and $`w`$. We have the exact identity

```math
r=q'\frac{a}{\gcd(a,b')}. \tag{13}
```

Indeed the common divisor of $`a q'`$ and $`b'`$ is $`\gcd(a,b')`$.

## 2. Bounding the extra factor

For each prime $`p`$, the polynomial $`F`$ on each layer is nonzero modulo $`p`$. A uniform tuple on that layer gives a zero with probability at most

```math
d(1/p+T^{-\alpha}).
```

Indeed each remaining variable has no residue with probability greater than $`1/p+T^{-\alpha}`$. Induct on the number of variables, separating the vanishing of the leading coefficient in the last variable from the root bound in that variable. When the last degree is $`j`$, the leading coefficient has total degree at most $`d-j`$. The case of a constant $`F`$ is immediate. By summing the tuple counts on the layers, the number of chosen labels with $`p\mid a`$ is at most $`A N d(1/p+T^{-\alpha})`$.

Charge a center to the length of the interval at $`v`$ if $`\gcd(n_v,a)`$ has some prime factor in $`(T,e^{2T}]`$. For each fixed $`v,p`$ with $`p\mid a`$ the fraction of such numerators divisible by $`p`$ is $`1/p`$. Thus the charge over all layers is at most

```math
2Ad\sum_{T<p\le e^{2T}}(1/p+T^{-\alpha})/p
  \ll_{A,d} T^{-1}+T^{-\alpha}\log T.
```

We used $`\sum_{p\le x}1/p\ll 1+\log\log x`$ for $`x\ge2`$, for example by partial summation of the elementary Chebyshev bound.

For $`p\le T`$, the contribution of these primes to $`\log\gcd(n_v,a)`$ has mean at most $`\sum_{p\le T}(\log p)/(p-1)\ll \log T`$, separately for every $`v`$. This uses uniform $`n_v\bmod v`$ and $`a\mid v`$. The centers where it exceeds $`\sqrt T`$ therefore cost $`\ll(\log T)/\sqrt T`$. On the remaining centers, (13), $`r\mid n_v`$, and $`r<e^{2T}`$ yield

```math
0\le\log(r/q')\le\sqrt T.
```

## 3. Thin divisor windows at the other label

Fix $`w`$ and a layer. The remaining centers have $`s\mid n_w`$ with

```math
|\log s-\log q'|\le 2\sqrt T,\qquad T-\sqrt T\le\log q'\le2T.
```

Also $`s\mid w`$, so the probability for uniform $`n_w\bmod w`$ of having such a divisor is bounded by the corresponding unrestricted probability for uniform residues at all finite moduli.

Write $`\gamma=1-(1+\log\log2)/\log2>0`$. For $`Y=q'\exp(-2\sqrt T)`$ the window just displayed is $`[Y,Y^{1+\Delta}]`$ with $`\Delta=4\sqrt T/\log Y\asymp1/\sqrt T`$. The [thin divisor estimate](../projection-cuts/window.md#1-probability-of-a-divisor-in-a-thin-window) bounds the probability by $`O(T^{-\gamma/3})`$ for large $`T`$, taking its loss parameter $`\gamma/3`$. Sum over at most $`T^{k\alpha}`$ layers. Charging to $`w`$ now gives cost $`\ll T^{k\alpha-\gamma/3}`$ after summing over $`w`$.

Take $`\alpha=\gamma/(3(k+1))`$. All costs on this scale sum to $`O_{A,d,k}(T^{-\alpha}\log T)`$. Summing over dyadic $`T>(\log D)/2`$ proves (12), for example with $`c_k=\alpha/2`$. Bounded $`D`$ are covered by $`C(S,R)\le2`$.
