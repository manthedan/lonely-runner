# Controlling the labels that complete pairs

## 8. Proof of (S)

Use $`X,W,U=U(X)`$ from [§2](README.md), with $`e=2x+w-1`$.
If $`x>345/1000`$, [§7](bounds.md) gives $`U\subseteq F`$, so
$`x,w,u\le T`$ and (S) holds. Assume from now on that (S) fails.

### 8.1. Lower bounds and updates

As $`e=3b-1`$, failure of (S) means

```math
u>\frac{39}{46}-\frac{23}2 e+\frac6{25}(w-T)_+.
```

For $`h\ge x`$ and $`a\ge u`$ this gives

```math
\begin{aligned}
  e&>D(h,a),\\
  D(h,a)&=\max\left\{\frac2{23}(39/46-a),\
    \frac{100(39/46-a)+24(1-T-2h)}{1126}\right\}.
\end{aligned}\tag{8}
```

For the two bounds replace the positive part by zero and by
$`w-T=1+e-2x-T`$, respectively. This already excludes $`x=0`$,
since $`D(0,1)>0`$ while $`w-1\le0`$.

Consider the 690 intervals

```math
l=i/2000<x\le(i+1)/2000=h,\qquad 0\le i\le689.
```

Use all nine primes as tests. Keep upper bounds $`v_S,a_S`$ for
the masses of $`X,U`$ on each exact mask, starting with the
initial bounds of [§5](bounds.md).

**A bound combining all masks.** Let $`X_0`$ consist of the
elements of $`X`$ with empty mask. Its density is greater than
$`l_0=l-\sum_{S\ne\varnothing}v_S`$. If $`l_0>0`$, the difference
set $`X-X_0`$ is nonempty and misses $`U`$. Indeed any representation
of an element in this difference set makes a primitive triple
with two points of $`X`$, since one has empty mask.

Take the stabilizer of $`X-X_0`$ in $`D`$, of index $`d`$. Put
$`p_d=\prod_{p\in P,\ p\nmid d}(1-1/p)`$. Then $`X`$ occupies at
least $`1+\lfloor dl\rfloor`$ cosets and $`X_0`$ occupies at least
$`1+\lfloor dl_0/p_d\rfloor`$ cosets, using the nonzero digits
as in (5). Thus Kneser's theorem gives

```math
u\le1-\frac{1+\lfloor dl\rfloor+\lfloor dl_0/p_d\rfloor}{d}.
```

Maximize this over $`2\le d<601`$ prime to $`5610`$ and also include
$`1+1/601-l-l_0`$ for larger indices. The case $`d=1`$ is impossible
since $`U`$ is nonempty. This is `unit_cap` in the checker.
Take $`a`$ to be the minimum of $`\sum_S a_S`$ and this bound, using
only the former when $`l_0\le0`$.

**A round of updates.** With $`L`$ as in §5.2, set

```math
e_0=\frac1L\lfloor L D(h,a)\rfloor,\qquad w_0=1+e_0-2h.
```

Then $`e>e_0`$ and $`w>w_0`$. Discard the interval if
$`\sum_S v_S\le l`$ or $`a\le w_0`$, since $`W\subseteq U`$.
Otherwise use the following simultaneous updates from §5.

* Improve the bounds on $`X`$ using differences from $`W`$, with
  lower bound $`w_0`$ and source bounds $`a_S`$. This uses the
  exclusion of primitive triples in $`W`$ meeting $`X`$.
* Improve the bounds on $`U`$ using differences from $`X`$, with
  lower bound $`l`$ and source bounds $`v_S`$. This uses the
  definition of $`U`$.

Take the new bounds on $`X`$ to be their minima with those on $`U`$.
The functions `required` and `interval` of
[check.py](check.py) implement (8) and 24 rounds of updates,
stopping also at unchanged bounds. Recompute $`a,e_0`$ from the
final bounds. There are 89 surviving intervals.

### 8.2. Splitting $`W\setminus X`$

Divide $`W\setminus X`$ into two parts. The first consists of
all elements divisible by seven or thirteen. This part is
independent since a primitive triple cannot have two entries
sharing any prime. The other part is nonzero at both primes.
Discard some elements from this second part according to the
table, calling the remainder $`W'`$.

