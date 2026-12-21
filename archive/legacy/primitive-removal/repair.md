# Farey gaps and repair

[Main results and proof index](README.md)

We prove Theorem 1 using Theorem 2. Write $`V=V_N`$ and suppose on a subsequence at least $`\epsilon N`$ additions are needed. Take $`0<\delta<\min(\epsilon/8,1/4)`$. First include all positive labels at most $`\delta N`$ and all in $`[(1-\delta)N,N]`$, at cost less than $`\epsilon N/2`$ for large $`N`$. Call the enlarged list $`V'`$.

## 1. Finding many disjoint sets of absences

For each time missed by the strict hits of $`V'`$ put

```math
H(t)=\{m\in[1,CN]\cap\mathbb Z:\|mt\|<1/N\}.
```

This set is nonempty by the circular pigeonhole principle. Use a Farey interval of order $`N`$ containing $`t`$,

```math
\frac aq\le t\le\frac br,\qquad bq-ar=1,\qquad q,r\le N,\quad q+r>N.
```

For clarity, the Farey partition starts at order one with $`0/1,1/1`$. Between neighbors with determinant one, any interior reduced fraction has a numerator-denominator vector which is a positive integral combination of the two endpoint vectors, by inversion of the unimodular matrix. Hence the first insertion is their mediant and both resulting determinants are one. This proves the listed properties by induction. Conversely every ordered coprime pair $`q,r\le N`$ with $`q+r>N`$ gives exactly one such gap. Solve $`ar\equiv-1\bmod q`$ with $`0\le a<q`$ and put $`b=(ar+1)/q`$. The endpoints are in $`[0,1]`$ and no interior fraction has denominator at most $`N`$.

Put $`X=q/N`$, $`Y=r/N`$ and $`t=a/q+s/(qr)`$ with $`0\le s\le1`$. The label $`q`$ hits strictly for $`s<Y`$ and $`r`$ hits strictly for $`s>1-X`$. These ranges together cover the gap. If $`q\le\delta N`$, then $`r>(1-\delta)N`$ and both are available in $`V'`$. Likewise for $`r\le\delta N`$. So both $`X,Y`$ exceed $`\delta`$.

Write a possible label and its nearest numerator as

```math
(m,n)=u(q,a)+v(r,b).
```

The horizontal and signed vertical coordinates are

```math
h_p=m/N=uX+vY,\qquad
N(mt-n)=us/Y-v(1-s)/X,\qquad p=(u,v).
```

Opposite nonzero signs for $`u,v`$ give vertical absolute value at least one. Thus every strict hit with positive label has $`u,v\ge0`$ and $`p\ne(0,0)`$. In particular $`H(t)`$ has bounded cardinality. All the candidates lie in the fixed set

```math
\mathcal P=\{(u,v)\in\mathbb Z_{\ge0}^2:0<u+v\le 2C/\delta\}.
```

The same set will suffice when $`X,Y>\delta/2`$.

Take a maximal family of pairwise disjoint $`H(t)`$ over the missed times. Adding their union would supply strict hits at every time by maximality, so this family has $`\gg N`$ members. All constants may depend on $`C,\epsilon`$.

## 2. A polygon for a fixed pattern

For each chosen time sort $`\mathcal P`$ into four parts.

* Put $`p`$ in $`E`$ when $`h_p>C`$.
* Among the rest put $`p`$ in $`H`$ if it gives a strict hit. In particular $`uq+vr`$ is absent from $`V'`$.
* For the remaining points put $`p`$ in $`A`$ if $`R_p\le s`$ and in $`B`$ if $`s\le L_p`$, using

```math
L_p=\frac{vY-XY}{h_p},\qquad R_p=\frac{vY+XY}{h_p}.
```

Indeed the strict hit interval is $`L_p<s<R_p`$.

Keep a subfamily of size $`\gg N`$ with one common pattern. For $`p=(u,v)\in A`$ we have $`u\ge1`$ since $`R_p\le1`$. For $`p'=(u',v')\in B`$ we have $`v'\ge1`$ since $`L_{p'}\ge0`$. For every such pair we have

```math
R_p\le L_{p'}\quad\Longleftrightarrow\quad
h_p+h_{p'}\le uv'-vu'. \tag{1}
```

Cross multiplication cancels a positive factor $`XY`$.

Use the open polygon $`D`$ defined by

```math
\delta/2<X,Y<1,\quad X+Y>1,\quad
h_p>C\ \ (p\in E),\qquad
h_p+h_{p'}<uv'-vu'\ \ (p\in A,\ p'\in B).
```

Every input pair lies in its closure, and $`D`$ is nonempty. Indeed at that pair replace $`(X,Y)`$ by $`(1-\lambda)(X,Y)`$ for any sufficiently small $`\lambda>0`$. The strict lower bounds persist and (1) becomes strict since $`h_p+h_{p'}>0`$. This step handles simultaneous contacts and endpoints, including a possible equality $`q=N`$ or $`r=N`$. No bound from below on this particular $`\lambda`$ is needed.

At every point of $`D`$ the interval

```math
\max\big(\{0\}\cup\{R_p:p\in A\}\big)
  <s<
  \min\big(\{1\}\cup\{L_p:p\in B\}\big) \tag{2}
```

has positive length. Indeed $`R_p<1`$ for $`u\ge1`$ since $`Y<1`$ and $`L_{p'}>0`$ for $`v'\ge1`$ since $`X<1`$. The other comparisons follow from (1). We do not require the members of $`H`$ to remain hits at a new point.

## 3. Applying removal

Use Theorem 2 with the forms $`L_{(u,v)}(q,r)=uq+vr`$ for $`(u,v)\in H`$ and with every mask equal to $`\mathbb Z\setminus V'`$. Here the subscripted linear forms in Theorem 2 are separate from the left endpoints in §2. The set $`H`$ is nonempty and each form takes distinct values across the retained family by disjointness. The input pairs are primitive.

We obtain $`\gg N^2`$ coprime pairs $`(q,r)`$ with $`(q/N,r/N)`$ in a fixed compact subset of $`D`$ and with all the specified labels absent. They give distinct Farey gaps. On this compact set (2) has length bounded below by continuity. At these times no label in $`V'`$ hits strictly. The points of $`E`$ are too high, those in $`H`$ are absent and those in $`A,B`$ miss. No other strict hit is possible by §1. Each gap thus gives $`\gg1/N^2`$ of missed measure, ignoring finitely many equality points. Summing contradicts $`p_N(V)\to0`$ and proves Theorem 1.
