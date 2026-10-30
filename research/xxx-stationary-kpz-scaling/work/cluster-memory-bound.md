# A two-cluster boundary resolvent

Date: 2026-10-29. Status: exact operator construction and contact obstruction, not independently reviewed. No numerical calculation was performed.

An exact separated-cluster channel can retain an arbitrarily large, internally evolving spin cluster without imposing a spin Lieb–Robinson buffer. Only the scalar cluster is cut off in span. The resulting microscopic Schur complement and variational inequality isolate a boundary Weyl function that contains the missing collision information.

The scalar two-point spin resolvent alone does not determine that boundary function. In fact, a natural contact multiplication map is not closable even in the spin Liouvillian graph norm: annihilating a scalar subcluster can erase an arbitrarily large separation label. This obstruction persists for the local $Q_3$ density and in the Pauli-parity channel relevant to the physical current.

Neither the construction nor the obstruction determines the stationary KPZ limit. They provide an alternative to a temporal gauge with a large flat spatial buffer, while specifying the extra contact estimate such an alternative requires.

## One-sided separated channel

Use the anchored-pattern Hilbert space of [the current-gauge construction](current-gauge-bound.md), at total momentum $k$. Let $\mathcal H_1$ be its adjoint-spin-one subspace, and let $\mathcal H_0^{[R]}$ be the nonidentity adjoint-spin-zero subspace of support span at most $R$. Take $R\geq2$.

For a left anchored pattern $A$ of span $\ell$, a right anchored scalar pattern $B$ of span $r\leq R$, and an integer $g\geq R$, define concatenation by

\[
W_R(A\otimes|g\rangle\otimes B)
=A\otimes I^{\otimes g}\otimes B.
\tag{1}
\]

Its domain is

\[
\mathcal K_R=\mathcal H_1\otimes\ell^2(\{g\geq R\})
\otimes\mathcal H_0^{[R]}.
\]

There is no cutoff on $\ell$.

The map $W_R$ is isometric. To see uniqueness of the split, suppose one physical word had two admissible right-cluster starting positions $y_1<y_2$. The right cluster starting at $y_1$ would contain the gap immediately before $y_2$, whose length is at least $R$, and a nonidentity endpoint on each side of that gap. Its span would therefore exceed $R$, a contradiction. Distinct concatenated Pauli words are orthogonal, and linear extension preserves this property. Projecting each factor onto its specified SU(2) tensor rank does not change the argument.

Thus the bounded scalar suffix, rather than a bound on the spin cluster, makes the separated tensor-product channel exact.

## Compressed generator and its boundary

For a single anchored cluster, write $T$ and $U$ for creation at the left and right endpoints, respectively, and $D$ for span-preserving internal commutators. The corresponding removals are $T^\dagger,U^\dagger$. The endpoint calculation gives

\[
T^\dagger T=U^\dagger U=\frac12I,
\qquad
\mathcal L(k)=D+e^{-ik}T+e^{ik}T^\dagger+U+U^\dagger.
\tag{2}
\]

Here $D$ is a self-adjoint direct sum over spans; all endpoint terms are bounded. This is the endpoint form of [the span Jacobi representation](anchor-resolvent.md).

Let $S_-|g\rangle=|g-1\rangle$, killed at $g=R$, and let $S_+=S_-^\dagger$. Subscripts $L,R$ below indicate the left and right cluster factors. Right-cluster operators are compressed to span at most $R$. A direct nearest-neighbor commutator calculation gives

\[
\begin{aligned}
K_R(k):=W_R^\dagger\mathcal L(k)W_R
={}&D_L+D_R+e^{-ik}T_L+e^{ik}T_L^\dagger\\
&+S_-(U_L+T_R)+S_+(U_L^\dagger+T_R^\dagger)\\
&+U_R+U_R^\dagger.
\end{aligned}
\tag{3}
\]

For example, extending the spin cluster to the right or the scalar cluster to the left decreases the gap by one. Extending the scalar cluster to the right leaves the gap unchanged. Only moving the leftmost anchor produces a total-momentum phase.

Equation (3) is self-adjoint on the direct-sum domain of $D_L$: the right internal block and all endpoint operators are bounded. It retains the complete spin-cluster internal dynamics.

Set $P_R=W_RW_R^\dagger$ and define the leakage

\[
E_R(k)=(1-P_R)\mathcal L(k)W_R.
\]

Only two interfaces can leave the channel: the lower gap wall $g=R$, and the upper scalar-span wall $r=R$. Consequently,

