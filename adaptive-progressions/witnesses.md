# Visible witnesses on smaller slices

[Statements and proof index](README.md)

Use the notation of [two samplings](divisors.md), in particular $`T=\lfloor N^\sigma\rfloor`$. Suppose $`W\subset[1,TK]`$ is random, with $`\Pr(n\in W)\le C_0/K`$ for each positive integer $`n`$. It may be internal to another random set.

**Proposition.** If

```math
\mathbb E_W\Pr_e\{W\cap e[1,K]\ne\varnothing\}\ge c>0
```

for uniform $`e\in(T/2,T]`$, then for every fixed $`0<\beta<\sigma`$ there are $`0<\alpha<\beta`$ and $`c'>0`$ such that for all sufficiently large $`N`$,

```math
\mathbb E_{W,d} \frac{|W_d|}{T/d}\ge c',
  \qquad
W_d=\{u\ge1:du\in W\}. \tag{7}
```

Use $`d`$ independent with probabilities proportional to $`1/d`$ in $`[N^\alpha,N^\beta]`$.

For proof, $`f(n)=K\Pr(n\in W)/C_0\le1`$ has $`\mathbb E f(e r)\ge c/C_0`$ by counting all witnesses. Thus $`\mathbb E f(d r')\gg1`$ by (1) of [the sampling estimate](divisors.md), with $`\epsilon=c/(2C_0)`$. This is (7) up to multiplication by $`C_0`$ and harmless rounding.

## 1. A consequence of additive sparsity

The positive average (7) is impossible under both of the following conditions, with $`h=T/d`$ and any such range for $`d`$.

* There is an enclosing random list $`U\supset W`$ such that $`E_+(U_d)=o(h^3)`$ in probability, and $`|U_d|/h`$ is uniformly integrable.

* The ratios $`|W_d+W_d|/h`$ are bounded in probability.

Indeed Cauchy–Schwarz gives $`|W_d|^4\le |W_d+W_d| E_+(U_d)`$, so $`|W_d|/h\to0`$ in probability. Uniform integrability contradicts (7).

In particular take a field and list $`B`$ as in [the local theorem](local.md). Let $`y`$ be uniform nonzero and $`U=yB\cap[1,TK]`$. Take **any** deterministic $`B'`$ of small sumset, meaning $`|B'+B'|=O(N)`$, and any random $`z\in\mathbb F_p^\times`$ with $`\sup_t\Pr(z=t)=O(1/p)`$, allowing arbitrary dependence on $`y`$. Then

```math
\mathbb E_{y,z}\Pr_e\{ U\cap zB'\cap e[1,K]\ne\varnothing\}
  =o(1). \tag{8}
```

To see this use $`W=U\cap zB'`$. The first condition holds by [the local theorem](local.md). For the second, all integer sums on $`W_d`$ lie in $`[1,2hK]`$ and modulo $`p`$ in $`(z/d)(B'+B')`$. Their expected number is $`O(h)`$ at every such $`d`$ by the bound on the law of $`z`$. This proves (8). It also holds when $`z B'`$ is replaced by any fixed bounded union of such models.

## 2. Which change breaks the earlier model

The [earlier construction](model.md) retained witnesses from a randomly dilated interval list of size $`O(N)`$. It then filled in other points, keeping sparsity on any countable family of prescribed individual sequences of slices. It cannot pass to the random logarithmic slices above: the retained witnesses alone give $`W`$ with the required pointwise probabilities and the second condition by exactly the sumset estimate for $`B'=\pm[1,N]`$.
