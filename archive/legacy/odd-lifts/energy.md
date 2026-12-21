# Removing every label with many additive representations

[Main theorem](README.md#1-statement)

Use the assumptions of Theorem 1. Write

```math
r(v)=\#\{(x,y,z)\in V^3:x+y-z=v\},\qquad
U=\{v\in V:r(v)<N^2 H^{-\tau}\}.
```

Let $`T_U(t)`$ have the same meaning as $`T(t)`$ with the label set restricted to $`U`$, deleting the new most populated center.

**Corollary 3.** For some fixed $`\tau>0`$ depending only on $`\epsilon,C,\kappa`$ we have

```math
\begin{split}
E_+(U)&:=\#\{(x,y,z,v)\in U^4:x+y=z+v\}\le N^3 H^{-\tau},\\
\Pr\big\{T(t)\ge H^{-\tau}N/L,\quad
T_U(t)<\tfrac12 T(t)\big\}
&< H^{-2\tau}\frac M{N A^3}.
\end{split}
```

In particular, along any sequence at which $`T\gtrsim N/L`$ on a set of measure $`\gtrsim M/(N A^3)`$, the same holds on $`U`$ with a fixed power saving in additive energy.

**Proof.** The energy bound is immediate by summing $`r(v)`$ over $`v\in U`$. Use $`w_v=r(v)/N^2`$ at positive integers. The support is bounded by $`2Y`$, $`0\le w_v\le1`$ and $`\sum_v w_v\le N`$. Also

```math
\mathcal W(w)\le
  \frac1{N^2}\int_0^1\left|\sum_{v\in V} e^{2\pi i v t}\right|^3dt
  +1\le2.
```

Indeed the full convolution has nonnegative indices by $`V\subset[Y/2,Y]`$, the constant coefficient after normalization is at most one, and the last bound uses Parseval.

Take $`\eta=1/4`$ in Theorem 1 and $`\tau=\delta/4`$. At any time the raw count on $`V\setminus U`$ is at least $`T(t)-T_U(t)`$ since the maximum size of a single center cannot increase on restriction. On the indicated event, therefore,

```math
\sum_v w_v 1_{\{\|v t\|\le1/M\}}
  \ge \tfrac12 H^{-2\tau}N/L.
```

Apply the mixed form of Theorem 1. Its conclusion (3) is impossible for large $`H`$. This proves the claim.

The same test works for the set of labels of high multiplicity in $`V_1+V_2-V_3`$ for arbitrary lists $`V_i\subset[Y/2,Y]`$ of size at most $`N`$. Indeed use the supremum bound for one of the three exponential sums, and Cauchy–Schwarz and Parseval for the other two.
