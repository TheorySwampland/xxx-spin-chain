# Local return of the current-acceleration channel

Date: 2026-10-29. Status: analytic operator identities and exact finite Pauli algebra, not independently reviewed. No numerical simulation is used. This note continues the explicit weight-three calculation in [the preceding note](weight-resolvent-asymptotic.md).

## Result

There is a concrete obstruction to canceling the leading current-acceleration leakage by a fixed-range weight-five correction. An exact Yangian-derived functional annihilates every weight-three return from a finite-range pure-weight-four operator, but has nonzero overlap with spin-current acceleration. A range-dependent lower bound quantifies this obstruction.

The optimal correction built from four consecutive sites can nevertheless be found explicitly. When embedded into the distant-spin dressing, it adds weight five and reduces the leading squared leakage from

\[
s+O(s^2)\quad\text{to}\quad\frac{13}{19}s+O(s^2),
\qquad s=|\sin(k/2)|.
\]

The correction preserves the cancellation at weight two. Its remaining leakage is split explicitly between weights four and six. This is an actual finite-block improvement, but it does not change the leading frequency scale or squeeze the KPZ resolvent limit.

To reduce the local acceleration residual enough for an \(O(s^3)\) leakage estimate, its spatial range must grow at least as \(s^{-1}\). At that range the correction is no longer a small local cluster compared with the existing pair-separation tail. A fixed-range fast-mode elimination therefore cannot perform this cancellation.

## Local acceleration and return problem

Use \(\delta=i[H,\cdot]\), and take one Cartesian spin component when forming norms. Let

\[
\mathbf j_x=\mathbf S_x\times\mathbf S_{x+1},\qquad
\mathbf J=\sum_x\mathbf j_x,
\]

\[
\mathbf u_x=
\mathbf S_{x+2}(\mathbf S_x\cdot\mathbf S_{x+1})
-\mathbf S_x(\mathbf S_{x+1}\cdot\mathbf S_{x+2}),
\qquad \mathbf U=\sum_x\mathbf u_x=\delta\mathbf J.
\]

The one-body terms in \(\delta\mathbf j_x\) telescope in the total current. Thus \(U^z\) has pure Pauli weight three and

\[
\chi_U:=\lim_{L\to\infty}\frac1L\tau_L[(U^z)^2]=\frac1{16}.
\]

The proposed local return is a translation sum \(\mathbf W\) of a pure-weight-four spin vector satisfying

\[
P_3\delta\mathbf W=\mathbf U.
\]

If this identity held, replacing a current-spin tensor by \((\mathbf j-\mathbf W)\times\mathbf S\) would cancel the leading weight-four source. The following identity rules it out for every finite-range \(\mathbf W\), not just a particular ansatz.

## Yangian annihilator

Work temporarily on an open chain of \(L\) sites. Define the total spin and bilocal Yangian vector

\[
\mathbf M=\sum_i\mathbf S_i,\qquad
\mathbf Y=\sum_{i<j}\mathbf S_i\times\mathbf S_j.
\]

Direct telescoping of the spin continuity equation gives

\[
\delta\mathbf M=0,\qquad
\delta\mathbf Y=\frac12(\mathbf S_{\mathrm{left}}-\mathbf S_{\mathrm{right}}).
\]

Introduce the Hermitian symmetrized cross product

\[
C^a=\frac12\epsilon^{abc}\{M^b,Y^c\}.
\]

Separating three distinct sites from repeated sites in this product gives the exact spin-half identity

\[
\mathbf C=-2\mathbf K+\frac12\sum_{i<j}(\mathbf S_i-\mathbf S_j),
\]

\[
\mathbf K=\sum_{i<j<l}
\left[\mathbf S_l(\mathbf S_i\cdot\mathbf S_j)
-\mathbf S_i(\mathbf S_j\cdot\mathbf S_l)\right].
\]

The derivative of \(\mathbf C\) has weight at most two, because it is the product of total spin and a one-site boundary spin. The one-body term on the right also differentiates to weight two. Consequently

\[
\boxed{P_4\delta\mathbf K=0.}
\]

Tracial antisymmetry of \(\delta\) now implies, for every pure-weight-four operator \(W\) on that open chain,

\[
\langle K^z,P_3\delta W\rangle_\tau
=-\langle P_4\delta K^z,W\rangle_\tau=0.
\]

On the other hand, distinct three-site supports are orthogonal and each ordered triple in \(K^z\) has squared norm \(1/16\). The consecutive triples in \(U^z\) therefore give

\[
\langle K^z,U^z\rangle_\tau=\frac{L-2}{16}.
\]

Suppose a finite-range translation-summed \(W\) canceled \(U\) in the bulk. Restrict it to a long open chain. Its boundary discrepancy contains only a fixed number of fixed-range Pauli words, whose pairing with \(K\) is \(O(1)\). It cannot cancel the displayed term of order \(L\). This proves the finite-range obstruction.

