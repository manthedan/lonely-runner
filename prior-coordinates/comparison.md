# A positive contraction cannot disappear on short time scales alone

[Statement and proof index](README.md)

The argument compares errors at both ends of each change of scale. It works for any positive contraction with the stated symmetries.

## 1. The assertion

Use a cluster space with intensity $`\eta=ds\,\tau(dC)`$ on $`s>0`$, the intensity and symmetry assumptions in [the model](README.md#1-the-process) and the controlled levels

```math
\rho\{b:v_l(b)\ne d_l\}\le C_0/l
```

for all primes. Here invariance of the intensity under simultaneous rational dilations and shears suffices. No other assumption on the multiplicity of roots is made beyond the raw intensity bound.

Suppose $`K`$ is any bounded self-adjoint positive operator with norm at most one on $`L^2(\eta)`$ commuting with all these symmetries. As in [shear projections](projections.md) put $`U_y f(s,C)=y^{-1/2}f(s/y,C)`$.

**Proposition.** Suppose

```math
\langle K U_{2^k} f,U_{2^k} f\rangle\longrightarrow0
  \qquad(k\to-\infty) \tag{1}
```

for all $`f`$ in the dense family of [the projection identity](projections.md#2-a-projection-identity). Then $`K=0`$.

We prove this on the real Hilbert space. Fix one test $`f`$ and use the notation $`f_l,E_l,H_l,P_l,R_l,I,V,m,d`$ there. Define

```math
V_k=\langle K U_{2^k}f,U_{2^k} f\rangle
  \qquad(k\in\mathbb Z).
```

All these numbers lie in $`[0,\|f\|_2^2]`$.

## 2. The two terms in a scale comparison

Fix $`0<\delta<1/2`$. For every sufficiently large positive integer $`n`$ use the block

```math
\mathcal B_n=\{l\text{ prime}:
2^n\le l\le(1+\delta)2^n,\
l\equiv1\bmod m\}.
```

Avoid all factors of $`d m`$. Write $`\mathbb E_n`$ for the uniform average over this block. For fixed $`\delta`$ and $`m`$ the block size is bounded below by a positive constant times $`2^n/n`$ for all sufficiently large $`n`$. This uses the [fixed progression estimate](density.md#1-separate-scaling-of-time). Here the prime variable is $`l`$ and the index $`n`$ always denotes a dyadic exponent.

Use [the projection identity (4)](projections.md#2-a-projection-identity), noting that $`U_y`$ commutes with every operator in that identity. With $`k`$ arbitrary and $`j=k+n`$ this gives

```math
\begin{aligned}
  \langle K U_{2^k l} f_l,U_{2^k l} f_l\rangle
  &=l\langle K U_{2^k}f_l,U_{2^k}P_l f_l\rangle\\
  &=\langle K U_{2^k}f,U_{2^k}l P_l f_l\rangle\\
  &\quad-\langle \sqrt l\, U_{2^k}R_l(f-f_l), K U_{2^k l} f_l\rangle.
\end{aligned} \tag{2}
```

For the first line use that $`P_l`$ is an orthogonal projection commuting with $`K`$, and for the last term apply $`R_l`$ to both inputs. Here $`R_l`$ is included in the symmetries commuting with $`K`$. The pure time scaling $`U_y`$ need not commute with $`K`$. Since $`K`$ is a contraction and $`U_y`$ is strongly continuous, the left side is

```math
V_j+O_f(\epsilon(\delta)+2^{-n/2}),\qquad
\epsilon(\delta)=\sup_{1\le y\le1+\delta}\|U_y f-f\|_2\to0.
```

The term $`2^{-n/2}`$ uses [the error bound (3)](projections.md#2-a-projection-identity). Also

```math
\|\sqrt l\, U_{2^k}R_l(f-f_l)\|_2\le C_f.
```

Thus we may replace $`U_{2^k l}f_l`$ by $`U_{2^j}f`$ in the last term with the same error bound. Importantly these constants are independent of $`\delta,k,n`$.

Define

```math
\begin{aligned}
  X_n&=\mathbb E_n\,(lP_l f_l-f),\\
  W_n&=\mathbb E_n\,\sqrt l\,U_{2^{-n}}R_l(f-f_l),\\
  E_{k,n}&=\langle K U_{2^k} f,U_{2^k}X_n\rangle,\\
  B_{j,n}&=\langle K U_{2^j} f,U_{2^j}W_n\rangle.
\end{aligned}
```

Averaging (2) gives

```math
V_{k+n}-V_k=E_{k,n}-B_{k+n,n}
  +O_f(\epsilon(\delta)+2^{-n/2}). \tag{3}
```

## 3. Bounds at a fixed input and a fixed output

At the input we need only

```math
\frac1{\log J}\sum_{n=n_0}^J\frac{E_{k,n}}n
  \longrightarrow0 \tag{4}
```

for each fixed $`k`$ at fixed $`\delta`$. This follows from [the exterior estimate (5)](projections.md#3-an-exterior-error) since the corresponding weighted average of $`X_n`$ tends to zero in $`L^2`$. Here $`n_0`$ is sufficiently large depending on $`\delta`$ and the test. Replacing the index $`n`$ by $`j-k`$ and the denominator $`n`$ by $`j`$ still gives (4) as $`j`$ ranges from any sufficiently large fixed index through $`J`$. Indeed the single-block estimate (7) there gives $`\|X_n\|_2\ll_{f,\delta}\sqrt n`$. The weight changes and the bounded number of end terms then cost $`o(1)`$ after division by $`\log J`$.

At the output we claim

```math
\sum_{n\ge n_0}|B_{j,n}|^2\le C_f V_j
  \qquad(j\in\mathbb Z). \tag{5}
```

For this, each summand defining $`W_n`$ is supported in a fixed time interval and the mark set $`l E_l`$. Its supremum norm is $`O_f(2^n)`$ because of the two square-root factors. The mark set has measure $`\tau(E_l)/l=O_f(l^{-2})`$ by dilation and [the error bound (3)](projections.md#2-a-projection-identity). Thus

```math
\|W_n\|_\infty\ll_f 2^n,\qquad
\|W_n\|_1\ll_f 2^{-n}.
```

It follows that $`|\langle W_n,W_m\rangle|\ll_f 2^{-|n-m|}`$, whether or not the supports inside one dyadic block overlap. The Gram matrix has bounded row sums in absolute value. Consequently $`\sum_n|\langle v,W_n\rangle|^2\le C_f\|v\|_2^2`$ by testing finite sums of the $`W_n`$ and duality. Apply this to $`v=U_{2^{-j}}K U_{2^j}f`$ and use $`\|K h\|_2^2\le\langle K h,h\rangle`$ for a positive contraction. This proves (5). Its constant is independent of $`\delta`$.

## 4. Comparing many initial scales to one final scale

Use (3) with the same $`j=k+n`$ and each of $`k=-L,\ldots,-1`$. Average over these $`L`$ choices, and over $`j`$ from a sufficiently large fixed index to $`J`$ with weights $`1/(j\log J)`$. The weights have total tending to one. The $`E`$ terms have mean tending to zero by (4), with $`L,\delta`$ fixed first. By (5) the absolute value of the mean of the $`B`$ terms at each $`j`$ is at most $`\sqrt{C_f V_j/L}`$. Therefore

```math
\limsup_{J\to\infty}\frac1{\log J}\sum_{j=1}^J\frac{V_j}{j}
  \le \frac1L\sum_{k=-L}^{-1} V_k+
  O_f(L^{-1/2}+\epsilon(\delta)).
```

Let $`L\to\infty`$ and $`\delta\to0`$. By (1) and positivity the harmonic average on the left tends to zero.

Finally fix any integer $`k`$, and apply (3) at this single input against the same averages of $`j`$. Now $`|B_{j,j-k}|\le\sqrt{C_f V_j}`$, whose mean tends to zero by Cauchy–Schwarz. Thus $`V_k=O_f(\epsilon(\delta))`$, and letting $`\delta\to0`$ gives $`V_k=0`$. Taking $`k=0`$ and using density proves the proposition.
