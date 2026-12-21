# Pairing at chosen divisors

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-modular-slopes). Suppose along a subsequence there is a counterexample to the smooth count for fixed $`\pi`$ as in (3). Fix the parameters $`D,\mu,\pi`$ and the two original lists along this sequence. We allow new records and coefficients satisfying (2), with both largest prime factors at most $`N^{\pi+o(1)}`$, and with either endpoint of the equation drawn from $`V_1`$. The anchor always belongs to $`V_0`$. The exponent $`h`$ may vary. Continue to require $`h+D>0`$ and count each record just once.

Among these families with

```math
\#\text{records}=N^{2+h+D+e+o(1)},\quad e\ge0,
```

maximize $`e`$, then $`h`$, allowing further subsequences. This is possible by the usual diagonal selection. The [short-product estimate](short.md) gives $`h\ge A`$ throughout, so no limit falls into the excluded case $`h=D=0`$. All exponents are bounded by the size hypotheses. For the first supremum take one sufficiently late term from each sequence approaching it, ensuring that every exponent error tends to zero and taking a subsequence for $`h`$. Repeat for the second supremum among sequences with that exact limiting $`e`$. The maxima apply in particular to any new family constructed on a further subsequence. Choose one witnessing $`b,c`$ per record and fix their signs by restriction to a family of the same count exponent.

## 1. Assigning divisors

Assign $`u\mid |b|,\ v\mid |c|`$ with fixed limiting exponents and

```math
2h-2A<t=[uv]<A. \tag{9}
```

These assignments can first be made on any subfamily of the same count exponent. We analyze any such choice. The settings are $`(x,d,y,u,v)`$ as in [the key lemma](keys.md). Indeed $`t+D<h+D\le1`$.

At each setting we allow additional factors $`F\mid b/u,\ E\mid c/v`$ specified by the setting, meaning that only subpower lists are needed. On a further family of the same count exponent choose such positive factors with

```math
s=[F E]
```

as large as possible. Use the same diagonal convention as above. Fix one factor pair at each setting by keeping a most productive choice, again losing only a subpower factor. Write

```math
b=u F R,\qquad c=v E S,\qquad
\theta=t+s,\qquad \beta=[|R S|]=2h-\theta.
```

Use fixed exponents for the factors. Take a dyadic range of the remaining degrees of the settings carrying a family of the same count exponent, and denote those degrees by $`N^{r+o(1)}`$. There are at most $`N^{2+t+o(1)}`$ settings since $`d\mid x`$, so

```math
r\ge h+D+e-t>D. \tag{10}
```

At a setting, $`R,S`$ give $`z`$ up to $`N^{D+o(1)}`$ choices by (2), since the congruence fixes its residue modulo $`Q`$ up to subpower choices. Thus $`\beta>0`$. Also $`\beta<2A=\mu-1`$ by (9).

Restrict further to a dyadic range $`N^{l+o(1)}`$ of the key multiplicity $`m(K)`$ containing a family of the same exponent. Use multiplicities among the settings of the preceding degree range. This restriction retains entire keys and settings. Since there are now $`N^{2+h+D+e-r+o(1)}`$ settings, (7) gives

```math
2+h+D+e-r+l\le 2+t+D,\qquad
l\le r-h-e+t. \tag{11}
```

Both inequalities are strict if $`D>0`$ or $`l>0`$.

## 2. The projected congruence

Pair records at the same setting, taking all ordered pairs. These number $`N^{2+h+D+e+r+o(1)}`$. We can require

```math
(R_1,R_2),(S_1,S_2)\le N^{o(1)}.
```

Indeed if at some fixed positive exponent cutoff the bad pairs had this same count exponent on a subsequence, one gcd test alone would do so. At each setting choose a first record with the largest number of corresponding bad partners. This leaves $`N^{2+h+D+e+o(1)}`$ second records, since the first record count per setting is at most $`N^{r+o(1)}`$. The divisors of its tested residual give a subpower list at that setting. Thus we can enlarge the specified factor $`F`$ or $`E`$ by a divisor of positive exponent on this family, contradicting maximality. Send the cutoff to zero slowly.

Multiplying the original congruences by $`R_2,R_1`$ and subtracting gives

```math
B_1 z_1\equiv B_2 z_2\pmod Q,\qquad
B_1=(v E,Q)S_1 R_2,\qquad B_2=(v E,Q)S_2 R_1. \tag{12}
```

The common prefactor restores the modulus on dividing out $`v E`$. It is subpower. The two coefficients have exponent $`\beta`$, obey the prime bounds and have subpower gcd with $`Q`$ and each other. Use the pair exclusions above and $`(R_i,S_i)\le N^{o(1)}`$. In particular $`z_1\ne z_2`$ for large $`N`$. Otherwise the congruence and $`\beta<\mu-1\le\mu-D`$ give $`B_1=B_2`$, impossible.

## 3. Counting the projections

Count distinct tuples $`x,d,z_1,z_2,B_1,B_2`$ from (12). To bound their multiplicity, guess the subpower common prefactor and factor the two coefficients to obtain $`R_1,S_1,R_2,S_2`$ up to subpower choices. Guess $`F,E`$ at cost $`N^{s+o(1)}`$. The key (6) is now recovered up to subpower choices. Indeed $`g=(v,Q)`$ costs subpowers and

```math
F R_1\frac{u y}{v/g}\equiv g E S_1 z_1\pmod{Q/g}.
```

Here $`(F R_1,Q)`$ is subpower. Use the $`N^{l+o(1)}`$ settings of this key to recover the two original records, since the two remaining labels are specified. Thus the tuple count has lower exponent

```math
2+h+D+e+r-s-l\ge 2+\beta+D+2e \tag{13}
```

by (11), with strict improvement when (11) is strict.

At fixed labels $`x,d,z_1,z_2`$ the number of possible coefficient pairs is at most

```math
N^{(2\beta-\mu+D)_++o(1)}.
```

Indeed their ratios lie in a range of length $`N^{o(1)}`$, and distinct ratios have spacing at least $`Q N^{-2\beta-o(1)}`$ by taking cross determinants and using $`(z_1,Q)\le N^{o(1)}`$. The subpower common gcd bounds the choices at a ratio. There are at most $`N^{3+o(1)}`$ settings of the labels since $`d\mid x`$. Thus

```math
\beta+D+2e\le1+(2\beta-\mu+D)_+.
```

A positive part would force $`\beta\ge\mu-1+2e`$, impossible. Hence the tuples in (13) have at most subpower multiplicity per projected record and $`\beta+D\le1`$.

The projected records therefore satisfy (2) at exponent $`\beta`$. The maximality of $`e`$ gives $`2e\le e`$, so $`e=0`$ and (11) cannot be strict. It follows that $`D=l=0`$ and $`r=h-t`$. Then maximality of $`h`$ gives $`\beta\le h`$ and hence

```math
\theta=t+s\ge h. \tag{14}
```

We have proved two consequences whenever an assignment (9) exists on the maximizing family or a subfamily of the same exponent.

* Necessarily $`D=e=0`$. There are $`N^{2+t+o(1)}`$ distinct settings by the degree $`N^{h-t+o(1)}`$ on the retained records. This lower bound applies also before the selections of §1.
* On some further family of the same exponent there are specified factors $`F,E`$ satisfying (14).

The first conclusion applies again to a different divisor assignment on that further family.