## Quantitative range bound

Let the span of a support be the distance between its first and last site. If \(W\) has span at most \(R\), then \(P_3\delta W\) also has span at most \(R\): lowering Pauli weight removes a nonidentity site and cannot add a new one. Let \(K_R\) be the translation sum over the triples in \(K\) whose span is at most \(R\). For a fixed component,

\[
\chi_{K_R}=\lim_{L\to\infty}\frac1L\tau_L[(K_R^z)^2]
=\frac{R(R-1)}{32}.
\]

Only the retained triples can pair with \(P_3\delta W\), so the annihilator identity gives

\[
(K_R^z,P_3\delta W)_\mathrm{dens}=0,
\qquad
(K_R^z,U^z)_\mathrm{dens}=\frac1{16}.
\]

Here the density inner product denotes the normalized thermodynamic trace per site of the translation sums. Cauchy–Schwarz proves

\[
\boxed{
\chi_{U-P_3\delta W}\geq\frac{1}{8R(R-1)}
\qquad(R\geq2).
}
\]

This bound allows the residual to decrease with range; it does not assert a positive range-independent gap. To make this local residual \(O(s^2)\), as needed to convert its distant-spin leakage from order \(s\) to order \(s^3\), one needs \(R\gtrsim s^{-1}\). That is the same order as the separation scale of the weight-three zero-mode dressing.

This statement concerns the indicated local-return construction. It does not rule out a nonlocal correction with controlled norm, a different simultaneous change of the lower-weight source, or an all-weight resummation.

## Optimal four-site correction

For four ordered consecutive sites, abbreviate their spin vectors by \(a,b,c,d\), and define the reflection-odd spin-vector tensors

\[
\begin{aligned}
W_1(a,b,c,d)&=(a\times b)(c\cdot d)+(c\times d)(a\cdot b),\\
W_2(a,b,c,d)&=(a\times c)(b\cdot d)+(b\times d)(a\cdot c),\\
W_3(a,b,c,d)&=(a\times d)(b\cdot c),\\
W_4(a,b,c,d)&=(b\times c)(a\cdot d).
\end{aligned}
\]

Their translation sums span the relevant reflection-odd contiguous-four-site sector. Reflection-even vectors are orthogonal to the target and do not improve the minimization. For a coefficient vector \(w\), the exact derivative norm is

\[
\chi_{\delta(J-\sum_iw_iW_i)}
=\frac1{16}-2b^{\mathsf T}w+w^{\mathsf T}Gw,
\]

with

\[
b=\frac1{64}(2,1,1,-2)^{\mathsf T},\qquad
G=\frac1{256}
\begin{pmatrix}
22&3&5&-18\\
3&14&9&2\\
5&9&8&-2\\
-18&2&-2&20
\end{pmatrix}.
\]

These entries are finite Pauli contractions of \(\delta W_i\); no dynamics is approximated. Solving \(Gw=b\) gives a minimizer

\[
\boxed{\mathbf W=\frac{-4\mathbf W_1+8\mathbf W_2-12\mathbf W_4}{19}.}
\]

Its exact norms are

\[
\chi_W=\frac{21}{2888},\qquad
\chi_{U-P_3\delta W}=\frac{201}{5776},\qquad
\chi_{P_5\delta W}=\frac{23}{2888},
\]

\[
\boxed{\chi_{\delta(J-W)}=\frac{13}{304}
=\frac{13}{19}\chi_U.}
\]

For explicit residual operators, define the translation sums of

\[
\begin{aligned}
V_1&=\mathbf S_0(\mathbf S_1\cdot\mathbf S_3)
-\mathbf S_3(\mathbf S_0\cdot\mathbf S_2),\\
V_2&=(\mathbf S_1-\mathbf S_2)(\mathbf S_0\cdot\mathbf S_3),\\
V_3&=\mathbf S_3(\mathbf S_0\cdot\mathbf S_1)
-\mathbf S_0(\mathbf S_2\cdot\mathbf S_3).
\end{aligned}
\]

Then

\[
P_3\delta(J-W)=\frac{13U-2V_1+2V_2+4V_3}{19}.
\]

Let \(w(a,b,c,d)\) denote the displayed multilinear four-site minimizer. Its weight-five derivative is the compact expression

\[
P_5\delta W=\sum_x\left[
w(\mathbf S_x\times\mathbf S_{x+1},\mathbf S_{x+2},\mathbf S_{x+3},\mathbf S_{x+4})
-w(\mathbf S_x,\mathbf S_{x+1},\mathbf S_{x+2},\mathbf S_{x+3}\times\mathbf S_{x+4})
\right].
\]

Only the outside bonds can raise the weight of a four-site word, which proves this formula directly.

## Controlled weight-five embedding

Use the zero-mode notation of the preceding note. Its long-separation weight-three part is, up to the common factor \(i\),

