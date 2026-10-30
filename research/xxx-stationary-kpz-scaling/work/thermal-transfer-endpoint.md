# The infinite-temperature transfer endpoint and its spin defect

Date: 2026-10-30. Status: exact finite-transfer identities and a boundary-source obstruction, not independently reviewed. No numerical computation was performed.

The static quantum transfer matrix at the infinite-temperature endpoint is rank one, but its nonzero spectral projector becomes exponentially nonorthogonal with the Trotter width. A traceless spin insertion has an exactly vanishing contraction in one orientation. These facts make the endpoint singular for a termwise dynamical form-factor limit; they do not evaluate the mixed real-time transfer.

This transfer is distinct from [the forward-train temporal channel](temporal-spin-sector.md). Its degeneracy is a different obstruction: it is diagonalizable, and the nonzero projector itself is badly conditioned.

The rank-one collapse, projector norm and need to retain the dynamical regulator were already recorded in [the thermal-resolvent note](thermal-resolvent.md). They are included here to fix the source convention. The additional statements are the oriented insertion identity (7) and the explicit local paired-charge test (10).

## Alternating permutation transfer

Let $P$ be the permutation on $\mathbb C^d\otimes\mathbb C^d$ and put

\[
|I\rangle=\sum_{a=1}^d|a,a\rangle,
\qquad Q=P^{t_1}=|I\rangle\langle I|.
\tag{1}
\]

With ordinary auxiliary trace define the static width-$2M$ transfer

\[
t_M=\operatorname{tr}_a
\left[P_{a,2M}Q_{a,2M-1}\cdots P_{a,2}Q_{a,1}\right].
\tag{2}
\]

This is the alternating regular-point contraction of the usual quantum-transfer construction, since its two orientations reduce to $P$ and its partial transpose. Scalar normalization or reversal of the train changes the corresponding scalar or transpose conventions, not the rank-one phenomenon below.

Write an input basis vector as $|u_1,v_1,\ldots,u_M,v_M\rangle$. Each pair of factors in (2) equates the outgoing physical pair and sends the old even-site index into the next auxiliary line. Closing that line imposes $v_j=u_{j+1}$ cyclically. Hence

\[
\boxed{
t_M=|\Omega_{\rm pair}\rangle\langle\Omega_{\rm cyc}|,
\qquad
|\Omega_{\rm pair}\rangle=\bigotimes_{j=1}^M|I\rangle_{2j-1,2j},
}
\tag{3}
\]

where

\[
\langle\Omega_{\rm cyc}|u_1,v_1,\ldots,u_M,v_M\rangle
=\prod_{j=1}^M\delta_{v_j,u_{j+1}},\qquad u_{M+1}=u_1.
\]

There are $d^M$ unit entries in each vector, while their overlap equates every index. Therefore

\[
\boxed{
\|\Omega_{\rm pair}\|^2=\|\Omega_{\rm cyc}\|^2=d^M,
\qquad
\langle\Omega_{\rm cyc}|\Omega_{\rm pair}\rangle=d,
\qquad t_M^2=dt_M.
}
\tag{4}
\]

The spectrum consists of $d$ once and zero on its complement. The spectral projector at $d$ is $E_M=t_M/d$, and

\[
\boxed{\|E_M\|_{2\to2}=d^{M-1}.}
\tag{5}
\]

The norm is the ordinary Hilbert-space norm on the temporal register. A uniform scalar rescaling of that inner product leaves (5) unchanged. Thus the exact eigenvalues alone give no width-uniform bound on general source contractions.

## Traceless physical insertion

Insert a matrix $A$ on the auxiliary trace in (2), writing $t_M(A)=\operatorname{tr}_a[A_a\cdots]$. The same contraction replaces one cyclic link by the matrix elements of $A$:

\[
t_M(A)=|\Omega_{\rm pair}\rangle\langle\Omega_{\rm cyc};A|,
\qquad
\langle\Omega_{\rm cyc};A|\Omega_{\rm pair}\rangle
=\operatorname{tr}A.
\tag{6}
\]