| Test | $`i`$ | Masks retained in $`W'`$ | Threshold | Intervals |
| :--- | :--- | :--- | ---: | ---: |
| `Wa` | $`0\ldots649`$ | size at most one | 300 | 49 |
| `Wb` | $`650\ldots689`$ | size at most one, or size two meeting $`\{19,23\}`$ | 292 | 40 |

The checker verifies that $`10000e_0`$ is at least the indicated
threshold in each surviving interval. We show that $`W'`$ is
independent. Apply the local estimates of [§§9–10](lattice.md)
to the function

```math
V=1_X+\tfrac13 1_{W\setminus X}.
```

Its mask masses are at most $`(2v_S+a_S)/3`$. Use the
coordinatewise largest bounds over the surviving intervals
in the corresponding row.

If there were a primitive triple in $`W'`$, all active primes
would belong to $`\{19,23,29,31,37,41,43\}`$. There are at most
three active primes for `Wa` and five for `Wb`,
since three size-two masks in the latter row could not be
pairwise disjoint. The local estimates bound
$`10000(3\mathbb E V-1)`$ by the threshold. This contradicts
$`3\mathbb E V-1=e>e_0`$.

### 8.3. Using the independent sets

Adjoin each retained part separately to $`X`$. Both unions are
independent since no primitive triple in $`W`$ meets $`X`$. By
[§7](bounds.md) both densities are at most $`T`$. Let $`\eta`$ be
the sum of the $`a_S`$ over discarded masks of the second part
in §8.2. This upper bounds the discarded density since
$`W\subseteq U`$. Hence

```math
x+w-\eta\le2T,\qquad e\le h+2T-1+\eta.
```

Discard the interval when $`D(h,a)\ge h+2T-1+\eta`$ by (8).
All remaining intervals have $`i\ge640`$.

We show both unions now have density at most $`345/1000`$. If
one were larger, §7 would put $`X\subseteq F`$ for the full
inverse image $`F`$ given there. For $`i\ge668`$, the witness
count of §7 gives $`U(X)\subseteq F`$, using

```math
c_{23}>2(T-668/2000).
```

This gives (S), a contradiction. For $`640\le i<668`$, take
sums of the occupied residues modulo twenty-three. Every
residue outside the pattern has at least two ordered
representations except the two endpoints of the sum of the
interval with itself. Thus outside $`F`$, apart from these two
residue classes, there are at least $`2c_{23}|D|`$ primitive
representations as a sum of two elements of $`F`$. Each missing
entry costs at most two representations, and
$`c_{23}>T-640/2000`$. This gives
$`u\le T+2/23`$. The checker verifies in each such interval
that $`D(h,T+2/23)\ge h+2T-1+\eta`$, again a contradiction.

Using the improved bound on both unions yields

```math
e\le E_i=h+2(345/1000)-1+\eta. \tag{9}
```

Discard the interval when $`D(h,a)\ge E_i`$.

### 8.4. A final bound on $`U`$

There are 17 remaining intervals. Choose $`J`$ from the table.
Delete from $`U`$ all elements with mask size above one or with
a mask not contained in $`J`$.

| Test | $`i`$ | Primes excluded from $`J`$ | Threshold | Intervals |
| :--- | :--- | :--- | ---: | ---: |
| `Ua` | $`673`$ | $`7,13,19,23`$ | 80 | 1 |
| `Ub` | $`674\ldots676`$ | $`7,13,19`$ | 110 | 3 |
| `Uc` | $`677\ldots679`$ | $`7,13`$ | 155 | 3 |
| `Ud` | $`680\ldots684`$ | $`7`$ | 200 | 5 |
| `Ue` | $`685\ldots689`$ | $`13`$ | 275 | 5 |

A primitive triple in the retained part would have at most
one active prime per entry, all in $`J`$. Apply the local
estimates of [§§9–10](lattice.md) to $`1_X`$ with the coordinatewise
largest $`v_S`$ among the intervals in the row. They bound
$`10000(3x-1)`$ by the threshold, impossible since
$`10000(3x-1)>15i-10000`$ and this last integer is at least the
threshold.

Thus the retained part is independent and has density at most
$`T`$ by §7. We have

```math
u\le a_*=T+\sum_{S:\ |S|>1\ \mathrm{or}\ S\not\subseteq J}a_S.
```

In every such interval the checker verifies $`D(h,a_*)\ge E_i`$,
contradicting (8) and (9). This proves (S). The function
`scenarios` performs the arithmetic of §§8.2–8.4 and
records the inputs to the local checks.
