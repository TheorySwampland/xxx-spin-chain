# Pauli-centroid current gauge

Date: 2026-10-29. Status: analytic operator obstruction, not independently reviewed. No numerical computation was performed.

Assigning each Pauli word equally to its occupied sites gives a legitimate internal density gauge. Its mean assignment is the Pauli-support centroid. Nevertheless this gauge does not make the full scalar current of $Q_a=aX_{a-1/2}(a)$ small. In the reflection-odd sector used by the transport construction,

\[
\boxed{
\liminf_{a\to\infty}D_{a,-}^{\rm cent}
\geq\frac{121e^{-8}}{32400}>0.
}
\tag{1}
\]

Since the charge susceptibility is at most $1/4$, this excludes $D_{a,-}^{\rm cent}=O(C_{a,-}/a^2)$ for this gauge. The lower constant is deliberately crude. It is obtained from one explicit family of orthogonal four-spin Pauli words; it is not a sharp current norm.

This conclusion supplements [the endpoint obstruction](slow-charge-current.md). It does not exclude a more general density gauge or a controlled temporal gauge.

## Centroid and current coefficient

For a nonempty physical Pauli word $w$, let $n(w)$ be its number of occupied sites and

\[
z(w)=\frac1{n(w)}\sum_{x\in\operatorname{supp}w}x.
\]

Assigning weight $1/n(w)$ to each occupied site has mean assignment $z(w)$. A spatial first-moment calculation shows that only this mean affects the zero-momentum full current. If $q_v$ is the charge coefficient of a physical predecessor word $v$, then its contribution to the current coefficient at $w$ is

\[
j_w=i\sum_v\mathcal L_{wv}q_v\,[z(v)-z(w)],
\qquad\mathcal L=[H,\cdot].
\tag{2}
\]

The sum includes the required physical translations of $v$, rather than assigning every predecessor an artificial common left anchor. Conservation says $\sum_v\mathcal L_{wv}q_v=0$, so the subtraction of $z(w)$ may be inserted without changing the answer.

For the nearest-neighbor XXX interaction, a nonzero bond commutator changes Pauli weight by one. It creates a site on a bond with one occupied endpoint, or removes one site from an occupied pair with different labels. Thus an output word of weight four only receives contributions from weight-three and weight-five predecessors.

If the output positions sum to $S_1$ and its centroid is $z=S_1/4$, let $A_x$ denote the Liouvillian contribution from a weight-three predecessor that gains site $x$, and let $B_x$ denote the contribution from a weight-five predecessor that loses site $x$. The centroid increments are

\[
z(v)-z=\frac{z-x}{3}\quad\hbox{for creation},
\qquad
z(v)-z=\frac{x-z}{5}\quad\hbox{for removal}.
\]

Writing $A=\sum_xA_x$ and using $\sum_xB_x=-A$, equation (2) becomes

\[
\boxed{
j_w=i\left[
\frac{8z}{15}A-
\frac13\sum_xxA_x+
\frac15\sum_xxB_x
\right].
}
\tag{3}
\]

This identity keeps the weight-five sector. Dropping that sector before using conservation would change the coefficient of $A$.

## Low-weight transfer coefficient

Set

\[
\nu=\frac1{2a^2},\qquad r=1-\nu,\qquad
c=\frac1{2a},\qquad
b=\frac23a\left(a^2-\frac14\right)\nu^2,
\qquad d=bc.
\tag{4}
\]

