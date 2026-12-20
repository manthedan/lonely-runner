# Rational covers on the two sides of a multiplication

[Discrete estimate](README.md#2-a-discrete-estimate)

## 1. Backwards through general multipliers

Take $`X=YP`$ with $`K/Y`$ saving a power, and any $`1\lesssim L\lesssim P`$. Suppose a multiset of $`\lesssim K`$ rows $`x`$ with $`\lesssim1`$ points per interval of length $`1/X`$ satisfies [the assignment bound (3)](README.md#2-a-discrete-estimate). Use $`\lesssim R=h L^2`$ bins $`y`$ at spacing $`\gtrsim1/Y`$, with $`h=K/P^2`$. Suppose $`\gtrsim K L`$ different row and integer pairs $`(x,m)`$ with $`m\asymp_*P`$ have $`\|m x-y\|\lesssim1/Y`$ in the circle for one of these bins. We use $`\|s\|`$ for distance to the nearest integer.

These incidences cannot all end in bins covered at cost $`\lesssim R`$ at scale $`Y`$. That is, there is no family of pairs $`(q,U)`$ with $`\sum qU\lesssim R`$ and every used bin within $`U/Y`$ of a rational with denominator $`q`$ for some pair.

To see this, by (5) at $`P,X`$ and Cauchy–Schwarz the total number of incidences starting at $`\lesssim J`$ rows is $`\lesssim\sqrt{J K}\,L`$ for $`J\lesssim K`$. Thus $`\gtrsim K`$ rows have $`\gtrsim L`$ distinct $`m`$ each. Suppose such a family exists. Take one pair for each relevant bin, using the largest width at each denominator. Then throughout a neighborhood of each such row $`x`$ of radius $`1/X`$ the real lift $`t`$ has $`\gtrsim L`$ incidences with

```math
|m q t-n|\le B m q U /X \tag{7}
```

for $`B\lesssim1`$ large enough, using one $`q`$ for each of the multipliers $`m`$.

Use each speed $`m q`$ only once, at its largest radius, in the [raw tail estimate](../raw-center-tail/tail.md#1-statement). There are a polynomial number of speeds and the divisor bound loses only subpowers. The mean count is

```math
\mu\lesssim P^2 R/X=K L^2/X.
```

The radii in (7) are small since $`P R/X\le N^{o(1)} K/Y`$. We have $`\mu/L\lesssim K L/X\lesssim K/Y`$, power-small. If $`L`$ grows by a power the exceptional set where $`\gtrsim L`$ hits remain after removal of a most populated center has measure

```math
\lesssim\mu^2/L^3\ll K/X
```

with a power gain. Use a sufficiently small common threshold, such that if the indicated hits of (7) have no $`\gtrsim L`$ multipliers on one center this tail applies. Indeed after dropping any center these hits still have at least a constant fraction of their count if none carries half, and the divisor loss is subpower. For subpower $`L`$ just use one of (7). By row spacing and the measures of the neighborhoods, $`\gtrsim K`$ rows thus have some $`t`$ as above with $`\gtrsim L`$ distinct multipliers sharing one center.

If its reduced denominator is $`e`$, we have $`d=e/(e,q)\mid m`$ on each such occurrence. The choices of $`d`$ are among divisors of $`e`$, so one $`d`$ works for $`\gtrsim L`$ multipliers. Hence $`d\lesssim P/L`$ and $`e\mid q d`$ for an accompanying $`q`$. At scale $`X`$ the original row is therefore covered by a family with pairs $`(qd,B' U)`$ for $`1\le d\lesssim P/L`$ and the original $`(q,U)`$, taking $`B'\lesssim1`$ large enough. Its cost is $`\lesssim R(P/L)^2=K`$, contradicting (3).

## 2. Forwards through primes

Write $`T=Y/D`$. Take

```math
1\lesssim L\lesssim P,\qquad J=h L^2,\qquad
B\text{ growing by a fixed power},\qquad B\lesssim D,\qquad
W=J B^2/D^2.
```

Use primes $`p\in[D,2D]`$, a set of $`\lesssim J`$ inputs $`y`$ at spacing $`\gtrsim1/Y`$ and a set of $`\lesssim W`$ outputs $`w`$ at spacing $`\gtrsim1/T`$. Assume the outputs satisfy the assignment bound at scale $`T`$ with size parameter $`W`$. We claim that one cannot have $`\gtrsim J B`$ different pairs $`(y,p)`$ with

```math
\|p y-w\|\lesssim1/T
```

for one of the outputs. We use all scale hypotheses of the [main result](README.md#1-main-result).

Suppose otherwise. After discarding inputs with few primes retain $`\gtrsim J B`$ pairs and $`\gtrsim B`$ primes per used input. There are $`\gtrsim J`$ used inputs by (5) and Cauchy–Schwarz, since $`J D/Y`$ saves a power and $`\sqrt{J W}\,D=J B`$. Apply [Dense Completion Lemma 1](../dense-completion/README.md#1-a-graph-lemma) with

```math
P'=D,\quad X'=Y,\quad K'=J,\quad h'=J/D^2,\quad
N'=Y D/J,\qquad \ell'=B.
```

Here $`h'`$ grows by a fixed power since $`D^2/h\le N^{-\epsilon}`$ and $`D^3/N'=J D^2/Y\lesssim P^2D^2/N`$ saves a power. Both $`N'`$ and $`N`$ are polynomially bounded in the other. All notation can be read after passing to limits of exponents. Replacing outputs by partition bins and including subpower many neighbors meets the exact image convention with $`\lesssim W`$ bins.

The lemma forces failure of every fixed saving in the assignment bound on the used inputs. Thus on a subsequence $`\gtrsim J`$ such inputs are within $`U/Y`$ of reduced fractions $`a/q`$ for a family $`(q,U)`$ of cost $`\lesssim J`$. Indeed [reducing the fractions](../dense-completion/assignments.md#1-an-assignment-ratio) costs subpowers. Choose one pair and fraction per such input, using the largest width at each $`q`$. Drop for it primes dividing $`q`$, at most a bounded number. Thus $`\gtrsim J B`$ incidences still reach the outputs.

If $`B\asymp_*D`$ these outputs have an assignment at cost $`\lesssim J\asymp_* W`$ since each is within $`\lesssim U/T`$ of $`p a/q`$. There are $`\gtrsim W`$ such outputs by (5) and Cauchy–Schwarz, a contradiction.

Otherwise take $`D/B`$ growing by a power. A set of $`\gtrsim W`$ outputs have $`\gtrsim D^2/B`$ incidences each, by dropping those with few and again applying (5). At fixed $`w,p,q`$ there are $`\lesssim1`$ possible $`y`$. Indeed $`q U/T\lesssim J D/Y`$ saves a power. The numerator of the reduced fraction $`p a/q\bmod1`$ is therefore specified by $`w`$. So is $`a\bmod q`$, since $`p\nmid q`$. The input lies in an arc of length $`\lesssim U/Y\ll 1/D`$ by a power, and $`\|p y-w\|\lesssim1/T`$ then restricts it to an arc of length $`\lesssim1/Y`$, as claimed.

It follows that each of those outputs is close to reduced fractions at $`\gtrsim D/B`$ distinct denominators $`q`$ with offsets $`\lesssim U/T`$ apiece. This persists within $`1/T`$ of the output. Apply the [distinct-center pair bound](../raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound) to speeds $`q`$ and radii $`C q U/T`$ with $`C\lesssim1`$ large enough. The expected number of such ordered distinct-center pairs is $`\lesssim(J/T)^2`$. On the indicated neighborhoods the count is $`\gtrsim(D/B)^2`$ since different reduced denominators give distinct centers. By spacing we obtain

```math
W/T\lesssim(J/T)^2(B/D)^2=(W/T)(J/T),
```

contrary to the power saving on $`J/T`$. This proves the claim.