\[
\boxed{
\|E_R(k)u\|
\leq\sqrt2\|1_{g=R}u\|
+\sqrt2\|1_{r=R}u\|.
}
\tag{4}
\]

There is no spin-span boundary term. In particular $E_R$ extends to a bounded operator, uniformly in $R$ and $k$.

The gap-wall contribution is not small merely because $R$ is large. Take a normalized one-spin left cluster, a normalized scalar chirality of span three on the right, and gap $g=R\geq4$. The two gap-decreasing endpoint creations have distinct physical supports and squared norm $1/2$ each. Their total leakage has norm one. A boundary-trace estimate or a contact extension is required to reduce that cost.

## Exact contact Schur complement

Let $\mathcal C_R=(1-P_R)\mathcal H_1$ be the physical contact complement, and let $L_C$ be the compression of $\mathcal L(k)$ to it. The boundedness in (4) gives the exact self-adjoint block decomposition

\[
\mathcal L(k)=
\begin{pmatrix}
L_C&E_R\\
E_R^\dagger&K_R
\end{pmatrix}
\quad\text{on }\mathcal C_R\oplus\mathcal K_R.
\tag{5}
\]

The physical current $j=(\boldsymbol S_0\times\boldsymbol S_1)^z$ lies in $\mathcal C_R$: a nonidentity scalar cluster has at least two occupied sites, and a separated spin-one cluster has at least one, whereas $j$ has Pauli weight two.

At $k=0$, the exact current resolvent is therefore

\[
\boxed{
\widetilde G(z)=
\left\langle j,
\left[z-iL_C+E_R(z-iK_R)^{-1}E_R^\dagger\right]^{-1}
j\right\rangle,
\qquad z>0.
}
\tag{6}
\]

All operators in this formula act after the thermodynamic limit. The inverse exists by the accretivity inherited from $z-i\mathcal L$. The displayed matrix element is real by the tracial and Pauli-parity symmetries already used in the current-resolvent construction.

Equation (6) is a microscopic collision-memory reduction with an unrestricted spin cluster. It does not replace the contact complement by a scalar source or by a Markov boundary rule.

## Exact variational elimination of the spin tail

There is a useful positive-form version of (6). Fix a finite-pattern contact vector $b\in\mathcal C_R$, and consider every trial

\[
B=b+W_Ru,\qquad u\in\operatorname{Dom}K_R.
\]

Its current overlap is $(j,B)=(j,b)$. By (5), its positive resolvent energy is exactly

\[
\begin{aligned}
\mathcal E_z(b,u)={}&z^2(\|b\|^2+\|u\|^2)\\
&+\|L_Cb+E_Ru\|^2
+\|E_R^\dagger b+K_Ru\|^2.
\end{aligned}
\tag{7}
\]

For finite-pattern $b$, all terms in the following source are well-defined:

\[
\eta_b=E_R^\dagger L_Cb+K_RE_R^\dagger b,
\qquad
A_R(z)=z^2+K_R^2+E_R^\dagger E_R.
\]

The last operator is positive and self-adjoint, with inverse norm at most $z^{-2}$. Completing the square in $u$ gives the exact optimum

\[
u_*=-A_R(z)^{-1}\eta_b,
\]

\[
\boxed{
\inf_u\mathcal E_z(b,u)
=z^2\|b\|^2+\|L_Cb\|^2+\|E_R^\dagger b\|^2
-\langle\eta_b,A_R(z)^{-1}\eta_b\rangle.
}
\tag{8}
\]

The right side is at least $z^2\|b\|^2$. Applying the same positive-resolvent variational inequality as in [conserved-charge dressing](conserved-charge-dressing.md) proves

\[
\boxed{
\widetilde G(z)\geq
\frac{z|(j,b)|^2}
{z^2\|b\|^2+\|L_Cb\|^2+\|E_R^\dagger b\|^2
-\langle\eta_b,A_R(z)^{-1}\eta_b\rangle}.
}
\tag{9}
\]

This optimizes all spin-cluster tail vectors without a temporal smoothing parameter or a cutoff on the spin span. The unresolved term is a boundary matrix element of $A_R(z)^{-1}$, including the positive wall term $E_R^\dagger E_R$. Deleting that wall term would enlarge the subtracted inverse and could produce a falsely optimistic energy; it is not a valid lower-bound shortcut.

The contact vector can be taken from an explicit finite part of a spin–charge product trial. Its current overlap and static norm are then computable as before. To improve the transport rate, one must estimate the boundary term in (8), rather than replace it by a static spin-current norm.

## What the translation-invariant bulk contains

