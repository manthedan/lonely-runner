# Wave 64C · Early arrival from speed dispersion

Step 1 [definitions]. Take \(k\ge7\) distinct positive real speeds from a common start, divided by their minimum.
Put \(D=k+1,\ d=1/D,\ p=2d\). Let \(\tau\) be the first time with all \(\|vt\|\ge d\) (distance to integers), or infinity.
Time counts slowest laps. Write \(S_k\) for the unrestricted supremum. All bounds also apply to integer speeds before normalization.

## Two quadrature inequalities

Step 2 [1]. On \([0,1]\) put \(w(t)=60t^2(1-t)^3,\ f(t)=(1-t)^4(1+8t)\), both zero outside.
Then \(\int w=1,\ \max w=w(2/5)<21/10,\ I=\int t^2 f(t)\,dt=1/105+8/280\).
For \(0\le x\le1/8\) average over \(e=\pm x\) with equal weights, counting both signs at zero. With \(j\) positive integral,
\[
 \mathbb E\sum_j w((j+e)/y)\le y\quad(y>0),\qquad
 \mathbb E\sum_j (j+e)^2 f((j+e)/y)\ge I y^3-x^2\quad(y\ge8).
\]
For \(y<1\) only \(1-x\) can contribute, requiring \(y\ge7/8\) and then \(w\le60/8^3\) there.

Step 3 [2, exact certificate]. For the first and second signs respectively let \((a,n)=(1,6),(8,8)\).
Write \(y=a+N+r\) with integer \(N\ge0\), take \(x=q/8\) and \(r=xs,x+(1-2x)s,1-xs\) on three unit squares \(q,s\in[0,1]\).
Multiply the claimed nonnegative differences by \(2y^5\). Each is polynomial of degree at most \(n\) in each of \(N,q,s\).
Indeed the last indices for \(+x,-x\) are \(a+N\) plus respectively \((-1,0),(0,0),(0,1)\), with zero summands immaterial.
Before substituting \(r\), summands have total degree at most \(n-1\) and summing powers raises degree by at most one
(by telescoping successive powers). The replay interpolates on \(N=i,q=j/n,s=l/n\) for \(0\le i,j,l\le n\).
Use ordinary powers in \(N\), Bernstein basis of degree \(n\) in each bounded variable. The coefficient at index \(b\) for \(z^h\)
is \(\binom bh/\binom nh\) by the binomial theorem. All six minimum coefficients are zero. This proves both signs everywhere.

## BARRIER_W64C_DENSITY · Optimal time order for individual train budgets

Step 4 [1–3]. On scaled time \(u=t/T\in[0,1]\), any probability density \(g\) pays for positive centers at frequency \(y=vT\)
the mass of \(\bigcup_{j\ge1}\{|yu-j|<d\}\). Dividing by \(p\) gives
\(J(y)=y^{-1}\mathbb E\sum_{j\ge1}g((j+e)/y)\) for uniform \(e\in[-d,d]\), extending by zero.
For \(g=w\), Step 2 gives \(J\le1\). The common initial interval \(u<d/T\) costs at most \(20(d/T)^3\),
so both it and each positive train cost at most \(p\) at \(T=(10d^2)^{1/3}\).

Step 5 [2–4]. Conversely allow even \(d\)-dependent densities with \(J(y)\le1\) for all \(y>0\).
For \(0<z\le1/2,\ B=8/z\), integrate \(1-J(y)\) against \(y^2 f(y/B)\) from zero to \(B\).
This gives at least \((7/8)^3(15/16)^4/3>1/8\) from \(y<7/8\) alone. Substitution \(u=(j+e)/y\) in the nonnegative sum gives
\[
 1/8 < \int_0^1 g(u)\left[B^3 I-u^{-3}\mathbb E\sum_{j\ge1}(j+e)^2 f((j+e)/(Bu))\right]du
 \le B^3 I\int_0^z g + d^2 z^{-3}.
\]
The last bound uses Step 2 for \(u\ge z\). Hence \(z^3<8(512 I\int_0^z g+d^2)\).
Taking \(z=\min(1/2,d/T)\), initial cost at most \(p\) forces \(T=\Omega(d^{2/3})\) as \(d\to0\).
This sharp obstruction concerns the individual budgets only.

## THM_W64C_DISPERSION · A median cut with a quantitative time bound