\[
\mathcal T_k[j]=\sqrt{\frac8L}\sum_x\sum_{r\geq r_0}
e^{-ik(x+(r+1)/2)}
\left[a_r(\mathbf j_x\times\mathbf S_{x+r+1})^z
-b_r(\mathbf S_x\times\mathbf j_{x+r})^z\right],
\]

where

\[
a_r=e^{-ik/2}g_r-g_{r+1},\qquad
b_r=e^{ik/2}g_r-g_{r+1},\qquad
g_r=A\rho^{r-2},\quad
\rho^2=\frac{1-s}{1+s}.
\]

Choose any fixed \(r_0\) large enough that the two clusters and their first derivatives are disjoint. Center the four-site density \(W_x\) on the same bond center as \(j_x\). Define \(\mathcal T_k[W]\) by replacing the current in this formula with \(W\), and add the pure-weight-five correction

\[
w_{5,k}=-i\mathcal T_k[W]
\]

to the original \(v_k=A_k+w_{3,k}\). The finitely many omitted separations have coefficients \(O(s)\) and affect the squared-norm asymptotics only at \(O(s^2)\). Weight five cannot couple directly to weight two, so the previously exact weight-two cancellation remains intact.

For any fixed-range vector density \(X\), disjoint-support factorization and the geometric tail give

\[
\|\mathcal T_k[X]\|^2=16\chi_Xs+O(s^2).
\]

For example, \(\chi_J=1/8\) recovers \(\|w_{3,k}\|^2=2s+O(s^2)\). The factor follows from the two crossed spin components, each distant spin variance \(1/4\), and \(\sum_r|a_r|^2=\sum_r|b_r|^2=2s+O(s^2)\). Finite shifts within a local density change the tail factors only by \(1+O(s)\), so the density susceptibility includes all same-cluster overlap correctly.

The same estimate applied after differentiation proves, for \(\widetilde v_k=v_k+w_{5,k}\),

\[
\begin{aligned}
\|w_{5,k}\|^2&=\frac{42}{361}s+O(s^2),\\
\|P_4\mathcal L\widetilde v_k\|^2&=\frac{201}{361}s+O(s^2),\\
\|P_6\mathcal L\widetilde v_k\|^2&=\frac{46}{361}s+O(s^2).
\end{aligned}
\]

Derivative terms acting on the distant spin gain another separation difference and contribute only at order \(s^3\) in squared norm. Boundary-overlap terms account for the stated \(O(s^2)\) remainder. Thus

\[
\boxed{
\|\mathcal L\widetilde v_k\|^2=\frac{13}{19}s+O(s^2),\qquad
\|\widetilde v_k\|^2=1+\frac{764}{361}s+O(s^2).
}
\]

This constructs the promised weight-five correction and controls its leading residual. It partially improves the return rather than silently assuming that the acceleration channel is eliminated.

## Consequence for the resolvent bound

Let \(\widetilde w_k=w_{3,k}+w_{5,k}\), and define its exact norms

\[
\widetilde h(k)=\|\widetilde w_k\|^2,
\qquad
\widetilde\ell(k)=\|P_{\geq4}\mathcal L\widetilde v_k\|^2.
\]

The same two-direction variational argument as before gives

\[
R(k,z)\geq
\frac{z}{z^2+d-d^2/[d+\widetilde\ell(k)+z^2\widetilde h(k)]},
\qquad d=2s^2.
\]

On the proposed joint scale \(z^2=O(s^3)\), its denominator is

\[
z^2+2s^2-\frac{76}{13}s^3+O(s^4).
\]

The previous coefficient of \(s^3\) was four; the finite local return improves it to \(76/13\). The leading \(2s^2\) remains, so this lower bound still vanishes after the KPZ resolvent rescaling. Obtaining the required scale would require a qualitatively stronger return, not just dropping the explicit weight-six cost.

## Relation to nonlocal conserved-charge dressing

[The conserved-charge route](conserved-charge-dressing.md) uses the exactly conserved product \(M^zQ_3\). Its weight-two part is \(J_1^z/2-J_2^z/4\), while its weight-four part is nonlocal and quadratically extensive. This does not contradict the finite-range obstruction.

In fact the source combination is not an orthogonal exception. For a finite-separation current \(Q_f=\sum_r f_rJ_r\), the triple coefficients telescope to

\[
(K,P_3\delta Q_f)_\mathrm{dens}=\frac{f_1}{16}.
\]

Therefore the acceleration of \(J_1/2-J_2/4\) has overlap \(1/32\) with the functional. The distinction is its nonlocal weight-four correction: boundary pairings survive for the uncut product, whereas they vanish per site for a fixed-range density. A smooth cutoff must retain those terms, precisely as in the conserved-charge calculation.

The next useful microscopic target is consequently a return with growing spatial range, or an explicitly controlled nonlocal conserved-charge combination, whose norm and boundary leakage are tracked together. The local calculation here supplies both an optimized finite-block starting point and a quantitative reason why fixed-range completion cannot reach the desired frequency scale.
