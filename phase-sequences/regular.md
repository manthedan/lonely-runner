# A typical upper endpoint

[Exchange](profiles.md) · [Using the estimates](pullback.md)

## 1. Counts on descending intervals

Use [the notation of the exchange](profiles.md), keeping the same arrays over the entire range $`I_*`$ as the endpoint $`h`$ varies. We work under either fixed window for $`\nu`$ times the independent uniform choice of $`h`$. Thus any bound on exceptional mass at the larger window applies also to the target of (14).

Use the [Euclidean coordinates](../phase-siegel/README.md#1-the-lattices) for all lengths in the process under consideration. Fix a bound $`B`$. For each nonzero $`w\in\Gamma^*(X)`$ with $`|w|\le B`$, write $`\mathcal R(w)`$ for the primes in $`I`$ that are [regular returns](../phase-returns/README.md#2-results) at this row, namely

```math
p\Gamma(X)\subseteq\Gamma(D_p X)\subseteq \Gamma(X),\qquad
[\Gamma(D_pX):p\Gamma(X)]=p,\qquad
w/p\in\Gamma^*(D_p X).
```

Regularity here is for the upward comparison. A regular agreement in (1) refers instead to the downward comparison.

Let $`\mathcal A`$ denote all agreement primes in $`I_*`$. We need lower estimates for both $`\mathcal A`$ and $`\mathcal R(w)`$, with no assertion of independence between them. For an integer $`n\in[m,H]`$ write

```math
E(n,j)=\{p:n-j<\log\log p\le n\},\qquad 1\le j\le n-m.
```

For any prescribed error in mass we may choose $`C_0`$ so large that, except for this error, each set meets each $`E(n,j)`$ in at least

```math
.995j-C_0 \tag{18}
```

primes. This holds simultaneously for the indicated rows and lengths $`j`$, uniformly at any one deterministic $`n`$ or independently sampled $`n`$.

For agreements use domination by Haar displacement, with independent events of probabilities $`1/p`$. By Mertens' estimate the mean on $`E(n,j)`$ is $`j+O(1)`$. A lower tail below $`.995j-C_0`$ costs $`O(e^{-c_1 j})`$ by the exponential moment bound with a small fixed parameter, and is empty for $`j\le C_0`$. Sum the bounds.

For returns use first the ordinary law, cutting to overlap $`a_1>\epsilon`$ with $`\epsilon>0`$ small. In the [congruence identity (3)](../phase-siegel/counts.md#1-dual-rows), count all nonzero integral rows in the ball of radius $`B`$ with a violation of the proposed estimate. The expectation is exactly the integral against

```math
1_{\{a_1>\epsilon\}}\Delta\,\operatorname{vol}(\{|x|\le B\})
```

times the failure probability in the independent experiment with rates $`1/p`$ over the regular primes of $`I`$. Indeed all the regularity tests and the list $`I`$ belong to the allowed field. With modulus $`\prod_{p\in I_*}p`$, each regular return tests one line modulo its prime and so the residue fraction is exactly the indicated probability. Here $`\Delta`$ is the Euclidean covolume of $`\Gamma(X)`$. By (13) and the good upward array the reciprocal sum lost to nonregular or omitted primes is at most one with probability tending to one. The weight in this integral is integrable. Thus the same tail bounds apply after that loss, up to increasing constants. Remove the overlap cut by $`a_1>0`$ almost surely and use ordinary absolute continuity to conclude (18).

For both kinds of counts the same arguments give upper tightness on endpoint intervals of any fixed length. They also give, for $`U=\exp(e^{h-k_0})`$ with $`k_0`$ any fixed positive integer, tight upper bounds for

```math
\frac1{\log U}\sum_{p\le U,\ p\text{ in the set}}\log p,
```

uniformly in $`k_0`$ for large $`H`$. Use $`\sum_{p\le U}(\log p)/p\ll\log U`$ and Markov's inequality. We use the same bound for $`k_0=0`$.

## 2. Removing a small number of primes

Make one list $`\mathcal B`$ of agreement primes in $`I_*`$ with any of the following defects.

1. The prime lies outside $`I`$ or fails (1).
2. The lattice $`p\Gamma(X_p)`$ has a nonzero vector of source length at most $`p^{1/(2r)}`$.
3. The prime is in $`\mathcal R(w)`$ for some row in §1.

Then $`|\mathcal B|=o_{\Pr}(H)`$ under $`\nu`$. Indeed for each defect the test before requiring agreement uses just $`\omega,j`$. Its reciprocal sum on $`I_*`$ divided by $`H`$ tends to zero in probability under ordinary law times independent Haar $`j`$, for the following reasons.

* For the first, test upward regularity at $`X_p`$, which has ordinary law for each fixed $`p`$. This is precisely (1), since $`D_p X_p`$ is an integral translate of $`X`$. Upward irregularity has normalized reciprocal sum tending to zero in mean by (13), the array and the deterministic $`O(H)`$ bound on all reciprocal sums. Use linearity of expectation.
* For the second, the failure probability tends to zero uniformly on $`I_*`$ off the users of infinity by [the first moment for projected lattices](../phase-siegel/short.md#1-one-high-agreement). The users of infinity have bounded count.
* For the third, the total count over the rows is $`O_{\Pr}(H)`$ by the congruence argument of §1 with rates $`1/p`$. Each prime costs at most $`1/Y`$.

Apply [the rarity test](../phase-spans/rarity.md#2-removing-a-small-reciprocal-sum), with its [additional observation variant](../phase-joint/tests.md#2-the-agreement-test). That test permits all primes up to $`\exp(e^H)`$.

The restriction to an independent random endpoint turns this estimate into a uniform bound on losses. For $`n=h`$ or $`h-k_0`$ we have with probability tending to one

```math
|\mathcal B\cap E(n,j)|\le .005j
  \quad\text{for all }1\le j\le n-m. \tag{19}
```

Indeed the number of integer endpoints violating the estimate is at most $`200|\mathcal B|`$. From the rightmost violating endpoint choose a witnessing interval, remove all its integer endpoints and continue to the left. The witnessing intervals are disjoint, so the sum of their lengths is at most the claimed bound. Divide by the number of possible endpoints of the given type, capping by one. Independence applies since $`\mathcal B`$ was defined on the full range before choosing $`h`$. In particular on any fixed top interval the probability of even one deletion tends to zero, also directly by averaging over its possible endpoints.

## 3. The resulting cuts

The following choices are available outside arbitrarily small mass, for all sufficiently large $`H`$.

First take $`c>0`$ sufficiently small and $`C`$ sufficiently large that

```math
T^c\le d\le T^C,\qquad
\lambda_1(\mathcal M)\ge T^{a_0},\qquad
\mathcal M=d\Gamma(X_0),\qquad a_0=c/(2r). \tag{20}
```

Indeed by (18) and (19) there is an agreement above $`T^c`$ outside $`\mathcal B`$. It divides $`d`$, and $`\mathcal M\subseteq p\Gamma(X_p)`$ by the bottom array, comparing first this prime and then restricting at all other factors. The upper bound follows from §1.

Fix $`0<\kappa<a_0/20`$ and then choose $`k_0`$ so large that $`\delta=e^{-k_0}<\kappa/10`$ and the following bounds hold. For $`U=\exp(e^{h-k_0})`$ take $`L=\log U`$ and $`J=h-k_0`$. At each row from §1 mark the primes

```math
F_{\mathrm{all}}(w)=\{p:p\mid d\}\ \cup\
\{p\in\mathcal R(w)\cap\mathcal J:p\nmid d\},
  \qquad F(w)=F_{\mathrm{all}}(w)\cap(Y,U].
```

Then for some fixed $`C_1`$, simultaneously in those rows,

```math
|F_{\mathrm{all}}(w)\setminus F(w)|\le C_1,\qquad
P_{F(w)}\le T^\kappa,\qquad
N_j(F(w))\ge1.96j-C_1\quad (1\le j\le J). \tag{21}
```

The product bound follows from §1 since $`\log U=\delta\log T`$ and we may make $`\delta`$ arbitrarily small. The upper count then uses just a fixed interval length $`k_0`$. For the lower bound take (18) at $`n=h-k_0`$ for agreements and returns. After deleting $`\mathcal B`$ they are disjoint and both retained, since an upward regular return at a nonagreement in $`I`$ is automatically eligible on the good array. By (19) the lower bound follows even with slope $`1.98`$ for $`j\le J-m`$. This implies the stated bound up to $`J`$ by monotonicity and $`m=o(H)`$.