Step 6 [1]. For any integer \(1\le m\le\lfloor k/2\rfloor\) set
\[
 \eta=1-2md,\quad H=10/d,\quad R=8H^2/\max(d,\eta^2/16),\quad
 T=\min((40d^2)^{1/3},32d/\eta),\quad a_0=(1-d)/T>1 .
\]
Suppose every \([a,R^2 a]\) for \(a>0\) contains at most \(m\) speeds strictly above \(a_0\).
We prove that good times in \([0,T]\) have \(w(t/T)\,dt/T\) mass at least \(\eta^3/2000\), hence \(\tau<T\).
In particular delay to \((40d^2)^{1/3}\) requires more than \(k/2\) speeds above \((1-d)/(40d^2)^{1/3}\)
within ratio \(640000D^6\). For fixed fractional deficit from half the ratio is \(O(D^4)\) and the time \(O(1/D)\).

Step 7 [2–4,6]. Use this probability measure. Delete first a left interval of mass \(L_0\), the smaller of \(b_0=d/2\)
and the mass of \([0,d]\). Since \(d/T\ge(d/40)^{1/3}\) and \((d/40)^{1/3}<1/6\), integrating up to \((d/40)^{1/3}\) gives \(L_0\ge (5/6)^3 d/2>p/8\).
Undeleted initial mass is at most \(20\eta^3/32^3\) by the two choices of \(T\).
The initial forbidden intervals are nested, with union \([0,d)\). Only speeds \(a_i>a_0\) can hit at positive centers. In increasing order delete their positive trains, with newly deleted masses \(L_i\)
and budgets \(b_i=p\). Step 4 yields \(L_i\le p\).

Step 8 [7]. Against survivors after any earlier prefix through \(j<i\), \(j\ge0\), train \(i\) costs at most
\[
 p(1-\textstyle\sum_{l\le j} L_l)+p\max w/(a_iT)+\sum_{1\le l\le j}(a_l/a_i)L_l .
\]
Indeed integrate ordinary length over superlevel intervals of the unimodal density. On each layer the survivor starts after the initial
cut with at most one component. Each subsequent split increases the count by one and consumes a disjoint full length \(p/a_l\)
of newly deleted layer, since an open interval splitting a component lies inside it. On any remaining component of length \(s\),
whole periods and a remainder cost at most \(ps+p/a_i\). Integrating gives the bound, ignoring null endpoints.
The middle term is at most \(20(a_0/a_i)L_0\). Choose the prefix with \(Ha_l<a_i\), using Step 7 if empty. Thus
\[
 L_i\le b_i(1-\textstyle\sum_{l<i} g_{li}L_l),\qquad
 g_{li}=1-\min(1,Ha_l/a_i).
\]

