# A Dirichlet bound for the composite current source

Date: 2026-10-29. Status: exact finite-dimensional unitary calculation, not independently reviewed. No numerical computation was performed.

The source of the iterated current has a divergence representation in the finite unitary dilation of its auxiliary channel. This gives a bound for the complete signed spatial Fourier tail without estimating the channel's mixing time:

\[
\boxed{
\sup_{k\in\mathbb R}
\left|\left\langle\Pi Q_n\Pi,
(I-e^{ik}\mathcal E_n)^{-1}Q_n\right\rangle\right|
\leq\frac{1-t_a^n}{4}
\leq\frac{n\chi_a}{a^4},
}
\tag{1}
\]

where $\chi_a=(a^2-1/4)/3$ and $t_a=1-4\chi_a/a^4$. It holds for every finite auxiliary size $a\geq1$ and every positive integer $n$. The inverse is restricted to centered auxiliary matrices.

This improves the current-average estimate to

\[
\sup_k\|J_n(k)\|_k^2\leq C\left(\frac1n+\frac n{a^2}\right).
\]

Combining it with the exact primitive norm and choosing $a=n$ gives

\[
\boxed{z\widetilde G(z)\leq Cz^{2/7},\qquad M_2(t)\leq Ct^{12/7}.}
\tag{2}
\]

The uniform momentum and frozen-profile consequences are developed in [the iterated-current note](iterated-current-gauge.md). Equation (1) bounds a signed Fourier sum, not the sum of absolute spatial correlations.

## Finite channel and exact source

Let $V=U_n\cdots U_1$ be the product of the zero-rapidity physical–auxiliary gates, and write

\[
\mathcal E(X)=\operatorname{tr}_{1/2}[V^\dagger(I\otimes X)V],
\]

\[
\mathcal T_\alpha(X)
=\operatorname{tr}_{1/2}[V^\dagger(\sigma^\alpha\otimes X)V],
\qquad R^\alpha=\mathcal T_\alpha(I).
\tag{3}
\]

