# The inequality for completing pairs

## 8. Proof of (S)

Use $`X,W,U=U(X)`$ from [§2](README.md). Put $`e=2x+w-1`$. If
$`x>3505/10000`$, [§7](bounds.md) gives $`U\subseteq F`$, so
$`x,w,u\le T`$ and (S) holds.

### 8.1. Lower bounds under a violation

Suppose (S) fails. As $`e=3b-1`$, this means

```math
u>\frac{15}{17}-9e+\frac{19}{100}(w-T)_+.
```

For any $`h\ge x`$ and $`a\ge u`$ it follows that

```math
\begin{aligned}
  e&>D(h,a),\\
  D(h,a)&=\max\left(\frac{15/17-a}{9},
    \frac{100(15/17-a)+19(1-T-2h)}{881}\right).
\end{aligned} \tag{8}
```

For the two bounds replace the positive part respectively by
zero and by $`w-T=1+e-2x-T`$. This already rules out $`x=0`$ since
$`D(0,1)>0`$ whereas $`w-1\le0`$.

Consider the 701 intervals

```math
l=i/2000<x\le(i+1)/2000=h,\qquad 0\le i\le700.
```

Use all seven primes as tests. Keep bounds $`v_S,a_S`$ for
the masses of $`X,U`$ on each exact mask, starting with the
initial bounds of [§5](bounds.md). At each round put

```math
e_0=\frac1L\lfloor L D(h,\sum_S a_S)\rfloor,
  \qquad w_0=1+e_0-2h.
```

By (8) we have $`e>e_0`$ and $`w>w_0`$. Discard the interval if
$`\sum_S v_S\le l`$ or $`\sum_S a_S\le w_0`$, since $`W\subseteq U`$.
Otherwise make the following simultaneous updates by §5.

* Improve the bounds on $`X`$ using differences from $`W`$, with
  lower bound $`w_0`$ and source bounds $`a_S`$. This uses the
  exclusion of primitive triples in $`W`$ meeting $`X`$.
* Improve the bounds on $`U`$ using differences from $`X`$, with
  lower bound $`l`$ and source bounds $`v_S`$. This uses the
  definition of $`U`$.

Take the new bounds on $`X`$ to be their minima with those on $`U`$.
The functions `required` and `interval` of
[check.py](check.py) implement (8) and 24 rounds of these updates,
stopping also at unchanged bounds. There are 99 surviving intervals.

### 8.2. Splitting $`W\setminus X`$

Divide $`W\setminus X`$ into two parts. The first consists of all
elements divisible by seven or thirteen. This part is independent
since a primitive triple cannot have two entries sharing any
prime. The other part is nonzero at both primes. Discard from
this second part some elements according to the table, and call
the remainder $`W'`$.

| Test | $`i`$ | Masks retained in $`W'`$ | Threshold | Surviving intervals |
| :--- | :--- | :--- | ---: | ---: |
| `Wa` | $`0\ldots647`$ | size at most one | 310 | 46 |
| `Wb` | $`648\ldots656`$ | size at most one, or size two containing seventeen | 376 | 9 |
| `Wc1` | $`657\ldots666`$ | size at most two | 388 | 10 |
| `Wc2` | $`667\ldots676`$ | size at most two | 400 | 10 |
| `Wc3` | $`677\ldots686`$ | size at most two | 413 | 10 |
| `Wc4` | $`687\ldots695`$ | size at most two | 425 | 9 |
| `Wc5` | $`696\ldots700`$ | size at most two | 438 | 5 |

The checker verifies in each interval that $`10000e_0`$ is at
least the indicated threshold. We show that $`W'`$ is independent.
Apply the local estimates of [§§9–10](lattice.md) to

```math
V=1_X+\tfrac13 1_{W\setminus X}.
```

Its mass on each mask $`S`$ is at most $`(2v_S+a_S)/3`$. Use
the coordinatewise largest of these bounds over the surviving
intervals in the corresponding row.

If there were a primitive triple in $`W'`$, all its active primes
would belong to $`\{17,19,23,29,31\}`$. There are at most three
active primes for `Wa` and four for `Wb`, since two
size-two masks in `Wb` would share seventeen. The other
rows allow all five. The local estimates give
$`10000(3\mathbb E V-1)`$ at most the threshold in the row.
This is impossible since $`3\mathbb E V-1=e>e_0`$.

### 8.3. Using the two independent sets

Adjoin each retained part separately to $`X`$. Both unions are
independent because no primitive triple in $`W`$ can meet $`X`$.
By [§7](bounds.md) their densities are at most $`T`$. In fact
under our assumption that (S) fails, both are at most

```math
t_i=\begin{cases}
  T & i<667,\\
  3505/10000 & i\ge667.
\end{cases}
```

To see this, suppose $`i\ge667`$ and one union has density above
$`3505/10000`$. Then $`X\subseteq F`$ for its full inverse image
$`F`$ from §7. Since $`x>667/2000`$, the same witness count as in
that section gives $`U(X)\subseteq F`$, using

```math
c_{17}>2(T-667/2000).
```

This proves (S) immediately, a contradiction.

Let $`\eta`$ be the sum of the $`a_S`$ over discarded masks of the
second part in §8.2, so the sum only uses masks avoiding both
seven and thirteen. This bounds the discarded density since
$`W\subseteq U`$. The two independent sets therefore give

```math
x+w-\eta\le 2t_i,\qquad
e\le h+2t_i-1+\eta=E_i. \tag{9}
```

Discard the interval whenever $`D(h,\sum_S a_S)\ge E_i`$, by (8).

### 8.4. Deleting masks from $`U`$

There are 21 remaining intervals. Choose the allowed set of
primes $`J`$ from the table and delete from $`U`$ every point whose
mask has more than one prime or is not contained in $`J`$.

| Test | $`i`$ | Primes excluded from $`J`$ | Threshold | Intervals |
| :--- | :--- | :--- | ---: | ---: |
| `Ua` | $`680\ldots685`$ | $`7,13,17`$ | 200 | 6 |
| `Ub` | $`686\ldots690`$ | $`7,13`$ | 290 | 5 |
| `Uc` | $`691\ldots695`$ | $`7`$ | 365 | 5 |
| `Ud` | $`696\ldots700`$ | $`13`$ | 440 | 5 |

If there were a primitive triple in the retained part, each
position would have at most one active prime, all in $`J`$.
Apply the local estimates of [§§9–10](lattice.md) to $`1_X`$ with
the coordinatewise largest $`v_S`$ among the intervals in the row.
They give $`10000(3x-1)`$ at most the threshold, impossible since
$`10000(3x-1)>15i-10000`$ and this last integer is at least the
threshold.

Consequently the retained part is independent. By §7 it has
density at most $`T`$, so

```math
u\le a_* = T+\sum_{S:\ |S|>1\ \mathrm{or}\
S\not\subseteq J} a_S.
```

For each of these intervals the checker verifies
$`D(h,a_*)\ge E_i`$, contradicting (8) and (9). This proves (S).
The function `scenarios` performs the arithmetic of §§8.2–8.4
and records the inputs to the local checks.
