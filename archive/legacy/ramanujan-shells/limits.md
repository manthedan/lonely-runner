# Limitations of the large sieve

[Positive-frequency bound](README.md)

The full bound

```math
\sum_{1\le n\le H}\left|\sum_{q\le Q}z_q c_q(n)\right|^2
  \ll H\sum_{q\le Q}\varphi(q)|z_q|^2 \tag{1}
```

cannot hold uniformly merely assuming that $`H/Q\to\infty`$. It can even fail along a sequence with $`H/Q\ge(\log H)^B`$, for any fixed $`B>0`$.

## A single large row

We use only the elementary bounds of [§1](README.md#1-smooth-integers-and-their-transform). For $`Y`$ large, choose an absolute integer $`A>1`$ sufficiently large and put

```math
\mathcal P=\{p:Y<p\le Y^A\},\qquad h=\prod_{p\in\mathcal P}p.
```

We have

```math
0<c\le\sum_{p\in\mathcal P}1/p\le C,\qquad
\varphi(h)\gg h,\qquad \log h\ll Y^A. \tag{2}
```

Indeed the product of $`(1-1/p)^{-1}`$ up to $`x`$ lies between $`\log x`$ and $`C_0\log x`$. The product on $`\mathcal P`$ is therefore between $`A/C_0`$ and $`C_0 A`$, and its logarithm is the prime reciprocal sum up to an error tending to zero. Use the first estimate of (2) of the main proof for $`\log h`$.

Choose an integer $`k> A B+2`$ and $`H=h`$, $`Q=\lfloor h/Y^{k-1}\rfloor`$. Then $`Q\to\infty`$ and $`H/Q\ge(\log H)^B`$ eventually. For $`P`$ a product of $`k`$ distinct primes in $`\mathcal P`$, put $`d=h/P`$. For each squarefree $`r\le Y`$ the modulus $`q=d r`$ satisfies $`q\le Q`$. All these moduli are distinct, and

```math
\frac{|c_q(h)|^2}{\varphi(q)}
  =\frac{\varphi(d)}{\varphi(r)}
  =\frac{\varphi(h)}{\varphi(P)\varphi(r)}.
```

The sum of $`1/\varphi(P)`$ over these $`P`$ is bounded below by a positive constant depending on $`k`$. For example, expand $`(\sum_{p\in\mathcal P}1/p)^k`$, discard repeated primes at a cost $`O_k(\sum_{p>Y}1/p^2)`$ by (2), and divide by $`k!`$. Also $`\sum_{r\le Y}\mu(r)^2/\varphi(r)\gg\log Y`$, as follows from the unique decomposition into a square and a squarefree number. Thus

```math
\sum_{q\le Q}\frac{|c_q(h)|^2}{\varphi(q)}\gg_k H\log Y.
```

Take $`z_q=c_q(h)/\varphi(q)`$ in (1) and keep just the row $`n=h`$. The ratio of the two sides without the implied constant is at least a positive constant times $`\log Y`$. This also shows that the power-gap constant in the main theorem cannot be bounded as the gap exponent tends to zero. The exact transition for more rapidly growing subpower gaps is left open.

## The origin and translations

At $`n=0`$ we have $`c_q(0)=\varphi(q)`$. Taking $`z_q=1`$ gives a ratio at least $`H^{-1}\sum_{q\le Q}\varphi(q)\gg Q^2/H`$. For the last estimate, the proportion of pairs in $`[1,Q]^2`$ sharing any prime divisor is bounded above by $`\sum_{m\ge2}1/m^2<1`$, and one may order the remaining pairs. The ratio can grow even when $`Q\le H^{1-\delta}`$ for fixed $`0<\delta<1/2`$. Translating an interval to contain a common multiple of all $`q\le Q`$ has the same effect.
