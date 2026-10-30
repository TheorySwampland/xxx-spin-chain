# A carrier Gram criterion for the difference flow

Date: 2026-10-29. Status: exact variational reduction and static covariance calculation, not independently reviewed. No numerical computation was performed.

The difference charge

\[
K_a=\frac{Q_a(0)}{2a^3\gamma_a},
\qquad
\gamma_a=\frac{4a^2-1}{3a^2},
\qquad D_a=H-K_a
\tag{1}
\]

generates a flow commuting with both of its constituents and with every boundary transformation. Freezing this difference flow on the scaled physical spin packets would identify the corresponding physical and corrected-charge evolutions on those packets. An exact current variational principle supplies a sufficient criterion using a finite carrier Gram matrix. This is an upper-bound construction, complementary to the signed mixed-current cancellation in [the companion note](mixed-current-cancellation.md).

The positive Gram data are additional information: the small signed overlap does not imply that the full current source is small. In fact the corrected-charge current tends to zero in the zero-momentum susceptibility norm as $a\to\infty$, so the unfiltered difference-current source retains the leading physical-current Gram. This does not rule out a small optimized variational remainder at a scale-dependent Laplace parameter.

## Exact current and height relation

Use physical spins $S=\sigma/2$ and the current

\[
j_{H,x}^\alpha=(\boldsymbol S_x\times\boldsymbol S_{x+1})^\alpha,
\qquad
\delta_H S_x^\alpha=j_{H,x-1}^\alpha-j_{H,x}^\alpha,
\qquad \delta_Q=i[Q,\cdot].
\]

Write $U_a=\theta_{a,0}$. The exact centered rapidity derivative gives

\[
\boxed{
j_{K_a,x}^\alpha
=\frac1{2a^2\gamma_a}
U_a^{-1}\left(
\left.\partial_\lambda B_{a,\lambda;x+1}^\alpha\right|_{\lambda=0}
\right),
\qquad
j_{D_a}=j_H-j_{K_a}.
}
\tag{2}
\]

At $a=1$, the boundary transformation is a lattice shift and $\partial_\lambda B_{1,\lambda;x}|_0=2j_{H,x}$, so $j_{K_1}=j_H$ exactly. The normalization therefore retains the fundamental endpoint.

For any finite carrier label $i=(b_i,v_i)$ let $U_i=\theta_{b_i,v_i}$ and anchor its boundary spin at the cut after the current bond. The exact height relation is

\[
\boxed{
\delta_{D_a}B_i=(I-U_i)j_{D_a}.
}
\tag{3}
\]

The common anchor shift is suppressed from now on. All labels are finite before taking the operator-Hilbert-space limits. The established finite-label charge flows and their boundary identities give the graph-domain interpretation of (2)–(3); no uniform derivative-domain claim as the labels grow is needed for the finite trial below.

## Positive current variational principle

Work in one spatial momentum fiber, or its nonnegative wave-packet average, with the tracial Hilbert inner product conjugate-linear in its first entry. Let $\mathcal D=\delta_{D_a}$ be the closed skew-adjoint generator and $J=j_{D_a}$ its current vector. Put

\[
G_D(k,z)
=\operatorname{Re}\langle J,(z-\mathcal D)^{-1}J\rangle_k
=\left\langle J,\frac{z}{z^2-\mathcal D^2}J\right\rangle_k,
\qquad z>0.
\]

The following identity is exact:

\[
\boxed{
G_D(k,z)
=\inf_{B\in\operatorname{Dom}\mathcal D}
\left\{z\|B\|_k^2
+\frac1z\|J-\mathcal D B\|_k^2\right\}.
}
\tag{4}
\]

For a spectral value $i\omega$ of $\mathcal D$, minimizing $z|b|^2+z^{-1}|j-i\omega b|^2$ gives $z|j|^2/(z^2+\omega^2)$. Joint spectral calculus proves (4). Equivalently the minimizer is $-\mathcal D(z^2-\mathcal D^2)^{-1}J$, which belongs to the generator domain. In particular (4) supplies an upper bound from any explicit trial primitive, rather than requiring control of the full instantaneous current norm.

Choose the transformed carrier family

\[
C_i=U_a^{-1}B_i,
\qquad
F_i=(I-U_i)J,
\qquad
\mathcal D C_i=U_a^{-1}F_i.
\]

