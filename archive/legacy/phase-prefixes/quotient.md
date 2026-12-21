# Reading the whole quotient

[Results](README.md) · [Information](information.md)

## 1. A change of products

Use the unnormalized singular measure on the data of [the experiment](README.md#1-sampling), or any restriction of this measure. Its total mass on the fixed gap window is finite. Write $`X`$ for the process, $`D_v`$ for simultaneous dilation of both coordinates by $`v`$ and $`X+b`$ for translation by the integer $`b`$ in finite labels only. Use the [finite modules and real body](../prime-layers/short.md#1-phase-and-lattice) $`K_\ell(X),K_\infty(X)`$ and write $`K_f(X)=\prod_\ell K_\ell(X)`$. These concern the marked coset, and are determined by the component. In particular $`K_f(X)`$ is $`K^r`$ in the chosen basis.

Take the [array](../phase-lists/windows.md#1-the-array) with primes $`I_*`$ from $`H^2`$ to $`T`$ and retained primes $`I`$. Use the slowly increasing cutoff and tolerance of the [return estimate](../phase-returns/README.md#2-results). The choice of $`I`$ uses invariant lists, in particular the users $`J_\ell`$ at a finite place $`\ell`$, of size at most $`r`$. Even given these lists the whole process has product factorial pair intensity. Thus the Haar estimate at displacement $`a`$ gives $`|A|/H\to 1`$ in probability by the first two moments, and we may suppose $`A\subseteq I`$ and $`a\notin p^2K`$ for every $`p\in A`$. We incur vanishing loss since the omitted primes have reciprocal sum $`o(1)`$ and $`\sum_{p\in I_*}p^{-2}=o(1)`$.

Put $`d=\prod_{p\in A}p`$. Use the [exchange of profiles](../phase-lists/exchange.md#1-the-retained-profiles), with its vanishing losses. Thus $`d`$ belongs to a set $`\mathcal D`$ of squarefree products in a dyadic bin $`[P,2P)`$, of at most $`2H`$ factors in $`I`$, with

```math
|\mathcal D|\ge P e^{-2H}. \tag{3}
```

Take $`q`$ uniformly in $`\mathcal D`$ and $`b`$ uniformly modulo $`q`$, represented in $`[0,q)`$. Use the representative $`j_0\in[0,d)`$ of $`j\bmod d`$. Take

```math
X_0=D_{1/d}(X-j_0),\qquad X'=D_q X_0+b.
```

At fixed branch parameters the data transform bijectively, with displacement $`(q/d)(s,a)`$ and first label $`j'=(q/d)(j-j_0)+b`$. The phase law $`\rho_z`$ is carried to $`\rho_{z'}`$ by

```math
x\longmapsto(q/d)x+c_\omega, \tag{4}
```

where the translation can depend on the parameters. The transported data measure integrated over these choices is bounded by the singular data measure on the doubled gap window. These are [joint transport](../phase-joint/tests.md#1-transport-with-additional-observations) and the [two marginal bounds](../phase-lists/exchange.md#2-exchange-and-its-two-marginals). In particular the target profile is precisely $`q`$. These assertions also apply when $`q,d`$ have common factors.

## 2. Simultaneous digits

With vanishing loss at both ends of this experiment, we have

```math
\begin{split}
K_\infty(X)=dK_\infty(X_0),&\qquad K_\infty(X')=qK_\infty(X_0),\\
dK_f(X_0)\subseteq K_f(X),&\qquad qK_f(X_0)\subseteq K_f(X').
\end{split} \tag{5}
```

Moreover all the digit rules at $`p\in A`$ succeed and $`l_p`$ are distinct, with

```math
K_f(X)/(dK_f(X_0))\ \simeq\
\prod_{p\in A}\mathbb F_{l_p}
  \quad\text{by the forms }\gamma_p,\qquad
L:=\prod_{p\in A}l_p\le 2^{2H}d. \tag{6}
```

Here are details for the source. Let $`D=\prod_{p\in I}p`$ and $`j_*`$ be the representative of $`j\bmod D`$. Use the subproduct array starting from

```math
X_*=D_{1/D}(X-j_*).
```

For ordinary component law and independent Haar $`j`$ the component here has ordinary law. Indeed, condition on the invariant choice of $`I`$ and then on $`j_*`$. Each fixed transformation preserves that component measure. The high probability conclusions of [the array lemma](../phase-lists/windows.md#1-the-array) therefore hold simultaneously at subproducts starting here. They transfer to the pair measure by [absolute continuity of the first residual observation](../phase-lists/prediction.md#3-the-number-of-accepted-profiles) in $`(\omega,j)`$. The argument uses events in $`(\omega,j)`$ alone.

View $`X`$ as $`D_D X_*`$ up to an integral translation. For each $`p\in I`$, the component projected to $`j\bmod p`$ and divided by $`p`$ is that of $`D_{D/p}X_*`$ up to such translation. The same applies to $`X_0`$ and $`D_{D/d}X_*`$. These translations preserve the modules and body. At the step adjoining $`p`$ the inclusions of the array lemma have index one at every finite place except $`l_{X_*}(p)\in[p/2,2p]`$, where the index is that prime. The place is the same whichever other factors have been adjoined. We have $`p\in J_{l_{X_*}(p)}`$. The real body just scales at every step by the defining independence at the real place.

For the single projection from $`X`$ this gives precisely the index test defining $`l_p,\gamma_p`$. A collision at two distinct agreeing primes requires both primes in the same $`J_\ell`$ with both between $`\ell/2`$ and $`2\ell`$. Given the lists, the whole process pair bound makes the total loss

```math
O_{R,r}\left(\sum_{\ell\ge H^2/2}\ell^{-2}\right)=o(1),
```

allowing dependence also on fixed rates and conditioning. With no collision, project first at $`p`$ and then at the other factors. All the later comparisons at $`l_p`$ are scalar equalities, so $`dK_{l_p}(X_0)`$ is exactly the kernel of $`\gamma_p`$. At every remaining place all comparisons are equalities. This proves (6) and the source assertions of (5). The argument for $`X'`$ in (5) is identical because $`j'\equiv b\bmod q`$ and the target bound uses another fixed window.
