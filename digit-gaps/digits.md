# Predicting a word of digits

[Statement and proof index](README.md)

Fix a label $`v`$ and a prime $`p`$ as in [the individual comparison (8)](prime.md#3-many-individual-labels). Use $`v=p^e u`$, $`p^e\le\sqrt v`$, $`u\ge\sqrt v`$, $`v>N^{1/2}`$ and put $`K=\lfloor\log_p u\rfloor`$. All entropy and information below use natural logarithms.

## 1. Experiment

Select $`m`$ uniformly among the elected numerators for $`v`$ in $`\{0,\ldots,v-1\}`$. Use the original election in $`A\cup B`$. Independently choose $`z`$ uniformly on $`[-1,1]`$, so $`(m+z/N)/v`$ has the law of a uniform time given this elected hit. Write

```math
m=\ell u+n,\qquad 0\le\ell<p^e,\qquad 0\le n<u.
```

Define $`a_0=0`$ and

```math
0\le a_k<p^k,\quad n+a_k u\equiv0\pmod{p^k},
  \qquad D_k=(a_k-a_{k-1})/p^{k-1}\in\{0,\ldots,p-1\}.
```

Thus $`a_K`$ and $`(D_1,\ldots,D_K)`$ determine each other.

Use the binary function $`g=g_S`$ of [the erasure lemma](erasing.md). The observation $`Y`$ is the table of bits

```math
Y_k(a)=g\left(
  \frac{1}{p^e}\left(\ell+\frac{n/u+a}{p^k}\right)
  +\frac{z}{Nv}\right),
  \qquad 1\le k\le K,\quad 0\le a<p^k.
\tag{9}
```

The times themselves are withheld. The index set of this table uses no target digits. The offset $`n/u`$, shared by all the tests, is hidden. In particular (9) is a sampling experiment dependent on the unknown numerator.

## 2. The true digit

Put $`\eta=c/16`$. For every $`1\le k\le K`$,

```math
\mathbb E\left[
  Y_k(a_k)-\frac1p\sum_{j=0}^{p-1}Y_k(a_{k-1}+j p^{k-1})
\right]\ge\eta.
\tag{10}
```

Moreover

```math
\Pr\big(Y_k(a_k)=1,\
\text{the time in this test is an elected hit at }v\big)\ge\eta.
\tag{11}
```

In (11) an elected hit is from the original election in $`A\cup B`$, so this is a genuine return on a gap of $`A`$ with no hits from the retained winners in $`B\setminus S`$.

For the proof first take $`m`$ uniform on *all* $`v`$ numerators. Write $`J`$ for the original election and $`\widetilde J`$ for the modified election ignoring $`p`$ in [§1](prime.md#1-modify-the-numerator-test). Their indicators differ with probability at most $`1/p`$. The modified indicator depends only on $`\gcd(n,u)`$.

The map

```math
n\longmapsto n'=\frac{n+a_k u}{p^k}
```

is a permutation of $`\{0,\ldots,u-1\}`$ since it is division by $`p^k`$ modulo $`u`$. It preserves $`\gcd(n,u)`$. Thus the time in the true test is $`(m'+z/N)/v`$ with $`m'=\ell u+n'`$ uniform over all numerators, and the modified indicator is unchanged. The other $`p`$ tests in (10) including the true one have shifts $`(j-D_k)/p^{e+1}`$ relative to this time. Averaged over $`\ell`$, equal shifts modulo $`1/p^e`$ give the same result since $`\ell`$ is uniform independently of $`n,z`$ and $`\widetilde J`$ does not use $`\ell`$. We therefore have, writing $`\Delta_k`$ for the variable in brackets in (10),

```math
\mathbb E_{\mathrm{all}}[\widetilde J\Delta_k]
  =\frac N2\int\widetilde\chi_v(t)
\big(g(t)-P_v g(t)\big)\,dt=d_{v,p}.
```

For the last equality use the identity with negated shifts in [§2](prime.md#2-comparing-one-digit-with-its-average). Replacing the indicator by $`J`$ costs at most $`1/p`$, since $`|\Delta_k|\le1`$. Restricting also to $`m'`$ elected for the lower bound (11) costs at most a further $`1/p`$, since $`m'`$ is uniform and $`\widetilde J`$ is unchanged. Divide by $`\omega_v\le1`$ and use $`d_{v,p}\ge c/8`$, $`2/p\le c/16`$ to prove both assertions.

## 3. Information and a one-bit version

Each digit is scored against a uniform independent digit, even with the true preceding digits supplied. Indeed knowing the latter and $`Y`$ specifies the $`p`$ bits appearing in (10). The true digit has expected score at least $`\eta`$ more than an independent one, with score either zero or one. Thus

```math
I(a_K;Y\mid\ell,z)\ge2\eta^2 K-\log(8/c).
\tag{12}
```

The same lower bound holds with $`\ell,z`$ omitted from the conditioning. To see this, the expected relative entropy of the posterior law of $`D_k`$, given $`Y`$ and the previous digits and optionally $`\ell,z`$, relative to the uniform digit law is at least $`2\eta^2`$. Restrict the two distributions to the event of a one bit and its complement. The binary relative entropy with first argument $`x`$ and fixed second argument $`y`$ is at least $`2(x-y)^2`$ by its second derivative $`1/(x(1-x))\ge4`$ and the minimum at $`x=y`$, with endpoint cases by continuity. Use the log-sum inequality and Jensen over the data. Summing by the entropy chain rule gives conditional entropy at most $`K\log p-2\eta^2 K`$.

Before observing $`Y`$, one has

```math
H(a_K)\ge H(a_K\mid\ell,z)
  \ge \log(v\omega_v)-\log(p^e)-\log(2u/p^K)
  \ge K\log p-\log(8/c).
```

Indeed $`z`$ is independent of $`m`$, $`\ell`$ costs at most $`\log(p^e)`$, and at most $`\lceil u/p^K\rceil`$ numerators remain given $`\ell,a_K`$. We used $`\omega_v\ge c/4`$. This proves (12).

One can even produce a $`K`$-bit record by using the true prefixes during sampling. For each $`k`$ choose a deterministic $`j_k\in\{0,\ldots,p-1\}`$ and retain just

```math
U_k=Y_k(a_{k-1}+j_k p^{k-1}).
```

By (10) one choice has $`\mathbb E[(\mathbf1_{\{D_k=j_k\}}-1/p) U_k]\ge\eta/p`$, since summing over the $`p`$ choices gives the left side of (10). Use these choices, determined by the list law and $`v`$ before sampling $`m,z`$. With $`U=(U_1,\ldots,U_K)`$ the preceding argument on the event $`D_k=j_k`$ gives

```math
I(a_K;U\mid\ell,z)\ge2(\eta/p)^2 K-\log(8/c).
```

It holds unconditionally as well. This shorter record uses the preceding secret digits at the encoder, unlike the full table. Both bounds are of order at least $`\log v`$ as $`v`$ grows since $`u\ge\sqrt v`$ and the primes are fixed.