Define its finite matrices and overlap vector by

\[
\mathsf C_{ij}=\langle C_i,C_j\rangle_k,
\qquad
\mathsf M_{ij}=\langle\mathcal D C_i,\mathcal D C_j\rangle_k,
\qquad
v_i=\langle\mathcal D C_i,J\rangle_k.
\tag{5}
\]

The family may first be quotiented by any null linear combinations. Restricting (4) to $B=\sum_i c_i C_i$ and minimizing the resulting finite quadratic form gives

\[
\boxed{
G_D(k,z)\leq\frac{\mathcal E_a(k,z)}z,
\qquad
\mathcal E_a(k,z)
=\|J\|_k^2
-v^\dagger(\mathsf M+z^2\mathsf C)^{-1}v
\geq0.
}
\tag{6}
\]

If redundant vectors are retained, the inverse is replaced by the inverse on the non-null quotient. Equation (6) allows the number and labels of the carriers to depend on $a,k,z$; proving that its remainder is small then requires estimates for the actual growing matrices.

## Static transformed-current target

All data in (5) are equal-time quantities. Unitarity, translation commutation, and (3) give

\[
\mathsf C_{ij}=\langle B_i,B_j\rangle_k,
\qquad
\boxed{\mathsf M_{ij}=\langle(I-U_i)J,(I-U_j)J\rangle_k.}
\tag{7}
\]

The static carrier covariance in the first identity is already explicit. The second asks for the joint transformed-current Gram, including its cross terms. It cannot be replaced by the signed current–carrier overlap.

There is also a useful expression for the overlap vector. Let $F_a=(I-U_a)J=\mathcal D B_a$ and $g_i=\langle F_i,J\rangle_k$. Then $U_aJ=J-F_a$ implies

\[
\boxed{
v_i=g_i-\langle F_i,F_a\rangle_k.
}
\tag{8}
\]

For every unitary $U_i$, $\operatorname{Re}g_i=\|F_i\|_k^2/2$. Any imaginary parts and phases at nonzero momentum must still be retained. Thus a complete transformed-current Gram determines both the numerator and the cost in (6). This identifies a concrete positive quantity for a finite-matrix or fused-R calculation.

Applying one common transformation to both sides of a covariance does not change its dynamics: for every constituent flow $\alpha_t$ commuting with $U_a$,

\[
\langle U_a^{-1}B_i,\alpha_t(U_a^{-1}B_j)\rangle_k
=\langle B_i,\alpha_t(B_j)\rangle_k.
\]

The transformed bath therefore presents no difficulty for diagonal carrier resolvents. Its mixed-current overlap remains a separate object from (7)–(8).

## Exact corrected-current covariance

Let

\[
r_a=1-a^{-2},
\qquad
t_a=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right),
\qquad
H_n=\sum_{r=1}^n\frac1r.
\]

The [stationary derivative matrix](stationary-pair-matrix-law.md) has squared norm $t_a$ in one spin component. Differentiating the exact mixed spatial covariance at two equal zero rapidities gives

\[
\tau\left(
\left.\partial_\lambda B_{a,\lambda;x}^\alpha\right|_0
\left.\partial_\mu B_{a,\mu;y}^\alpha\right|_0
\right)=t_a r_a^{|x-y|}.
\]

The derivatives of $r_{a,\lambda}$ vanish at zero rapidity, so no additional spatial term enters this mixed derivative. Since $U_a^{-1}$ is a common trace-preserving transformation commuting with spatial shifts, (2) proves

\[
\boxed{
\tau(j_{K_a,x}^\alpha j_{K_a,y}^\alpha)
=\frac{t_a}{4a^4\gamma_a^2}r_a^{|x-y|},
\qquad
\|j_{K_a}^\alpha\|_0^2
=\frac{t_a(2a^2-1)}{4a^4\gamma_a^2}
=O\!\left(\frac{\log a}{a^2}\right).
}
\tag{9}
\]

Here $\|\cdot\|_0$ is the zero-momentum susceptibility norm. At $a=1$ the expression is $1/8$, the physical-current value. The corresponding finite-momentum covariance is the explicit Poisson kernel

