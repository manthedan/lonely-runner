# Three projections at each prime

[Main results and proof index](README.md)

## 1. A block of primes

Take arbitrarily large $`x_0`$ along the sequence of the prime hypothesis, put $`H_0=\log\log x_0`$, $`R=\exp(H_0^8)`$ and let

```math
\mathcal B=\mathcal P\cap[R,x_0],\qquad H=\sum_{\mathcal B}1/p.
```

Then $`H\sim H_0`$ by the elementary prime harmonic estimate. Throughout this argument $`o(1)`$ means a quantity tending to zero along this sequence **after** passage to the limiting incidence. For a subset $`S`$ of $`\mathcal B`$ write $`P(S)=\prod_{p\in S}p`$.

Each remaining group parameter has set

```math
B=\{p\in\mathcal B:\beta_p>e_p\}.
```

The expected size is $`O(H)`$ by (6). Fix $`C_0`$ large and discard parameters with $`|B|>C_0 H`$ at cost $`O(C_0^{-1/2})`$ in the pairing by the contraction bound. We will prove vanishing in the limit at each $`C_0`$, and may send it to infinity last. Denote by $`\mu_B,\mu'_{B'}`$ the masses of the respective pieces, allowing further group restrictions. We use the tests from [Profiles §4](profiles.md#4-the-remaining-operator-assertion), with notation $`f_B,g_{B'}`$ for the pieces.

## 2. Projections and the forced outcome

For $`p\in\mathcal B`$ use normalized shifts in (3) over $`p^{-e_p}\mathbb Z_p`$ for $`E_0`$ and over $`p^{-e_p-1}\mathbb Z_p`$ for $`E`$. Work on $`E_0`$ and on $`l_p\in\mathbb Z_p`$. The local factors of our tests satisfy both conditions. Multiplication by the latter indicator commutes with both shift averages since $`p^{e_p+1}\mid v`$. Use $`D=1_{\{p\mid l_p\}}`$ temporarily at this prime. The following are mutually orthogonal projections summing to the identity on this subspace, all commuting with $`C`$:

```math
A_p=E,\qquad L_p=
\begin{cases}
  (1-E)D(1-E)/(1-1/p),&\nu_p(v)=e_p+1,\\
  (1-E)D,&\nu_p(v)>e_p+1,
\end{cases}
\qquad N_p=1-A_p-L_p.
```

These are [the incidence projections](../relative-allocation/channels.md#3-three-outcomes-per-bad-prime) with the shift magnitude rescaled. In the first case $`DED=D/p`$ and $`EDE=E/p`$ on the stated subspace, by counting residues. In the second case $`D`$ commutes with $`E`$.

Specify all outcomes by $`A\subset T\subset\mathcal B`$, recording $`A_p`$ at $`p\in A`$, $`L_p`$ at $`p\in T\setminus A`$ and $`N_p`$ off $`T`$. Write $`\Pi_{T,A}`$ for their product. These operators commute with group restrictions. At every prime of $`B`$ we have $`A_p f_B=f_B`$, and similarly for the second vector and $`B'`$. Hence **both sets must be in $`A`$** for their ordinary projected pairing to contribute. We will also impose vertical conditions, keeping this property by omitting the forced primes of a vector from its own condition.

## 3. The common vectors

Let $`U_q`$ denote (3) with zero shift. The map with entries

```math
f\longmapsto U_{1/P(A)}\Pi_{T,A} f
```

over all patterns preserves norms on the current subspace in the direct sum, and intertwines $`C`$ with its componentwise action. For a piece $`f_B`$, up to total squared error $`O(\mu_B/R)`$, the entries are

```math
1_{\{B\subset A\}}\sqrt{\mu_B\kappa_T P(B)}
\,e^{-i\tau\log P(A)}\,F_{T,B},\qquad
\kappa_T=\prod_{p\in T}p^{-1}
\prod_{p\in\mathcal B\setminus T}(1-1/p)^2. \tag{8}
```

Here $`F_{T,B}`$ is independent of $`A`$. Its real test is that of $`f`$ in the log coordinates. Its other factors, including the group restriction, have bounded norm after the indicated normalization. For different $`B`$ they are orthogonal. These statements also hold on the other side with its own masses. Omit zero masses.

For verification, at $`p\notin B`$ the shift coefficient divided by $`p^{e_p}`$ is a unit. Fourier transform the finite sparse variable at this prime, writing $`\xi_p`$ for its dual. Haar measure and characters are normalized so $`1_{\mathbb Z_p}`$ is its own transform. On the local reference factor $`1_{\mathbb Z_p}(\xi_p)1_{\mathbb Z_p}(l_p)`$ the three projections may be replaced respectively by the indicators

```math
1_{\{p\mid\xi_p\}},\qquad 1_{\{p\mid l_p\}},\qquad
1_{\{\xi_p,l_p\in\mathbb Z_p^\times\}}
```

times the reference factor. This is [the local estimate and norm comparison](../relative-allocation/channels.md#4-the-vectors-independent-of-the-auxiliary-observations), with the unit having no effect on the character average. The sum of the three squared errors is $`O(p^{-2})`$, and tensoring over the primes costs $`O(\sum_{p\ge R}p^{-2})`$ in squared norm. The simultaneous dilation $`U_{1/p}`$ sends the first ideal component to the second with common size $`p^{-1/2}`$ and with the indicated real phase. At $`p\in B`$ we keep the exact first component, already of norm one. Its transformed local vector is fixed because the choice is forced. All changes by units at other primes leave our factors invariant, including the original retention factors. Thus the finite norms give exactly (8), with the remaining fixed factors bounded independently of the block.

At fixed $`B`$ the ideal squares in (8) have the following product weights apart from the fixed global norm. At the forced primes the outcome has weight one. At every remaining prime the three weights are

```math
p^{-1},\quad p^{-1},\quad (1-1/p)^2.
```

In particular both actual and ideal pattern weights have exponential moments bounded by $`\exp(O_{C_0,t}(H))`$ at any fixed $`t>0`$ for $`|T|`$. For the actual weights, $`A_p`$ has probability $`1/p`$ and $`L_p`$ probability $`1/p+O(1/p^2)`$ at the unforced primes, by the formulas above. All these statements refer to a single piece, divided by the squared norm of that piece.

## 4. A physical count of vertical divisibilities

On the first piece define

```math
L_B(l)=\#\{p\in\mathcal B\setminus B:p\mid l_p\}.
```

For any integer $`j`$, the entries obtained on multiplying the test by $`1_{\{L_B=j\}}`$ are given by (8) times $`1_{\{|T\setminus A|=j\}}`$, with total squared error $`O(\mu_B/R)`$. This includes any simultaneous real dilation applied to the test.

Indeed insert $`e^{i\theta D}`$ in the local factor at each unforced prime, and compare to multiplying the $`L_p`$ component by $`e^{i\theta}`$. If $`f_0`$ is the local unit reference factor, then

```math
\|D f_0\|^2=1/p,\quad
\|L_p f_0\|^2=1/p+O(1/p^2),\quad
\langle D f_0,L_p f_0\rangle=1/p+O(1/p^2).
```

For the last identity expand the projection, using $`EDE=E/p`$ in the first case of Section 2 and $`\langle D f_0,E f_0\rangle=1/p^2`$ in both cases. Thus the two local vectors in the three-output space have inner product $`1+O(1/p^2)`$ uniformly in $`\theta`$ and norm one. Multiplying over primes and using (8) gives the assertion by taking a Fourier coefficient. The exponential moment bound for the actual vector with this restriction remains true, with the original squared norm used for normalization. Indeed $`A_p,L_p`$ together have probability $`O(1/p)`$ on $`e^{i\theta D} f_0`$, by the triangle inequality, and one may again take the Fourier coefficient.

These estimates will be used with [the coincidences among subset logarithms](aliases.md) and [the inserted terms](completion.md).
