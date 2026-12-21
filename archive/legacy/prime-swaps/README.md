# A mixed third moment under prime exchanges on one sparse list

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a mixed third moment for arbitrary subsets of a product of sets of primes, or more generally when exchanging one prime divisor for another enlarges a sparse list by a controlled amount. The proof allows arbitrary intervals depending on each speed, including an unrestricted choice of subsets with a fresh election after selection. It works at all polynomial heights.

## 1. Setting

Take $`N\to\infty`$. Use two lists $`W,V`$, each of at most $`N`$ distinct positive integers, each of polynomial size and additive energy $`o(N^3)`$. They can overlap. Use uniform time $`t`$ modulo $`N!`$. On a list retain a hit at label $`w`$ and numerator $`n`$ if its scaled error $`N(wt-n)`$ belongs to an interval depending on $`w`$ in a fixed bounded window and its mask $`f_w(n)`$ equals one. Intervals may be empty. Use least-speed election, separately on the two lists. That is, at each rational center $`n/w`$ retain only the least positive label producing that center, before the interval test. We also allow any zero-one masks as in the [conditional pair theorem](../slope-colors/README.md#1-statement), retaining at most one label per center in each list and satisfying

```math
f_w(n+w)=f_w(n),\qquad f_w(d n)\le f_w(n)
  \quad(n\in\mathbb Z,\ d\in\mathbb N,\ d\ge1).
```

Write $`m_1,m_2`$ for the limiting means and $`Y`$ for the count of ordered pairs of retained hits at distinct centers in the real lift, one from each list.

Use one fixed layer of an [observed presentation](../marked-profiles/README.md#1-counts-and-profiles) of horizontal dimension at least two and polynomial size bounds in fixed windows. Let $`T`$ count columns on the layer with an arbitrary horizontal selection in a fixed bounded window, a bounded scaled error interval depending on the index, and numerator condition $`m\mid l`$ for fixed $`m\ge1`$. For the marker speed $`v=s_N i+h_N`$ at index $`i`$ call a prime eligible if it does not divide $`m`$ and some coefficient, including the offset, is a unit modulo that prime in the profinite limit. We work in joint limiting laws after extraction.

## 2. Hypotheses on prime exchanges

Use a sequence of finite collections of pairwise disjoint sets of eligible primes

```math
S_j\subset[P_j,2P_j],\quad k_j=|S_j|\ge P_j^{3/4},\quad
H_j=\sum_{p\in S_j}\frac1p,\qquad H=\sum_j H_j.
```

Each collection is fixed before the limit in $`N`$. Require $`\min_j P_j\to\infty`$ and $`H\to\infty`$ along the sequence of collections. For a label $`w`$ put

```math
D_j(w)=\{p\in S_j:p\mid w\},\qquad
A(w)=\sum_{j:D_j(w)\ne\varnothing} H_j.
```

Require for some fixed $`\theta>0`$

```math
\limsup_{N\to\infty}\frac{\#\{w\in W:A(w)<\theta H\}}N=o(1).
\tag{1}
```

Write $`W_0=\{w\in W:A(w)\ge\theta H\}`$, and form the union

```math
U=\left\{\frac qp w:w\in W_0,\ p\in D_j(w),\ q\in S_j,\
j\text{ arbitrary}\right\}.
```

Include $`q=p`$. Suppose

```math
\limsup_{N\to\infty}\frac{|U|}{NH}=o(1). \tag{2}
```

**Theorem.** Under (1) and (2) we have

```math
\mathbb E[YT]=m_1m_2\mathbb E T. \tag{3}
```

Only the first list has hypotheses on its prime divisors. The limiting expectation is taken after passage to the joint law.

For a more general version define $`\alpha_{jp}(w)`$ for $`p\in S_j`$ to be zero except when $`w\in W_0`$ and $`p\mid w`$, in which case put

```math
\alpha_{jp}(w)=\frac{H}{A(w)|D_j(w)|},\qquad
\lambda_{jp}(u)=\sum_{q\in D_j(u)}
\alpha_{jp}(p u/q), \tag{4}
```

where the definition of $`\lambda`$ applies to all $`u`$. We may replace (2) by

```math
\limsup_{N\to\infty}\frac1{NH}
\sum_{u\in U}\left(\sum_{j,p\in S_j}
  \frac{\lambda_{jp}(u)^2}p\right)^{1/2}
  =o(1). \tag{5}
```

Indeed $`\lambda_{jp}(u)\le2/\theta`$ since exchanging one prime changes the number of distinct prime divisors in that set by at most one. Also,

```math
\sum_{u\in U}\sum_{j,p\in S_j}\frac{\lambda_{jp}(u)}p
  =\sum_{w\in W_0}\sum_{j,p\in S_j}
\alpha_{jp}(w)\frac{|S_j|}p
  \le 2 N H.
```

Cauchy–Schwarz therefore gives (5) from (2).

More generally one may omit selected terms $`(w,j,p,q)`$ in forming $`U`$ and in $`\lambda`$, provided

```math
\limsup_{N\to\infty}\frac1{NH}
\sum_{\text{omitted }(w,j,p,q)}
  \frac{\alpha_{jp}(w)}p=o(1). \tag{6}
```

Keep the original $`A,\alpha`$ in this relaxation.

## 3. Examples

Suppose there is an infinite sequence of disjoint sets $`S_j`$ as above with $`P_j\to\infty`$ and $`\sum_j H_j=\infty`$. The dyadic prime intervals give such sets when the layer coefficients have gcd one. For a number of initial sets tending to infinity with $`N`$, take all products

```math
b\prod_j d_j
```

with $`b`$ from any common base list and each $`d_j`$ a product of a prescribed positive number $`r_j`$ of primes from $`S_j`$, allowing repetition. Use any subset $`W`$ subject to §1 and assume the entire product set has size $`O(N)`$. Take the bases coprime to the displayed prime sets. Then (1) and (2) hold with $`\theta=1`$ by using finite tails with growing harmonic sum. Every exchanged label is still in the product set. There is no bound on the number of different subsets chosen along the rows of a product and no cross-group election hypothesis. A common arbitrary integer factor may also be included in the bases if it uses no primes of the sets in the collections.

If instead each $`d_j`$ is squarefree and $`r_j/|S_j|\to0`$, the same conclusion holds. Omit exchanges with $`q\mid w`$. Their contribution in (6) is at most $`2\sup_j r_j/|S_j|`$ over the current tail, and all remaining exchanges stay in the given product set.

For instance one can make examples at polynomial heights by letting the number of sets grow sufficiently slowly that all products $`d=\prod_j d_j`$ and the product $`Q`$ of the primes used are $`N^{o(1)}`$. For $`M`$ distinct products $`d`$ use $`\lfloor N/M\rfloor`$ bases $`1+Q a`$ with $`a`$ chosen uniformly without replacement from $`[1,N^5]`$. Factorization gives distinct labels. In the expected additive energy, an equality that is nonconstant in some base variable costs $`O(N^{-5})`$ per ordered quadruple by conditioning on the other variables. An identity in all variables uses at most two distinct bases and gives at most $`N^{2+o(1)}`$ quadruples. Some choice therefore gives a sparse set.

## 4. Argument and checks

* [Transport](transport.md) inserts the average congruence $`q\mid n_2-w_2 l/v`$ for the second numerator at unit marker speeds. A change of time by $`p/q`$ moves the first speed from $`pb`$ to $`qb`$. The second congruence now uses $`p`$. Its effect on the second mask is controlled by the sum of single-prime changes.
* [Averaging](averaging.md) removes the new congruence by bounding the combined error at each possible first label $`u`$, including overlaps of masks from different exchanges. The remaining expression uses complete prime families as $`q`$ varies, so the [mixed estimate on such families](../prime-families/README.md#1-statement) applies.

Run the independent finite checks with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