Temporarily replace the half-line gap by $g\in\mathbb Z$, producing a mathematical bulk extension of (3). Fourier transform the gap with momentum $p$. A left-span gauge $e^{-ip(\mathrm{span}_L-1)}$ then gives the exact bulk fibers

\[
\boxed{
\mathbb K_R(k,p)
=\mathcal L_1(k+p)\otimes I
+I\otimes\mathcal L_0^{[R]}(-p).
}
\tag{10}
\]

The spin generator in (10) is the full microscopic generator in the spin-one sector. Only the scalar generator is truncated in span.

For $a=2S_0^z$, $\|a\|=1$, and a scalar vector $q_R$, define

\[
C_{q,R}(p,t)=
\langle q_R,e^{it\mathcal L_0^{[R]}(p)}q_R\rangle.
\]

The bulk return to gap zero in the source $a\otimes q_R$ is

\[
\begin{aligned}
\mathcal B_{q,R}(k,z)
={}&\int_{-\pi}^{\pi}\frac{dp}{2\pi}
\operatorname{Re}\int_0^\infty e^{-zt}
F(k+p,t)C_{q,R}(-p,t)\,dt.
\end{aligned}
\tag{11}
\]

The span gauge acts trivially on the one-site vector $a$. Formula (11) therefore retains the exact spin two-point function. Equivalently it is a positive convolution of the two cluster spectral measures with the kernel $z/[z^2+(\omega+\nu)^2]$.

It is essential to distinguish (11) from (6) or (9). The half-line channel has a wall, and the current source lives in the contact complement. A full-line two-cluster return is not itself a lower bound on the microscopic current return.

Moreover, a scalar charge is conserved only at zero momentum. It is not legitimate to replace $C_{q,R}(p,t)$ by its static susceptibility for all $p$. Keeping a single scalar vector in the bulk positive form gives a precise version of the remaining velocity cost. Set

\[
C=\|q_R\|^2,\qquad
m(p)=C^{-1}\langle q_R,\mathcal L_0^{[R]}(-p)q_R\rangle,
\]

\[
s(p)^2=C^{-1}\|\mathcal L_0^{[R]}(-p)q_R\|^2-m(p)^2\geq0.
\]

For a trial $u\otimes q_R$, one has exactly

\[
\begin{aligned}
&z^2\|u\otimes q_R\|^2+
\|\mathbb K_R(k,p)(u\otimes q_R)\|^2\\
&\qquad=C\left[(z^2+s(p)^2)\|u\|^2
+\|[\mathcal L_1(k+p)+m(p)]u\|^2\right].
\end{aligned}
\tag{12}
\]

Thus even this bulk restriction retains the scalar current variance, or its exact replacement after a better density gauge. If $m(p)=0$, its optimal spin resolvent is evaluated at $\sqrt{z^2+s(p)^2}$, not at $z$ alone. The ordinary bounded-current estimate gives $s(p)=O(|p|)$ up to the scalar truncation error, reproducing the frequency loss already visible in [finite-momentum charge dressing](momentum-charge-dressing.md).

## An operator boundary value cannot be replaced by one scalar return

Even in the full-line bulk, specifying only the scalar return (11) loses boundary information. Let $\Gamma_0$ evaluate a gap wave function at zero, and define the positive operator boundary Green function

\[
M_R(z)=\Gamma_0(z^2+\mathbb K_R^2)^{-1}\Gamma_0^\dagger.
\]

For a prescribed complete boundary vector $b$, minimizing the bulk form subject to $\Gamma_0u=b$ gives the inverse quadratic form

\[
\inf_{\Gamma_0u=b}
\left[z^2\|u\|^2+\|\mathbb K_Ru\|^2\right]
=\|M_R(z)^{-1/2}b\|^2.
\tag{13}
\]

The equality is understood in the closed-form sense, including an infinite value when $b$ is outside its form domain. It follows from constrained quadratic minimization; finite-pattern boundary vectors have finite trial extensions.

For a unit vector $b$, Cauchy–Schwarz gives

\[
\boxed{
\langle b,M_R(z)^{-1}b\rangle
\geq\frac1{\langle b,M_R(z)b\rangle}.
}
\tag{14}
\]

The scalar reciprocal is the optimum only when one constrains the single number $\langle b,\Gamma_0u\rangle$, allowing arbitrary orthogonal boundary components at no contact cost. It is a lower bound on the energy for a fixed complete boundary vector, whereas a variational lower bound on transport needs a realizable upper bound on that energy. Equality would require the corresponding boundary invariant direction, or an explicit contact construction that absorbs the other components. Neither follows from knowledge of $F(k,t)$ or a scalar susceptibility.