Step 9 [6–8]. Bisect total budget in speed order, splitting one row proportionally in budget and loss if needed
(the copies have mutual coefficient zero). Each half has mass \(M\le1-d\) since there are at most \(k-1\) active speeds.
Cut at any separating scale \(c\). On the left keep the losses. On the right compute losses in reverse order with equality in Step 8,
using only that side and the same symmetric pair coefficients (smaller over larger). They lie between zero and budget by induction.
For either side put \(x_i=\max(a_i/c,c/a_i)\), \(h_i=\min(1,H/x_i)\), and write \(l_i\) for its chosen losses.
Let \(P=1-\sum l_i,\ Y=\sum h_i l_i,\ W=P+Y\), with primes on the right.
The surviving mass \(1-\sum_i L_i\) before correcting the initial interval is at least \(PP'-YY'\). Indeed multiply the actual right inequalities by \(l_i/b_i\) and sum.
Internal right terms moved left give coefficient one on each actual right loss by the reverse equalities.
The resulting survival bound is \(PP'-\sum_{i\ {\rm left},j\ {\rm right}}(1-g_{ij})l_i l_j\),
and \(1-g_{ij}=\min(1,H/(x_i x_j))\le h_i h_j\).

Step 10 [6,9]. Within either side each row sees budget at most \(\alpha=1-\eta+d/2\) within factor \(2H\), since \(4H^2\le R^2\).
In outside-to-cut order let \(S=\sum(b_i-l_i)\). On pairs farther apart \(g\ge1/2\), hence
\(S\ge\frac12\sum_{\rm far,\ i<j} l_i b_j\ge M(M-\alpha)/4-MS/2\) by replacing losses by budgets.
Thus \(P=1-M+S\ge1-M+M(M-\alpha)/6\ge(1-\alpha)/6\ge\eta/12\)
(the quadratic decreases through one). Also \(W\ge d+h\) for \(h=\sum b_i h_i\).

Step 11 [8–10]. Let \(A=\sum_{x_i\le R}b_i\), split \(h=h_N+h_F\) at this same cutoff, and put \(e=H^2/R\), so \(h_F\le e/H\).
For each row \(i\), its allowed factor \(l_i/b_i\) is at most
\(W+\sum_j(\min(1,Hx_i/x_j)-h_j)l_j\) by the side recurrence. Multiply by \(b_i h_i\) and sum.
For near \(j\) use the difference bound \(1-h_j\). For far \(j\) bound the difference times \(h_i\) by \(e\)
for near \(i\), by \(e/H\) for far \(i\). Consequently
\[
 Y\le hW+h(A-h_N)+e(A+1/H)
   =AW+h_F W-(A-h_N)(W-h)+e(A+1/H).
\]
If \(e=d/8\), use \(W-h\ge d\) to bound the last two terms together by \(e(h_N+1/H)\).
Dividing by \(W\ge d+h\) gives \(Y/W\le A+e/H+e(1+1/(Hd))\le A+\eta/6\).
If \(e=\eta^2/128\), discard the negative term and use \(W\ge\eta/12\), giving \(Y/W\le A+e/H+12e(1+1/H)/\eta\le A+\eta/6\).

Step 12 [6–11]. The two near sets lie in \([c/R,cR]\), so \(A+A'\le\alpha\le1-\eta/2\), counting the initial budget once.
Thus \(PP'-YY'=WW'(1-Y/W-Y'/W')\ge\eta^3/864\). Subtract Step 7's remaining initial cost to prove Step 6.

The two cutoff regimes and the directional recurrence are also tested on 54 rational instances. These checks illustrate the inequalities.
The uniform argument is Steps 6–12.

## THM_W64C_SEVEN · Exact supremum through ratio 32

Step 13 [1]. For seven speeds put \(s=8t\), \(1=v_0<\cdots<v_6<32\).
If \(8\tau>26433/2209\), strict open coverage of the compact interval through that bound persists under small perturbations.
Thus even ratio 32 can be moved inward and all distinct interval endpoints made unequal (avoid countably many hyperplanes).
In this coordinate the forbidden intervals are \(((8n-1)/v_j,(8n+1)/v_j)\). Start at \(u/v_i=1\). Jump to \(w/v_j\) when \((w-2)/v_j<u/v_i<w/v_j,\ w=8n+1,\ n\ge1,\ j\ne i\).
Coverage gives a path past the bound, since only finitely many intervals meet the compact interval.
On a shortest such path each new left endpoint exceeds the penultimate endpoint \(z/v_t\) when present, or one jump could be skipped.

Step 14 [13]. Store strict bounds \(A_{ij}\) for \(v_i/v_j\) with diagonal identities, initially one above the diagonal and 32 below.
Try every \(w\) with \(wA_{ij}>u,\ w-2<uA_{ji}\). Impose bounds \((i,j,u/(w-2)),(j,i,w/u)\)
and when applicable \((j,t,(w-2)/z)\). For edge \((i,j,Q)\) reject if \(QA_{ji}\le1\), else minimize each entry
\(A_{lm}\) against \(A_{li}QA_{jm}\). These are necessary path products, maintaining triangle inequalities since repeating a cycle
cannot improve a bound. Thus rows with \(A_{li}Q\ge A_{lj}\) may be skipped. Diagonal constraints require strict bound above one.
The replay starts each loop at \(w=8\max(1,1+\lfloor(u/A_{ij}-1)/8\rfloor)+1\), then increments by eight.
The replay exhausts 3153542 nodes including the root, all with \(uA_{0i}\le26433/2209\). This contradicts Step 13.

Step 15 [1,14]. For each integer \(n\ge1\) take \(n(297,698,931,1243,1551,1719,2209)+(0,2,1,2,1,2,2)\).
The replay's explicit chain in sharpness checks strict jumps at one and weak ones on leading coefficients by cross multiplication.
The final endpoint \(89v_0/v_6\) in scaled time (here speeds before normalization) clears every speed by the same affine test.
Thus \(\tau=26433n/(8(2209n+2))\to26433/17672\), proving sharpness in both domains.
OPEN_W64C_TAIL asks whether larger ratios exceed this value. Unrestricted growth with \(k\) remains open.
