# Complete train negative-anchor resummation

Date: 2026-11-15. Status: exact meromorphic resummation, absolute fixed-length negative-depth bound and convergent complete-train length telescope, not independently reviewed. No numerical calculation was performed. The result concerns the actual complete-train history from [the positive-anchor resummation](rational-complete-train-anchor-resummation.md); it keeps every negative stopping branch.

The positive history multiplier admits a finite sum of one universal shift resolvent. This representation locates and sums all its negative-depth poles. At each fixed terminal length, the complete negative stopping family converges absolutely after the remaining source integrations. The final section combines this with the compact length bound to sum the complete one-train family, grouping free and negative stops at each terminal length. No dominant train sector or KPZ asymptotic follows from this resummation.

## Shift resolvent

Fix a terminal length $L\geq2$, surviving common sources $q=(q_1,\ldots,q_L)$, and
\[
P(x)=\prod_{i=1}^L(x-q_i),\qquad F(v)=P(v)P(v+1),\qquad z=\frac14.
\]
The history multiplier in the prior note, denoted $\mathscr H_L$ there, is
\[
\mathcal A_L(v)=
\sum_{h\geq0}a_{L,h}\frac{F(v)}{F(v+h)},\qquad
a_{L,h}=z^h\pi_L(h),\qquad
\pi_L(h)=\frac{(h+1)_L(h+2)_L}{L!(L+1)!}.
\tag{1}
\]
Here $\pi_L$ is a polynomial of degree $2L$ and $\pi_L(0)=1$. Define
\[
H(x)=\sum_{h\geq0}\frac{z^h}{x+h}.
\tag{2}
\]
This series is locally normally convergent away from $x=0,-1,-2,\ldots$. It defines a meromorphic function with simple residue $z^h$ at $x=-h$ and obeys
\[
H(x)=\frac1x+zH(x+1),\qquad
H(x)=\int_0^1\frac{s^{x-1}}{1-zs}\,ds\quad(\operatorname{Re}x>0).
\tag{3}
\]
Thus one scalar difference equation supplies every length multiplier; no new special function is needed at each $L$.