\[
\|j_{K_a}^\alpha\|_k^2
=\frac{t_a}{4a^4\gamma_a^2}
\frac{1-r_a^2}{1-2r_a\cos k+r_a^2}.
\tag{10}
\]

Every $U_i$ is an isometry in this susceptibility space. Consequently

\[
\boxed{
\|\delta_{K_a}B_i\|_0
=\|(I-U_i)j_{K_a}\|_0
\leq2\|j_{K_a}\|_0
=O\!\left(\frac{\sqrt{\log a}}a\right),
}
\tag{11}
\]

uniformly in the finite bath label $i$. Thus $j_{D_a}\to j_H$ in this norm, and every unfiltered difference-force Gram entry approaches the corresponding physical-force entry uniformly in the bath labels. For example, with $h=\|j_H\|_0=1/\sqrt8$ and $k_a=\|j_{K_a}\|_0$,

\[
\left|\langle\delta_{D_a}B_i,\delta_{D_a}B_j\rangle_0
-\langle\delta_HB_i,\delta_HB_j\rangle_0\right|
\leq8h k_a+4k_a^2.
\tag{12}
\]

Entrywise control does not give a uniform inverse for a growing Gram matrix. In particular the regularized Schur remainder in (6) may have a more delicate limit than any one entry.

For a zero-rapidity bath of size $b$, the [exact physical force Gram](current-range-closure.md) is

\[
\|\delta_HB_b\|_0^2
=\frac{b^2-1/4}{3b^2}(1-b^{-2}).
\]

Combining this with (11) shows that if $a\to\infty$ and $b\to\infty$, then

\[
\liminf\|\delta_{D_a}B_b\|_0\geq\frac1{\sqrt3}.
\tag{13}
\]

Hence the full source does not inherit an $(a/b)^2$ suppression from the signed scale-separated mixed overlap. The suppression must be used in an optimized or spectrally filtered object, not substituted for a bound on (7).

## Frozen-spin criterion

Let $R_D(k,z)=4\langle S^z,(z-\mathcal D)^{-1}S^z\rangle_k$ be the normalized physical-spin resolvent; the factor four is the inverse susceptibility $\chi^{-1}$ for $\chi=\|S^z\|_k^2=1/4$. Write $d(k)=1-e^{ik}$. The exact continuity equation and spectral calculus give

\[
\boxed{
1-zR_D(k,z)
=\frac{4|d(k)|^2}{z}G_D(k,z)
\leq\frac{4|d(k)|^2}{z^2}\mathcal E_a(k,z).
}
\tag{14}
\]

The left side is real and nonnegative. This identity uses the full current resolvent; no projected-memory approximation is made.

At $k=\delta^2p$ and Laplace parameter $\delta^3z$, a sufficient carrier-Gram estimate is

\[
\boxed{
\delta^{-6}\int\psi(p)|d(\delta^2p)|^2
\mathcal E_{a_\delta}(\delta^2p,\delta^3z)\,dp
\longrightarrow0
\qquad(\psi\geq0,\ \psi\in C_c^\infty,\ z>0).
}
\tag{15}
\]

For bounded nonzero momentum windows, a uniform remainder $o(\delta^2)$ is sufficient. Equation (15) implies that the averaged scaled difference-flow resolvent converges to $1/z$. The same positive spectral-measure argument as in [the averaged resolvent criterion](resolvent-criterion.md) then gives a frozen spin covariance, uniformly on compact scaled-time intervals.

Finally, commuting flows satisfy

\[
e^{t\delta_H}-e^{t\delta_{K_a}}
=e^{t\delta_{K_a}}(e^{t\delta_{D_a}}-I).
\]

In particular, for any spin packet $q$,

\[
\|e^{t\delta_H}q-e^{t\delta_{K_a}}q\|^2
=\|e^{t\delta_{D_a}}q-q\|^2
=2\|q\|^2-2\operatorname{Re}\langle q,e^{t\delta_{D_a}}q\rangle.
\]

A frozen diagonal covariance of the difference flow is therefore enough to make these two evolutions agree strongly on the corresponding spin wave packets. Equation (15), with the explicit positive remainder (6), is a sufficient microscopic comparison target. The present calculation does not establish its smallness; it specifies the static Gram information and the optimization that would establish it without a generator-norm limit.
