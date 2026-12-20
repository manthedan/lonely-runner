# Coordinates at two hits

[Main results and proof index](README.md)

Use the [notation of the theorem](README.md#1-the-divisor-gap). Suppose on a subsequence the expected score subject to (1) is bounded below by a fixed positive constant. Truncate the sum of the scores at a fixed bound, at negligible cost by uniform integrability. Retain the triples for one specified pair of positions with $`x>y`$, interchanging the positions if necessary. Choose one witness $`d`$ per record $`(x,y,z,a,b,c)`$. It does not depend on the time. For this pair $`W\ge N^{3\delta}`$ by (1).

## 1. An integer displacement and a real parameter

Fix $`x,y`$. Write $`X=x/\gamma`$, $`Y=y/\gamma`$, and take $`P,Q\in\mathbb Z`$ with $`XQ-YP=1`$. Put

```math
J=X n_y-Y n_x,\qquad
n_x=P J+X l,\qquad n_y=Q J+Y l.
```

These are all solutions at displacement $`J`$. Changing $`l`$ by $`\gamma`$ changes the time lift by one. In particular we use $`l\bmod\gamma`$. Distinct centers give $`0<|J|\le 2TW`$.

For fixed $`J,l`$ use the parameter

```math
v=N(x t-n_x) W/J.
```

All the errors at the pair and at any possible extension are determined up to the same scale by $`v`$. In fact, writing $`e_i=N(i t-n_i)`$, we have

```math
e_x=\frac{J}{W}v,\qquad
e_y=\frac{J}{W}\left(\frac YX v-1\right),\qquad
e_z=-\frac{a e_x+b e_y}{c} \tag{4}
```

when $`n_z=-(a n_x+b n_y)/c`$ is integral. In particular a change of $`J`$ to a new nonzero displacement of smaller magnitude at this $`v`$ preserves all three error tests, as long as the new numerators are integral. This works independently for each extension.

The time element in these coordinates is

```math
N^2\,dt=\frac{|J|}{W}\frac{dv}{\gamma W}, \tag{5}
```

using positive measures. Indeed $`x=\gamma N W`$. For a fixed pair of labels these parameter intervals for different $`J,l`$ count disjointly modulo one, up to endpoints, since each individual numerator is unique for a given time lift. Their time lengths are at most $`2T/(N^2\gamma W)`$ by just the hit at $`x`$.

Discard $`|J|<\eta W`$ for a sufficiently small fixed $`\eta>0`$, costing $`O(\eta)`$ expected score by the last bound, the score cap, and summation over all pairs. Now $`|v|\le T/\eta`$. Also discard times with more than $`K`$ individual hits, at cost $`O(1/K)`$ by the original first moment and the cap. Choose $`K`$ sufficiently large. The two chosen labels are henceforth each among the first $`K`$ labels in increasing order divisible by their respective reduced center denominators. Indeed every smaller label divisible by that denominator gives a hit at the same center. This condition is called the rank bound. It depends just on $`(n_x,x)`$ and $`(n_y,y)`$ for this pair.

## 2. The residue coordinate

Take a fixed $`\epsilon>0`$ sufficiently small compared with $`\delta`$ and the parameters so far. Put $`B=N^\epsilon`$. For any nonzero integer $`k`$ write $`[k]_B`$ for the positive part of $`|k|`$ supported on primes at most $`B`$, with all multiplicities. Write

```math
S=[J]_B,\qquad U=J/S.
```

Discard the cases

```math
S>N^{\delta/4}\qquad\text{or}\qquad (U,xy)>1. \tag{6}
```

These cost $`O_\delta(\epsilon)+o(1)`$ in expected score. Indeed, under the pair bound of §1 any divisibility by $`r`$ of $`J`$ costs $`O(1/r)`$ after summing the pairs, by counting nonzero multiples in the allowed ranges. Thus the integrated cost weighted by $`\log S`$ is $`O(\sum_{p\le B}(\log p)/(p-1))=O(\log B)`$. For the second event each pair has only $`O_{C,\epsilon}(1)`$ candidate prime divisors of $`xy`$ above $`B`$, and each costs $`O(1/(B N^2))`$ at that pair. The retained expected score still has a fixed positive lower bound.

Now take the residue

```math
l_0\equiv U^{-1}l\pmod\gamma.
```

This uses the full modulus $`\gamma`$, including any prime divisors above $`B`$. For fixed $`S,l_0`$ we have

```math
n_x\equiv U(P S+X l_0)\pmod x,\qquad
n_y\equiv U(Q S+Y l_0)\pmod y.
```

As $`U`$ is a unit at both labels, the two gcds in the rank bound are fixed, even for large primes dividing $`\gamma`$.

## 3. Each extension

Index extensions at $`x,y`$ by $`i`$, using subscript $`i`$ on $`z,a,b,c,c_*,u,d`$ as needed. For an individual extension put

```math
A=aP+bQ,\qquad D=aX+bY=-c z/\gamma.
```

The order of $`D`$ modulo $`c`$ is $`u=\gamma/(\gamma,z)`$. Hence $`(D,c)=c_*`$, and $`(A,D,c)=1`$ since the change from $`(a,b)`$ is unimodular. The condition on the new numerator is

```math
c\mid A J+D l. \tag{7}
```

In particular $`c_*\mid J`$. Define the positive integers

```math
m=c_*/[c_*]_B,\qquad d'=d/[d]_B,\qquad r=m/d'.
```

For any extension used on the retained inputs, $`(m,xy)=1`$ by (6). Every prime of $`c`$ above $`B`$ dividing $`c`$ to a higher power than in $`c_*`$ divides $`u`$, hence divides $`\gamma`$, and has valuation zero in $`c_*`$. Therefore $`m`$ is coprime to $`c/m`$. When $`S,l_0`$ are given, (7) is equivalent to

```math
m\mid U,\qquad
c/m\mid A S+D l_0. \tag{8}
```

Indeed $`D\gamma`$ is a multiple of $`c`$. Thus $`A J+D l`$ is congruent to $`U(A S+D l_0)`$ modulo $`c`$, and $`U`$ is a unit modulo $`c/m`$ because all the latter primes are at most $`B`$ or divide $`\gamma`$. This gives (8) in both directions.

Finally $`[d]_B\mid S`$ and (1) yield

```math
d'\ge N^{3\delta/4},\qquad
r(d')^2=m d'\le W N^{-\delta}. \tag{9}
```

In particular two extensions with the same $`r`$ satisfy $`r d'_i d'_j\le W N^{-\delta}`$ by taking the geometric mean. This is the reason to retain the factor $`r`$ in the next step.