In particular,

\[
\boxed{
t_M(A)t_M=(\operatorname{tr}A)t_M,
\qquad
t_Mt_M(A)=d\,t_M(A).
}
\tag{7}
\]

For a spin source, $\operatorname{tr}A=0$. One orientation is killed exactly while the other is retained. At strictly zero physical time this is consistent with the vanishing of separated spin correlations. It cannot be used to delete the corresponding regulated dynamical sector.

## The dynamical thermal form-factor formula retains the regulator

[Göhmann–Karbach–Klümper–Kozlowski–Suzuki, equations (33) and (36)](https://arxiv.org/html/1708.04062v3) give a thermal form-factor representation using a time-dependent quantum transfer matrix. Before the Trotter limit, the temporal dependence contains eigenvalue ratios of the form

\[
\left[\frac{\rho_{n,N}(t_R/N)}{\rho_{n,N}(-t_R/N)}\right]^{N/2},
\tag{8}
\]

together with the spatial factor and the regulated source form factors. The formal limiting frequency contains a logarithmic derivative $\rho_n'(0)/\rho_n(0)$. The arbitrary-local-operator version is developed by [Göhmann–Kozlowski–Minin, Section 2](https://arxiv.org/html/2307.13789v2).

At the static endpoint (3), every nonleading eigenvalue is zero. Substituting those values separately into (8), its logarithmic derivative, or the source amplitudes is therefore unjustified. The physical mixed-time transfer retains the small spectral-parameter factors before this collapse. A viable use of the form-factor route must control or resum the source-weighted expression before removing that regularization. Equations (3)–(7) identify a singular limit; they do not contradict the regulated formula.

## The local triplet is not the thermofield vacuum

Let $\Omega=\operatorname{vec}(I)/\sqrt{2^L}$ on the doubled physical chain, with right action represented by a transpose. For every operator $Q$,

\[
(Q_L-Q_R^{\mathsf T})\Omega=0,
\qquad
(Q_L-Q_R^{\mathsf T})A_L\Omega=[Q,A]_L\Omega.
\tag{9}
\]

For the XXX energy-current charge

\[
Q_3=\sum_j\boldsymbol S_j\cdot
(\boldsymbol S_{j+1}\times\boldsymbol S_{j+2}),
\]

the localized spin obeys, on a periodic chain large enough to keep the three intersecting supports distinct,

\[
\boxed{\|[Q_3,S_0^z]\|_{2,\tau}^2=\frac3{16}.}
\tag{10}
\]

There are three triples containing site zero. On each triple, four terms of the epsilon tensor survive the commutator with $S_0^z$. They are orthogonal three-site Pauli monomials, each with squared tracial norm $1/64$. Different supports are also orthogonal, proving (10).

The normalized spin source is a local triplet on the doubled vacuum, and (10) shows that it breaks the vacuum's paired-charge identities. A homogeneous variation of a product boundary matrix instead produces $\sum_jS_j^z\Omega$, which is the conserved zero-momentum source. It does not create a localized or nonzero-momentum spin defect.

The odd-charge conditions for homogeneous integrable initial states are described in [Piroli–Pozsgay–Vernier, Section 3](https://arxiv.org/html/1709.04796v2). They cannot be transferred unchanged from the vacuum to the local spin source in (9). This statement excludes that direct substitution; it is not a theorem excluding all inhomogeneous integrable defects or all generalized boundary constructions.

## Remaining source problem

The microscopic two-point function is a local-defect amplitude of a doubled integrable system. Both the [marked permutation loop](permutation-loop-source.md) and the transfer endpoint above show that keeping only the unmarked or homogeneous vacuum data deletes essential source information.

The remaining concrete target is a controlled resummation of the regulated mixed-time quantum transfer matrix with its local spin defect, including the nonorthogonal source weights, before taking the infinite-temperature and large-width limits. No positive source-preserving transfer kernel or stationary KPZ asymptotic has been obtained here.