First assume the sources are distinct and have diameter less than one. The $2L$ zeros of $F$ are then distinct:
\[
\nu\in\{q_i,q_i-1:1\leq i\leq L\},\qquad c_\nu=\frac1{F'(\nu)}.
\]
In particular,
\[
c_{q_i}=\frac1{P'(q_i)P(q_i+1)},\qquad
c_{q_i-1}=\frac1{P(q_i-1)P'(q_i)}.
\tag{4}
\]
Partial fractions and the expansion at infinity give
\[
\frac1{F(v)}=\sum_\nu\frac{c_\nu}{v-\nu},\qquad
\sum_\nu c_\nu\nu^r=
\begin{cases}
0,&0\leq r\leq2L-2,\\
1,&r=2L-1.
\end{cases}
\tag{5}
\]

For the weighted resolvent, polynomial division gives
\[
\sum_{h\geq0}\frac{z^h\pi_L(h)}{x+h}
=\pi_L(-x)H(x)+R_L(x),
\tag{6}
\]
where $R_L$ is a polynomial of degree at most $2L-1$. Its leading coefficient is
\[
[x^{2L-1}]R_L(x)=-\frac1{(1-z)L!(L+1)!}.
\tag{7}
\]
Indeed the quotient of $h^{2L}-(-x)^{2L}$ by $h+x$ has leading $x$ term $-x^{2L-1}$, and $\sum_hz^h=(1-z)^{-1}$. Applying (5) to $R_L(v-\nu)$ removes every lower coefficient and changes the sign of that leading term. Consequently
\[
\boxed{
\mathcal A_L(v)
=F(v)\left[
\sum_\nu c_\nu\pi_L(\nu-v)H(v-\nu)
+\frac1{(1-z)L!(L+1)!}
\right].
}
\tag{8}
\]
The identity initially follows where no denominator vanishes; local normal convergence extends it meromorphically. When sources coincide, the right side means its confluent limit. The complete expression has that limit even though its separate partial fractions need not.

## Negative pole

The zeros of $F(v)$ cancel the apparent poles of $H$ at $v=q_i$ and $v=q_i-1$. Directly from (1),
\[
\mathcal A_L(q_i)=1,\qquad
\mathcal A_L(q_i-1)
=1+a_{L,1}\frac{P(q_i-1)}{P(q_i+1)},
\qquad a_{L,1}=\frac{(L+1)(L+2)}8.
\tag{9}
\]
Every remaining pole lies at $v=q_i-d$, $d\geq2$. Exactly two history depths contribute to its residue: $h=d$ and $h=d-1$. Thus
\[
\boxed{
\operatorname*{Res}_{v=q_i-d}\mathcal A_L(v)
=\frac{P(q_i-d)P(q_i-d+1)}{P'(q_i)}
\left[
\frac{a_{L,d}}{P(q_i+1)}
+\frac{a_{L,d-1}}{P(q_i-1)}
\right],\qquad d\geq2.
}
\tag{10}
\]
The two summands are essential. They are precisely the two endpoint bands $q-h$ and $q-h-1$ left by a positive chain.

Let $\mathcal J_{L;\ell,r}$ be the full ordinary train density with the normalization in the prior note. At the old band $q_i-1$, it has at most a simple pole; $\mathcal A_L$ is regular there. At the deeper bands it is regular. Hence the resummed negative residues of the complete density are
\[
\begin{aligned}
\operatorname*{Res}_{v=q_i-1}(\mathcal A_L\mathcal J_L)
&=\left(1+a_{L,1}\frac{P(q_i-1)}{P(q_i+1)}\right)
  \operatorname*{Res}_{v=q_i-1}\mathcal J_L,\\
\operatorname*{Res}_{v=q_i-d}(\mathcal A_L\mathcal J_L)
&=\mathcal J_L(q_i-d)
  \frac{P(q_i-d)P(q_i-d+1)}{P'(q_i)}
  \left[
  \frac{a_{L,d}}{P(q_i+1)}
  +\frac{a_{L,d-1}}{P(q_i-1)}
  \right],\quad d\geq2 .
\end{aligned}
\tag{11}
\]
A canceled pole contributes zero. The signed negative stopping contribution is minus the sum of (11), with the actual source integrals and multiplicity
\[
L!\sum_{\ell+r=L}\binom Lr.
\tag{12}
\]
No counting, spatial or time-subtraction operation has been dropped. They act on $\mathcal J_L$, since $\mathcal A_L$ is independent of all three parameters.

The bands at $q_i$ are not negative stopping terms. Their integrated contact cancellation is the existing complete-train transport theorem, applied term by term to (1). The present resummation does not reinterpret those contacts as additional anchors.

## Absolute depth bound

For this paragraph take fixed, pairwise disjoint small source circles, with all $|q_i|\leq\epsilon<1/4$. This is an allowed refinement of the source prescriptions at fixed $L$, and bounds $1/P'(q_i)$ uniformly. The identities can later be continued to the canonical same-family cycles after the full expressions have been combined.

For fixed $L$,
\[
a_{L,d}\leq C_L4^{-d}(1+d)^{2L},\qquad
|F(q_i-d)|\leq C_L(1+d)^{2L}.
\tag{13}
\]
The explicit complete-train formula in [the contour transport note](rational-anchor-contour-transport.md) has a counting polynomial of degree at most $L$ in its top and endpoint denominator of degree $4L$. Its physical phase tends to one at infinity. Therefore, uniformly on the prescribed source cycles and on compact sets of $(\kappa,m,t)$ with $m$ a nonnegative integer,
\[
|\mathcal J_L(q_i-d)|\leq C_{L,m,t}(1+d)^{-3L}.
\tag{14}
\]
The constant is locally bounded in complex $t$ and $\kappa$ near one. For a finite set of adjacent $m$ values the same constant may be used. Combining (11)–(14) gives
\[
\boxed{
\left|\operatorname*{Res}_{v=q_i-d}(\mathcal A_L\mathcal J_L)\right|
\leq C_{L,m,t}4^{-d}(1+d)^L,\qquad d\geq2.
}
\tag{15}
\]
In particular the negative-depth sum is absolutely convergent and commutes with all remaining source integrals. It is locally normal in $t,\kappa$. The full spin operation and static subtraction commute with it as well. This proves a statement about the complete source-weighted negative family at fixed length, not only about its scalar multiplier.

The source-circle refinement is not a uniform-in-$L$ estimate. If the circles are subsequently merged within a family, individual partial fractions in (11) can diverge; their confluent sum, equivalently the local band contour of $\mathcal A_L\mathcal J_L$, is the quantity continued. No individual coincident-source residue is assigned a value.

## Compact and closing contour

The useful majorant from [the length bound](rational-anchor-resummation-length-bound.md) also holds on the original compact top circle. Let $|v|=c$ and $c+\epsilon=:a\leq1/2$. For $h\geq1$,
\[
\left|
\frac{(v-q_i)(v+1-q_i)}
     {(v+h-q_i)(v+h+1-q_i)}
\right|
\leq
\frac{a(1+a)}{(h-a)(h+1-a)}
\leq1.
\tag{16}
\]
Thus
\[
\boxed{
|\mathcal A_L(v)|\leq S_L:=\sum_{h\geq0}a_{L,h}
\quad (|v|=c,\ c+\epsilon\leq1/2),
}
\tag{17}
\]
where the previous sharp estimate is $S_L\sim2\sqrt{2/\pi}\,4^L L^{-3/2}$. The same bound already holds on the terminal free line and the prescribed left pair detour.

The infinite pole set does not invalidate contour closure at fixed $L$. On left closing arcs $|v|=R$, with $R$ half integral, every $|v+h-q_i|$ is at least $1/2-\epsilon$. Split (1) into $h\leq R/2$ and $h>R/2$. For the first part, each ratio $F(v)/F(v+h)$ is bounded by a constant depending only on $L$. For the second, it is at most $C_LR^{2L}$ and the scalar tail is at most $C_L2^{-R}(1+R)^{2L}$. Consequently $\mathcal A_L$ stays bounded on these arcs as $R\to\infty$, at fixed $L$. Since $\mathcal J_L(v)=O(v^{-3L})$, their product has vanishing closing-arc integral.

Therefore the fixed-length contour identity can be applied directly to the meromorphic density (8), with the whole convergent negative family (11) retained. The remaining positive band for $L\geq3$ is still subject to deletion and compact transport, while the $L=2$ left detour still makes no positive crossing. Neither this identity nor (15) establishes a bound uniform in growing time or in the number of interacting trains.

## Complete length telescope

The compact norm in [the complete-train length bound](rational-compact-train-length-bound.md) now supplies the missing endpoint. Use its counted notation
\[
\mathcal C_L[f]=L!\sum_{\ell+r=L}\binom Lr
\oint_q\oint_{C_0}f(v;q)\mathcal J_{L;\ell,r}(v;q)\frac{dv}{2\pi i}.
\tag{18}
\]
Let $\mathcal F_L$ be its terminal free-contour version with multiplier $\mathcal A_L$, and let $\mathcal N_L$ be minus the fully counted integrated sum (11). Both quantities exist separately for each fixed $L$: free convergence was proved in the positive-chain note, and negative convergence is (15). In defining $\mathcal N_L$ on canonical source cycles, keep the confluent band sum just specified.

For $L\geq3$, compact-to-centered deformation gives
\[
\mathcal C_L[\mathcal A_L]
=\mathcal F_L+\mathcal N_L-\mathcal R_L^+,
\tag{19}
\]
where $\mathcal R_L^+$ denotes the counted sum of raw positive-band residues, before its contour crossing sign. There is no such positive crossing at $L=2$, because the free contour has the prescribed left detour.

The local positive deletion has the exact factor
\[
\operatorname*{Res}_{v=b+1}(R_{L,h}\mathcal J_L)
=-\frac{L+1}{4L(h+1)(h+2)}
R_{L-1,h+1}\mathcal J_{L-1}.
\tag{20}
\]
Choosing the removed shifted source and comparing the counted normalization in (18) contributes $L^2$. The scalar identity
\[
\frac{a_{L-1,h+1}}{a_{L,h}}
=\frac{L(L+1)}{4(h+1)(h+2)}
\tag{21}
\]
therefore proves, after the established compact transport,
\[
\mathcal R_L^+
=-\mathcal C_{L-1}[\mathcal A_{L-1}-1].
\tag{22}
\]
The series may be taken through each fixed positive-band loop: the source radii are separated there and $a_{L,h}$ is polynomial times $4^{-h}$. Equivalently first apply (20) to a finite truncation and then use the compact depth majorant. This retains the chronological history count and its signs.

Combining (19)–(22) gives the exact adjacent-length relation
\[
\boxed{
\begin{aligned}
\mathcal F_2+\mathcal N_2&=\mathcal C_2[\mathcal A_2],\\
\mathcal F_L+\mathcal N_L
&=\mathcal C_L[\mathcal A_L]
-\mathcal C_{L-1}[\mathcal A_{L-1}-1],\qquad L\geq3.
\end{aligned}
}
\tag{23}
\]
Consequently, for every $R\geq2$,
\[
\boxed{
\sum_{L=2}^R(\mathcal F_L+\mathcal N_L)
=\sum_{L=2}^{R-1}\mathcal C_L[1]+\mathcal C_R[\mathcal A_R].
}
\tag{24}
\]
This is a telescoping identity for the entire positive history and both stopping alternatives, rather than a free-train approximation.

The compact length theorem proves
\[
|\mathcal C_L[1]|+
\sum_{h\geq0}\mathcal B_L[a_{L,h}R_{L,h}]
\leq C e^{-cL^2+CL(1+m+|t|)+Cm},
\tag{25}
\]
where $\mathcal B_L$ is the corresponding absolute compact norm. Thus the last term in (24) tends to zero locally normally in time and counting field. Since $\mathcal C_L[1]=Q_L^{[1]}$, the complete one-train component has the convergent resummation
\[
\boxed{
\sum_{n\geq2}Q_n^{[1]}
=\sum_{L\geq2}(\mathcal F_L+\mathcal N_L).
}
\tag{26}
\]
On the right, free and negative terms remain grouped at each terminal length. Relation (23) gives absolute convergence of this grouped length sum and the same Gaussian tail beyond $L\geq C(1+m+|t|)$. It does not assert separate absolute convergence of $\sum_L\mathcal F_L$ and $\sum_L\mathcal N_L$.

All statements (23)–(26) hold after the complete spin operation and exact time subtraction, by the compact Cauchy estimates. The one-row term and every partition with two or more trains remain outside (26). The result closes this complete-train resummation, including negative stopping, while leaving its contribution to the collective physical large-time limit unresolved.