Every trace and Hilbert–Schmidt inner product is normalized. The [finite source contraction](iterated-current-gauge.md#composite-auxiliary-channel-and-its-source) is

\[
\boxed{
Q_n^z=\frac14\left[\mathcal T_y(R^x)-\mathcal T_x(R^y)\right].
}
\tag{4}
\]

Probe-order reversal $\Pi$ obeys $\Pi V\Pi=V^\dagger$ and $\mathcal E^*=\Pi\mathcal E\Pi$. The reversed detector is $\Pi Q_n\Pi$, with an overall minus sign in the physical tail pairing.

The affine physical Pauli transformation has the form

\[
V^\dagger\boldsymbol\sigma V=P_n\boldsymbol\sigma+\boldsymbol R,
\qquad P_n=A_1\cdots A_n.
\]

The single-carrier contraction $\operatorname{tr}_s(A_iA_i^\dagger)=t_aI_3$ and independent auxiliary traces give $\operatorname{tr}_{\mathrm{aux}}(P_nP_n^\dagger)=t_a^nI_3$. Unitarity and orthogonality of the physical Pauli part to its physical trace therefore imply

\[
\boxed{\|R^\alpha\|_2^2=1-t_a^n,\qquad \alpha=x,y,z.}
\tag{5}
\]

This is the same exact norm decomposition as the [original-site survival identity](moving-current-gauge.md#exact-survival-of-the-original-site), applied to the finite gate.

## A source in the unitary dilation

Define a matrix on the physical qubit and all auxiliaries by

\[
\boxed{
F=\frac{\sigma^y\otimes R^x-\sigma^x\otimes R^y}{4}.
}
\tag{6}
\]

Equations (3)–(4) say $Q_n=\operatorname{tr}_{1/2}(V^\dagger F V)$. Moreover

\[
\operatorname{tr}_{1/2}F=0,
\qquad
\boxed{\|F\|_2^2=\frac{1-t_a^n}{8}.}
\tag{7}
\]

For every auxiliary matrix $X$ and every $\zeta$ on the unit circle, physical trace zero permits the exact subtraction

\[
\boxed{
\langle Q_n,X\rangle
=\langle F,V(I\otimes X)V^\dagger-\zeta(I\otimes X)\rangle.
}
\tag{8}
\]

The squared norm of the difference is

\[
\boxed{
\|V(I\otimes X)V^\dagger-\zeta(I\otimes X)\|_2^2
=2\operatorname{Re}\langle X,(I-\zeta\mathcal E)X\rangle.
}
\tag{9}
\]

This follows by expanding the square and cycling the full finite trace. In particular, its right side is nonnegative even though $\mathcal E$ need not be normal or self-adjoint.

Put

\[
\mathcal D_\zeta(X)=\operatorname{Re}\langle X,(I-\zeta\mathcal E)X\rangle,
\qquad \kappa_n=\frac{1-t_a^n}{4}.
\]

Cauchy–Schwarz in the dilation gives the exact source estimate

\[
\boxed{|\langle Q_n,X\rangle|^2\leq\kappa_n\mathcal D_\zeta(X).}
\tag{10}
\]

To obtain the detector estimate, apply (10) to $\Pi X\Pi$ with phase $\bar\zeta$. Since $\Pi\mathcal E\Pi=\mathcal E^*$,

\[
\mathcal D_{\bar\zeta}(\Pi X\Pi)=\mathcal D_\zeta(X).
\]

Hence

\[
\boxed{|\langle\Pi Q_n\Pi,X\rangle|^2
\leq\kappa_n\mathcal D_\zeta(X).}
\tag{11}
\]

Both estimates use the same phase-dependent Dirichlet form. No comparison with a one-step Hermitian gap is needed.

## Resolvent and Fourier tail

At fixed finite $(a,n)$, the [composite absorption estimate](composite-carrier-gap.md) excludes peripheral eigenvalues on centered matrices. It justifies the inverse and convergent geometric series below. No quantitative mixing constant from that result enters this estimate.

Take $X=(I-\zeta\mathcal E)^{-1}Q_n$. Then

\[
\mathcal D_\zeta(X)=\operatorname{Re}\langle X,Q_n\rangle
\leq|\langle Q_n,X\rangle|
\leq\sqrt{\kappa_n\mathcal D_\zeta(X)}.
\]

Thus $\mathcal D_\zeta(X)\leq\kappa_n$, and (11) proves

\[
\left|\langle\Pi Q_n\Pi,(I-\zeta\mathcal E)^{-1}Q_n\rangle\right|
\leq\kappa_n.
\]

Since $0\leq t_a\leq1$, Bernoulli's inequality gives

\[
\kappa_n\leq\frac{n(1-t_a)}4
=\frac{n\chi_a}{a^4}\leq\frac n{3a^2}.
\tag{12}
\]

For the physical transformed-current correlation

\[
C_n(x)=\tau(j_x\theta_a^n(j_0)),
\]

the exact source–detector formula is $C_n(x)=-\langle\Pi Q_n\Pi,\mathcal E_n^{x-2}Q_n\rangle$ for $x\geq2$. Summing with a Fourier phase and applying (1) gives

\[
\boxed{
\sup_k\left|\sum_{x\geq2}e^{-ikx}C_n(x)\right|
\leq\frac{1-t_a^n}{4}\leq\frac n{3a^2}.
}
\tag{13}
\]

The prefactor from the starting displacement $x=2$ has modulus one. The finite geometric contact terms at $x=0,1$ are retained separately when estimating the averaged current.

## Why the bound is stronger

The prior source-specific absorption argument controlled every absolute spatial correlation separately and paid the source relaxation length. The source in (8) is instead a discrete divergence in the exact unitary dilation. Its small norm bounds the resolvent pairing directly. Cancellations within the signed Fourier tail remain present, uniformly for every phase.

The [sequential continuum calculation](sequential-carrier-source.md) suggested this structure: its leading current source is an oriented polygon area, expressible as the divergence of a commutator of noise fields. The finite identities (6)–(11) prove the needed statement without passing to that continuum limit or imposing a diffusion closure.

The linear dependence on $n$ is sharp for the source-only inverse-energy estimate: [the source-norm calculation](source-norm-sharpness.md) proves that the continuum source has squared inverse-energy norm bounded above and below by positive constants times $n$. Improving (13) to a bound independent of $n$ must therefore exploit its reversed detector. The [signed area-tail calculation](current-area-tail.md) gives an exact two-carrier coefficient and geometric alternating cancellation at zero spatial lag, but does not yet control the integrated signed tail uniformly in $n$.