## Contact annihilation is not controlled by the spin graph norm

The problem is more concrete than an unknown matrix element. Normalize the local scalar chirality and spin current by

\[
q=\sqrt{\frac{32}{3}}\,
\boldsymbol S_{-2}\cdot(\boldsymbol S_{-1}\times\boldsymbol S_0),
\qquad c=\sqrt8\,(\boldsymbol S_{-1}\times\boldsymbol S_0)^z.
\]

They have tracial norm one. The scalar $q$ is the density of the reflection-odd conserved charge $Q_3$. Its exact square is

\[
q^2=I-\frac43
\left(\boldsymbol S_{-2}\cdot\boldsymbol S_{-1}
+\boldsymbol S_{-2}\cdot\boldsymbol S_0
+\boldsymbol S_{-1}\cdot\boldsymbol S_0\right).
\tag{15}
\]

For $L\geq4$, place the current $c_{-L}$ on a distant left bond and form

\[
b_L=c_{-L}q.
\]

Use rightmost anchoring for this paragraph; at zero total momentum it is unitarily equivalent to left anchoring. The vectors $b_L$ are orthonormal spin-one vectors of Pauli weight five. They are therefore in the odd spin-cluster parity sector compatible with a spin-density source and an odd scalar charge.

Consider the natural contact operation that multiplies the internally evolved spin cluster by $q$ and then passes to its zero-momentum anchored vector. Because the two factors commute in this example,

\[
\Gamma_qb_L=\frac{\{b_L,q\}}2=c_{-L}q^2.
\]

The identity term in (15) gives exactly the same anchored current vector $c$ for every $L$. The other terms have Pauli weight four, so

\[
P_2\Gamma_qb_L=c.
\tag{16}
\]

Consequently $\Gamma_q$ is unbounded: the normalized sum of $n$ distinct inputs has current component of norm $\sqrt n$.

In fact it is not closable in the spin graph norm. Set

\[
u_n=\frac1n\sum_{L=4}^{n+3}b_L.
\]

Then $\|u_n\|=n^{-1/2}$. The Liouvillian changes Pauli weight by one, and its norm from any fixed-weight sector is bounded independently of support span, as used in [the thermal-resolvent hierarchy](thermal-resolvent.md). Hence

\[
\|\mathcal L_1(0)u_n\|=O(n^{-1/2}).
\]

The nonidentity remainder in (15), after reanchoring, is a finite sum of shift maps of the separation label. Its Gram matrix has bounded bandwidth and bounded entries. Its action on the coefficients $1/n$ therefore has norm $O(n^{-1/2})$. Thus

\[
\boxed{
u_n\longrightarrow0\text{ in the spin graph norm},
\qquad \Gamma_qu_n\longrightarrow c\ne0.
}
\tag{17}
\]

This is not a statement that the microscopic Liouvillian is ill-defined. It is a failure of the proposed tensor-product contact extension: an entire scalar subcluster can annihilate, and the zero-momentum quotient then erases its former separation from the surviving current. It also shows why a bound on $\|q\|_{\rm op}$ alone does not settle this contact issue, even though such bounds remain useful for finite-span contact pieces.

For these vectors, the missing trace is the summation functional $f\mapsto\sum_Lf_L$. A weighted separation norm controls it if

\[
\left|\sum_Lf_L\right|^2
\leq\left(\sum_Lw_L|f_L|^2\right)
\left(\sum_Lw_L^{-1}\right),
\qquad \sum_Lw_L^{-1}<\infty.
\tag{18}
\]

The ordinary Hilbert and Liouvillian graph norms do not provide that weight. Establishing an appropriate boundary trace for the actual resolvent would be new dynamical information.

## Continuation

The exact channel (1)–(4) removes an unnecessary spin-span cutoff from the separated bulk. The microscopic Schur identity (6) and optimized trial (9) then retain the entire collision contribution rather than assume a scalar boundary rule.

Two concrete quantities remain to estimate: the wall-resolvent matrix element in (8), and a charge-specific contact trace controlling scalar-cluster annihilation. Along the explicit $Q_3$ channel, that trace sums mixed spin-density / spin-current–chirality propagation amplitudes. It is related to the charge-bias response isolated in [the boost identity](boost-identity.md), and is not fixed by the unperturbed scalar spin two-point function.

A bound on these quantities could improve the existing logarithmic transport estimate while retaining spin dynamics. The construction currently proves neither such an improvement nor a closure leading to the exact stationary KPZ profile.
