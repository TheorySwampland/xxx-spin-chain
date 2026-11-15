# Exact harmonic projection of the calibrated bond current

Date: 2026-11-15. Status: exact finite-spin identity and analytic consequence, not independently reviewed. No numerical simulation was performed.

The susceptibility-normalized, clock-calibrated quantum bond current has an exact classical symbol: it is the product-harmonic truncation of the singular Ishimori current. The harmonic-Casimir Hamiltonian itself has, apart from its scalar part, exactly the same spherical-harmonic coefficients as $\log(2+2n\cdot m)$ through the last allowed rank. This strengthens the regular-interior cancellation in [the second-order bond calculation](second-order-bond-liouvillian.md#source-normalization-and-calibrated-clock). It is an identity for the actual uncut finite-spin current, but supplies no estimate on the propagation of a nonlinear chain source.

## Angular Laplacian identity

Let $s\geq1/2$, $a=s+1/2$, $d=2s+1=2a$, and $K=2s=d-1$. On two spin-$s$ factors let $P_J$ project onto physical total spin $J$, $0\leq J\leq K$, and put

\[
h=2H_J=\sum_{J=0}^{K}2H_JP_J,
\qquad H_0=0,
\qquad
\Lambda_1 A=\sum_{\alpha}[S_1^\alpha,[S_1^\alpha,A]].
\tag{1}
\]

Then

\[
\boxed{\Lambda_1 h=I-d^2P_0.}
\tag{2}
\]

Here is a derivation retaining every physical total-spin block. Write $c=s(s+1)=(d^2-1)/4$. The vector $S_1$ connects only $J,J\pm1$. Its same-$J$ compression is $(S_1+S_2)/2$, because exchange reverses $S_1-S_2$ and each total-spin sector has a fixed exchange parity. Define the scalar transition strengths by

\[
\sum_\alpha P_JS_1^\alpha P_{J\pm1}S_1^\alpha P_J
=t_J^\pm P_J.
\]

Completeness and the same-sector compression give $t_J^++t_J^-=c-J(J+1)/4$. Trace cyclicity gives $(2J+1)t_J^+=(2J+3)t_{J+1}^-$, and $t_0^-=0$. These two relations determine the strengths recursively:

\[
\boxed{
t_J^- =\frac{J(d^2-J^2)}{4(2J+1)},\qquad
t_J^+ =\frac{(J+1)(d^2-(J+1)^2)}{4(2J+1)}.
}
\tag{3}
\]

For an arbitrary invariant spectral function $F_J$,

\[
(\Lambda_1F)_J
=2t_J^+(F_J-F_{J+1})+2t_J^-(F_J-F_{J-1}),
\tag{4}
\]

with absent endpoint terms omitted. For $F_J=2H_J$ and $J\geq1$, this is

\[
4\left(\frac{t_J^-}{J}-\frac{t_J^+}{J+1}\right)=1.
\]

At $J=0$ it is $-4t_0^+=1-d^2$. This proves (2), including both endpoints.

## Exact Hamiltonian symbol

Use the product Stratonovich–Weyl isometry $\mathcal I_a$ of [the bond calculation](second-order-bond-liouvillian.md#exact-harmonic-convention), with positive rank-one phases and the usual rank-$\ell$ tensor phases compatible with real spherical harmonics. Write $\Pi_a$ for the orthogonal product-harmonic projection onto ranks at most $K$ on each sphere. Put $w=n\cdot m$ and $u=2+2w$.

The singlet symbol is

\[
\boxed{
\mathcal I_a(P_0)
=\frac1{d^2}\sum_{\ell=0}^{K}(2\ell+1)(-1)^\ell P_\ell(w).
}
\tag{5}
\]

To obtain (5), choose real orthonormal rank-$\ell$ harmonics and their orthonormal tensor operators. In the singlet, the expectation of the equal tensor on the two factors is $(-1)^\ell$; this follows from the maximally entangled singlet and spin time reversal, which acts with parity $(-1)^\ell$ on a rank-$\ell$ tensor. The normalized product trace contributes $d^{-2}$. Summing over its $2\ell+1$ components gives the addition kernel $(2\ell+1)P_\ell(w)$. Thus the formula is independent of a choice of basis within the rank sector.

The isometry intertwines $\Lambda_1$ with the spherical Laplacian $-\Delta_n$. Equations (2) and (5) therefore give

\[
\boxed{
\mathcal I_a(h)=c_a+
\sum_{\ell=1}^{K}
\frac{(2\ell+1)(-1)^{\ell+1}}{\ell(\ell+1)}P_\ell(w),
}
\tag{6}
\]

where $c_a=\tau(h)$ is an irrelevant scalar. The scalar Legendre coefficients of $\log(2+2w)$ for $\ell\geq1$ are exactly those in (6). For example this follows by integrating the Legendre equation once against $\log(1+w)$; the endpoint term gives

\[
\frac12\int_{-1}^{1}\log(1+w)P_\ell(w)\,dw
=\frac{(-1)^{\ell+1}}{\ell(\ell+1)}.
\]

Since the logarithm is square integrable, its product-harmonic projection is unambiguous. Hence

\[
\boxed{\mathcal I_a(2H_J)=\Pi_a\log u+\text{scalar}.}
\tag{7}
\]

The constant in (7) need not equal zero and has no effect on a commutator.

## Actual current and exact clock

Define the physical bond current and the classical current by

\[
D_a=-i[2H_J,S_1],\qquad
g(n,m)=\frac{n\times m}{1+n\cdot m}.
\tag{8}
\]

Commutation with $S_1$ is represented exactly by the spherical rotation generator $J_n=-in\times\nabla_n$. Therefore $-i[h,S_1]$ has symbol $iJ_n\mathcal I_a(h)$. The rotation generator commutes with $\Pi_a$, and $iJ_n\log u=g$ in distributions. Consequently

\[
\boxed{\mathcal I_a(D_a)=\Pi_a g.}
\tag{9}
\]

The right side is the derivative of the finite expansion (6). Although $g\notin L^2$, each of its harmonic coefficients exists and this finite truncation is a smooth function. Equation (9) does not interpret $\Pi_a$ as a bounded operator applied to an $L^2$ current.

Explicitly, with $c=n\times m$,

\[
\Pi_a g
=c\sum_{\ell=1}^{K}
\frac{(2\ell+1)(-1)^{\ell+1}}{\ell(\ell+1)}P_\ell'(w).
\tag{9a}
\]

The $\ell$ summand has local harmonic ranks $(\ell,\ell)$, because it is obtained by a rotation derivative from $P_\ell(n\cdot m)$. Its squared norm in a fixed Cartesian component is $(2\ell+1)/[3\ell(\ell+1)]$.

To state the calibrated source identity, put $q_a=\sqrt{1-1/(4a^2)}$. The normalized coordinate $S_1/(aq_a)$ maps exactly to $n$, while the clock-calibrated bond generator is

\[
\widehat{\mathscr L}_a=q_a\bigl(-ia[2H_J,\,\cdot\,]\bigr).
\]

Its action on that coordinate is $D_a$. Thus

\[
\boxed{
\mathcal I_a\widehat{\mathscr L}_a X_a(n)=\Pi_a g,
\qquad
\mathcal I_a\widehat{\mathscr L}_a X_a(m)=-\Pi_a g.
}
\tag{10}
\]

Both susceptibility normalization and clock calibration are needed for the unit coefficient. For the uncalibrated clock the coefficient is $q_a^{-1}$.

## Harmonic norm and packet derivative

Different harmonic ranks in (9) are orthogonal. The vector rotation gradient has squared norm $\ell(\ell+1)$ on rank $\ell$, so

\[
\boxed{
\|D_a\|_2^2
=\|\Pi_a g\|_2^2
=\sum_{\ell=1}^{K}\frac{2\ell+1}{\ell(\ell+1)}
=2H_K+\frac1{K+1}-1.
}
\tag{11}
\]

This is the sum over all three vector components; each component has one third of this norm. The difference between any two cutoffs is given by the corresponding sub-sum, with no cancellation between ranks. In particular the current norm diverges logarithmically as $a\to\infty$.

The bond current has zero conditional mean at either endpoint: all ranks in (9) are positive on both spheres. Distinct bond currents are therefore orthogonal in the product state, including adjacent bonds. On a finite ring, or for a square-summable infinite-chain packet, define

\[
Z_N(f)=\sqrt{\frac3N}\sum_j f(j/N)n_j^z,
\qquad f_j=f(j/N).
\]

The full calibrated quantum generator, after the product-harmonic identification, acts on this source exactly as

\[
\boxed{
\widehat{\mathscr L}_{a,\mathrm{chain}}Z_N(f)
=\sqrt{\frac3N}\sum_j(f_j-f_{j+1})(\Pi_a g_j)^z,
}
\tag{12}
\]

and hence

\[
\boxed{
\|\widehat{\mathscr L}_{a,\mathrm{chain}}Z_N(f)\|_2^2
=\frac1N\left(2H_K+\frac1{K+1}-1\right)
\sum_j|f_j-f_{j+1}|^2.
}
\tag{13}
\]

For a fixed smooth compact profile, $N\sum_j|f_j-f_{j+1}|^2\to\|f'\|_2^2$. Thus (13) fixes the complete ultraviolet coefficient in the bare packet's generator variance.

## Propagation boundary

For every fixed finite harmonic detector, its weak pairing with the calibrated current agrees exactly with the classical current once the cutoff contains the detector. This gives a stronger source identity than an asymptotic second-order expansion. It also identifies why the bare generator cannot converge strongly in $L^2$: the omitted current has a non-square-integrable harmonic tail.

Equation (9) uses a single commutator with a linear spin coordinate. A further commutator acts on a nonlinear two-site current and its neighboring bonds; the product-harmonic isometry does not turn those commutators into the classical derivation. In particular (9) does not remove the nonzero adjacent-bond correction in [the local normal-form calculation](rank-one-bond-normal-form.md#an-actual-neighboring-current-calculation), prove a chain Egorov theorem, or compare the two evolutions at critical time. It supplies the exact source on which such a comparison must act.
