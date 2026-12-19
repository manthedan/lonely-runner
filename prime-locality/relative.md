# Revealing a mark at a specified point

[Results](README.md) · [Operator lemma](multiplier.md) · [Recurrent points](recurrent.md)

Independence of input marks can be dropped for a first moment statement involving one of the marks at a time.

## 1. Conditional intensity theorem

Use the group $`G`$, background $`B`$ and simple carrier process $`Y`$ of [the attached variables theorem](marks.md#1-hypotheses). Thus $`Y`$ is determined by $`B`$ and has finite intensity. Put arbitrary marks $`m_y`$ at its points, with values in a standard Borel space. Let $`Z`$ be a nonnegative random measure of finite intensity. Assume the joint law is stationary and dilation invariant, with all marks carried along unchanged. Assume also that

```math
\mathbb E[Z\mid B]=c_B\,dg, \tag{13}
```

where $`dg`$ denotes Haar measure on $`G`$ and $`0\le c_B\le C`$ almost surely with $`c_B`$ invariant. Suppose for every compact open finite cell $`L\subset\mathbb A_f`$ and bounded real interval $`I`$ we have

```math
T^{-1}Z(TI\times L)\ \longrightarrow\
c_B |I|\,|L|\quad\text{in }L^1
  \quad(T\to\infty). \tag{14}
```

This follows from the [variance bound (5)](marks.md#1-hypotheses) when $`c_B`$ is constant. A finite cell means a translate of a compact open subgroup in the finite coordinates.

**Single mark theorem.** For each $`y`$ in any enumeration of the points of $`Y`$ from $`B`$,

```math
\mathbb E[Z\mid B,m_y]=c_B\,dg \tag{15}
```

on the event that this point exists. These identities hold simultaneously at every such $`y`$. The theorem tests the marks one at a time.


## 2. A vector of densities at one displacement

Fix a mark set $`A`$ and use

```math
a_y=1_{\{m_y\in A\}}-\mathbb E[1_{\{m_y\in A\}}\mid B].
```

Take the measure given by summing over points $`y\in Y`$ in expectation and passing to coordinates $`(y,w)`$, $`w=\theta_y B`$ the background translated by $`-y`$ with distinguished point at zero. It has form $`dy\,dW(w)`$ with $`W`$ finite and dilation invariant, as in [the rooted operator](marks.md#3-applying-the-operator-lemma). The carrier $`Y`$ is included in the background.

There is a measurable $`F(z,w)`$, bounded in absolute value by $`C`$, representing

```math
\mathbb E\!\left[a_y Z(y+dz)\mid B\right]
  = F(z,\theta_y B)\,dz \tag{16}
```

in displacement $`z\in G`$, simultaneously at the carrier points. To state this without random-measure shorthand, multiply by a bounded compactly supported test of $`(y,z)`$ and a bounded background test, sum over $`y`$ and take expectations. In $`(y,w,z)`$ coordinates the resulting left measure is dominated in total variation by $`C\,dy\,dW(w)\,dz`$ by (13). Its density is independent of $`y`$ by stationarity. This gives (16), since $`y,w`$ recover the background and distinguished point. Dilations of the same measure give

```math
F(qz,D_q w)=F(z,w).
```

Consequently $`z\mapsto F(z,\cdot)`$ is a bounded vector function in $`L^2(W)`$ to which [the Gram identity (3)](multiplier.md#2-the-multiplier-and-real-scaling-of-its-averages) applies, replacing $`V_q`$ by its inverse. Only (2) of that proof and the norm bound were used for the identity. Thus for a bounded interval $`I`$ on one half-line and a finite cell $`L`$,

```math
\left\| \frac1T\int_{TI\times L} F(z,\cdot)\,dz
\right\|_{L^2(W)} \tag{17}
```

is constant in $`T>0`$.


## 3. Average over broad windows

The expression inside the norm in (17) tends to zero in $`L^1(W)`$. In fact write $`L=b+L_0`$ for a compact open subgroup $`L_0`$. Unroot using carrier points in $`D=[0,1]\times L_0`$, dividing the sum in expectation by $`|L_0|`$. For each such $`y`$ the absolute value in question at $`\theta_y B`$ is bounded by

```math
\mathbb E\big[
\big|T^{-1}Z(y+(TI\times L))-c_B|I|\,|L|\big|\mid B
\big],
```

where $`y+(TI\times L)`$ denotes the translate of $`TI\times L`$. Indeed (16) applies and $`\mathbb E[a_y\mid B]=0`$. The finite cell is unchanged by translation by the finite coordinate of $`y`$. The real interval moves by at most one, so we may replace the absolute difference by the one for the untranslated rectangle plus $`T^{-1}`$ times $`Z`$ on two strips of bounded width at the endpoints, with the same finite cell. This majorant has mean tending to zero by (14) and stationarity.

For fixed $`M`$ the part where $`Y(D)\le M`$ thus tends to zero after summation. The rest of the sum is bounded before normalization by

```math
C|I|\,|L|\,\mathbb E[Y(D)1_{\{Y(D)>M\}}],
```

which tends to zero as $`M\to\infty`$. This gives the asserted $`L^1`$ limit. The uniform bound gives the $`L^2`$ limit as well. By constancy (17) was zero already at $`T=1`$.

Countable determining boxes on both half-spaces give $`F=0`$ almost everywhere. Thus (16) vanishes, and using a countable generating algebra of mark sets proves (15). In particular all integrable mixed first moment tests with a carrier mark can now be evaluated by conditioning on the background and using (13).