The matrix-product density and its spin-one endpoint contraction are those used in [conserved-charge dressing](conserved-charge-dressing.md), obtained from [Ilievski–Medenjak–Prosen, equation (19)](https://arxiv.org/html/1506.05049v2). The identity matrix has eigenvalue $r$ on auxiliary spin one. Therefore the Pauli-weight-three coefficient at positions $x<y<z$ is exactly

\[
q_{\alpha\beta\gamma}(x,y,z)
=d\,r^{z-x-2}\epsilon_{\alpha\beta\gamma}.
\tag{5}
\]

It lies in the reflection-odd charge. The coefficient depends on the two gap lengths only through their sum. Also

\[
\frac d\nu=\frac16\left(1-\frac1{4a^2}\right)
\longrightarrow\frac16.
\tag{6}
\]

Consider the output word

\[
w_{R,S}=\sigma_0^x\sigma_1^y\sigma_R^x\sigma_S^y,
\qquad 4\leq R,\qquad R+3\leq S.
\tag{7}
\]

Only its first adjacent pair allows a weight-three creation predecessor. The elementary commutator and (5) give

\[
A_0=-\frac{i d}{2}r^{S-3},
\qquad A_1=\frac{i d}{2}r^{S-2}.
\tag{8}
\]

For example, the first contraction is
$\sum_\gamma\epsilon_{\gamma xy}\epsilon_{\gamma xy}=1$ for the specified remaining labels. Consequently

\[
A=-\frac{i d\nu}{2}r^{S-3},
\qquad
\sum_xxA_x=\frac{i d}{2}r^{S-2},
\qquad
z=\frac{1+R+S}{4}.
\tag{9}
\]

## Uniform bound on the removal moment

The possible extra site of a weight-five predecessor of (7) is

\[
x\in\{-1,2,R-1,R+1,S-1,S+1\}.
\tag{10}
\]

The following estimate is uniform when $\nu R$ and $\nu(S-R)$ range in any fixed compact interval contained in $(0,\infty)$:

\[
\boxed{\sum_xxB_x=O(a^{-4}).}
\tag{11}
\]

Its proof uses only finitely many auxiliary-spin blocks. A weight-five coefficient contains three nonidentity internal matrices and two endpoint vectors. On every fixed finite auxiliary-spin sector, the nonidentity matrix has norm $O(a^{-1})$, while the product of the two endpoints including the prefactor $a$ is $O(a^{-1})$. Thus every $B_x$ in (10) is $O(a^{-4})$ uniformly over these scaled gaps. This already controls the terms with $x=-1,2$.

The factors $R$ and $S$ in the other terms require cancellation between the two possible removals around each isolated occupied site. Let

\[
Q^\alpha=\frac i2\sum_{\beta,\gamma}
\epsilon_{\alpha\beta\gamma}\mathbb X^\beta\mathbb X^\gamma.
\]

The two removals around $R$ have opposite signs and the same contracted matrix $Q^\alpha$, with one identity matrix moved from its right to its left. On the finite sectors involved,

\[
\|Q^\alpha\|=O(a^{-2}),\qquad
\mathbb X^0=I-\frac\nu2J^2,
\qquad
\|[Q^\alpha,\mathbb X^0]\|=O(a^{-4}).
\tag{12}
\]

For example, the difference in the two internal strings has the form

\[
(\mathbb X^0)^{R-3}
\big[Q^\alpha\mathbb X^0-\mathbb X^0Q^\alpha\big]
(\mathbb X^0)^{S-R-2},
\]

with the first internal matrix and endpoint factors outside. It follows that

\[
B_{R-1}+B_{R+1}=O(a^{-6}),
\]

whereas each separate term is $O(a^{-4})$. Hence

\[
(R-1)B_{R-1}+(R+1)B_{R+1}
=R(B_{R-1}+B_{R+1})+(B_{R+1}-B_{R-1})
=O(a^{-4}).
\tag{13}
\]

At the right endpoint, the contracted endpoint vector transforms in auxiliary spin one. Moving its neighboring identity matrix multiplies it by $r$. The opposite-sign pair therefore obeys
$B_{S-1}+B_{S+1}=O(\nu a^{-4})=O(a^{-6})$, giving the same weighted estimate with $S=O(a^2)$. This proves (11).

For clarity, the fixed-sector nonidentity estimate follows directly from the two-spin auxiliary expression. With $D=S_1-S_2$ and $J=S_1+S_2$, its terms are proportional to $\nu aJ$, $\nu D$, and $\nu(S_1\times S_2)$. Between fixed total-spin sectors, $D=O(a)$, and $S_1\times S_2$ is a constant multiple of $[J^2,D]$, also $O(a)$. Therefore all three terms are $O(a^{-1})$. Only finitely many spin sectors can be reached by three vector insertions from a spin-one endpoint. For large $a$, the identity powers have norm at most one on these sectors. No bound on the unrestricted auxiliary matrix is assumed.

The same estimates hold after reflection-odd projection, since it is the difference of the two spectral signs. They are uniform coefficient estimates, rather than an assumed hydrodynamic small-current law.

## Nonvanishing current sector

Insert (9) and (11) into (3). The coefficient of (7) in the reflection-odd centroid current is

\[
\boxed{
j_{R,S}^{\rm cent}
=d r^{S-3}
\left[\frac r6+\frac{\nu(1+R+S)}{15}\right]
+O(a^{-4}).
}
\tag{14}
\]

An overall current-orientation sign has no effect on the following norm bound. The error in (14) is uniform in the scaled-gap region specified above. Put

\[
x=\nu R,\qquad y=\nu(S-R).
\]

Equations (6) and (14) imply, uniformly on $[1,2]^2$,

\[
\frac{j_{R,S}^{\rm cent}}\nu
\longrightarrow
\frac16e^{-(x+y)}
\left[\frac16+\frac{2x+y}{15}\right].
\tag{15}
\]

Different pairs $(R,S)$ in (7) are orthogonal anchored Pauli words. Keeping only this set in the full current norm and taking the two-dimensional Riemann sum gives

\[
\begin{aligned}
\liminf_{a\to\infty}D_{a,-}^{\rm cent}
&\geq\frac1{36}\int_1^2\!\int_1^2
e^{-2(x+y)}
\left[\frac16+\frac{2x+y}{15}\right]^2dx\,dy\\
&\geq\frac{121e^{-8}}{32400}.
\end{aligned}
\tag{16}
\]

This proves (1). The positive weight comes from two independently long gaps. Restricting both pairs to a fixed cluster would miss this part of the susceptibility norm.

## Why a large-weight argument fails

The auxiliary size does not force the charge into Pauli words with many occupied sites. For example, the Pauli-weight-two and weight-three susceptibility norms are exactly

\[
C^{[2]}_a=\frac{3b^2}{1-r^2}\longrightarrow\frac1{12},
\qquad
C^{[3]}_a=\frac{6d^2}{(1-r^2)^2}\longrightarrow\frac1{24}.
\tag{17}
\]

The first sector consists of two-spin words with one long gap; the second consists of chirality words with two long gaps. Both retain nonzero norm while their typical gap lengths are $O(a^2)$. The second sector lies in the reflection-odd charge relevant to (1).

The centroid gauge remains spatially admissible: each word is distributed within its own span, and constructing the difference from the canonical anchor costs at most a polynomial span factor. The [polynomial range bound](charge-locality-rate.md) therefore still applies. The failure is dynamical: the full centroid current retains the explicit weight-four sector in (14), despite the improved internal assignment.
