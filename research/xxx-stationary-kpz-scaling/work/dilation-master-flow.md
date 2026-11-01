# Brownian dilation as a cut-chain master flow

Date: 2026-11-01. Status: analytic dilation theorem, local generator identity, and an explicit moving-profile criterion, not independently reviewed. No numerical computation was performed.

Brownian dilation restricts to a measure-preserving flow of the complete unit-radius cut-chain factor. Its coarse action is an ordinary profile dilation, uniformly on compact radius sets. Its local generator nevertheless has an ultraviolet fluctuation of order $\sqrt{\log N}$ on packets of length $N$. The exact dilation commutator reduces the remaining shrinking-radius Euler estimate to a specified moving-profile dilation limit; the known compact-profile convergence does not establish that limit.

This is distinct from the quantum energy-current boost in [the boost note](boost-identity.md).

The later [iterated-current Euler theorem](chiral-euler-iteration.md) establishes the same shrinking-step limit and hence the moving-profile criterion below. The generator fluctuation and exact master identities recorded here remain valid; the stationary Ishimori profile is still open.

## Exact restriction and conjugacy

Let $\mathcal S_\eta W(x)=\eta W(x/\eta^2)$ and denote its Koopman operator by $C_\eta F=F\circ\mathcal S_\eta$. Write $T$ for the Koopman operator of $\mathcal T_{1,0}$ and $T_\eta$ for that of $\mathcal T_{\eta,0}$. The [Brownian rescaling identity](regularized-rapidity-flow.md#exact-brownian-rescaling) fixes the order:

\[
\boxed{T_\eta=C_\eta^{-1}TC_\eta.}
\tag{1}
\]

At the reference cut, scaling the carrier equation also gives $N_{1,0}\circ\mathcal S_\eta=N_{1/\eta,0}$. More generally,

\[
C_\eta n_j=T_{1/\eta}^{\,j}N_{1/\eta,0},
\qquad n_j=T^jN_{1,0}.
\tag{2}
\]

Every positive-label carrier belongs to the original unit-radius cut factor, and every positive-label transformation and its inverse preserves that factor, by [sequential reconstruction](sequential-carrier-reconstruction.md). Equation (2) and its inverse therefore show that $C_\eta$ restricts to an automorphism of the cut-chain probability algebra. It preserves the iid sphere state. Strong continuity follows from the Brownian dilation group and restriction to this reducing subspace.

For the centered radial map $R_\eta=T^{-1}T_\eta$, commutativity of all carrier transformations gives the exact identity

\[
\boxed{R_\eta^m=T^{-m}C_\eta^{-1}T^mC_\eta,
\qquad m\in\mathbb Z.}
\tag{3}
\]

No large-scale approximation occurs in (3).

## Local master generator

Let $K$ be the $L^p$ generator of $u\mapsto C_{e^u}$, with $1<p<2$. The radial tangent established in [the hierarchy note](twist-hierarchy.md) gives

\[
Kn_0=-v_0,
\qquad
v_j=\frac{n_{j+1}-(n_j\cdot n_{j+1})n_j}
{1+n_j\cdot n_{j+1}}.
\]

Differentiating (1), using $\partial_\eta R_\eta|_{\eta=1}=-B$, yields on local cylinders

\[
\boxed{T^{-1}KT=K+B,
\qquad Kn_j=jBn_j-v_j.}
\tag{4}
\]

The second identity follows by iterating the first, since $B$ commutes with $T$. All local derivatives exist in $L^p$, $p<2$; no $L^2$ generator-domain assertion is made. The factor $j$ refers to the fixed cut anchor. Thus this dilation flow is not translation covariant in the index coordinate.

## Strong coarse dilation

Put $Z_N(f)=\sqrt{3/N}\sum_j f(j/N)n_j^z$ and define the unitary profile dilation

\[
(\mathcal D_\eta f)(x)=\eta f(\eta^2x).
\]

For every Schwartz profile and compact $J\Subset(0,\infty)$,

\[
\boxed{\sup_{\eta\in J}
\|C_\eta Z_N(f)-Z_N(\mathcal D_\eta f)\|_2\longrightarrow0.}
\tag{5}
\]

To prove it, use [the coarse packet coupling](continuum-spin-chain-packet.md): $Z_N(f)$ is norm-close to the physical white-noise packet $W_{vN}(f^{\rm ref})$, where $v=4/3$. Brownian dilation acts on that packet exactly by $f^{\rm ref}\mapsto\mathcal D_\eta f^{\rm ref}$. The first replacement error is unchanged by $C_\eta$. The second is uniform because $\{\mathcal D_\eta f:\eta\in J\}$ is compact in the profile Sobolev norms controlling the sampled packet norm. A finite-net argument extends the known fixed-profile reconstruction to this compact family. Reflection commutes with $\mathcal D_\eta$.

The statement also holds uniformly for $f$ in a fixed compact Schwartz-profile family. It does not assert uniformity over profiles translated by an unbounded amount.

## A divergent derivative despite the group limit

Write $Q_j=(n_{j-1}+n_j)/(1+n_{j-1}\cdot n_j)$ and $R_j=Q_j-n_{j-1}-n_j$. Since $v_j=Q_{j+1}-n_j$, summation by parts in (4) gives the exact packet identity

\[
\boxed{KZ_N(f)=Z_N(f)
+\sqrt{\frac3N}\sum_j j\,[f(j/N)-f((j-1)/N)]Q_j^z.}
\tag{6}
\]

Its physical one-spin projection approaches the formal dilation derivative $Z_N(f+2x f')$. The residual is not negligible. For real $f\in C_c^\infty(\mathbb R)$,

\[
\boxed{
\frac{KZ_N(f)-Z_N(f+2x f')}{\sqrt{\log N}}
\Longrightarrow
\mathcal N\!\left(0,\int x^2 f'(x)^2\,dx\right).
}
\tag{7}
\]

This follows from the actual martingale residual in [the chiral Euler-source theorem](chiral-euler-source.md). Its proof applies to any smooth compact weight: the conditionally centered cutoff at $d\geq(N\log N)^{-1}$ has conditional covariance $\tfrac12\log N(I-n_{j-1}n_{j-1}^{\mathsf T})+O(\log\log N)$, and discarded bonds have total probability $O(1/\log N)$. In (6) the weight converges to $x f'(x)$. The same conditional-variance and Lindeberg argument gives (7), jointly independently of the limiting physical spin packets. Finite-difference coefficient errors vanish in $L^1$ after the displayed normalization, since $\mathbb E|R_j|<\infty$.

There is a moving-center version. If $a_N\to+\infty$ and $f_N(x)=f(x-a_N)$, stationarity of the residual bonds and the same weighted proof give

\[
\boxed{
\frac{KZ_N(f_N)-Z_N(f_N+2x f_N')}
{a_N\sqrt{\log N}}
\Longrightarrow\mathcal N(0,\|f'\|_2^2).
}
\tag{8}
\]

The center may be rounded to a lattice point; the resulting normalized coefficient error vanishes. After translating that center, the residual weight divided by $a_N$ tends to $f'$ on a fixed compact interval. Thus the proof does not require a restriction on the rate at which $a_N$ increases.

Equations (5) and (7) are compatible: strong convergence of the finite dilation action does not imply convergence of its derivative. Equation (8) quantifies the extra derivative cost precisely at the moving centers needed by the radial Euler problem.

## Exact moving-dilation criterion

Let $\tau_a f(x)=f(x-a)$ and $e_N(f,\eta)=\|C_\eta Z_N(f)-Z_N(\mathcal D_\eta f)\|_2$. The exact lattice shift is $T^m Z_N(f)=Z_N(\tau_{m/N}f)$. Equation (3) and the profile identity

\[
\mathcal D_\eta^{-1}\tau_a\mathcal D_\eta=\tau_{\eta^2a}
\]

therefore imply

\[
\boxed{
\begin{aligned}
\Big|&\|R_\eta^m Z_N(f)-Z_N(\tau_{(\eta^2-1)m/N}f)\|_2\\
&-\|C_\eta^{-1}Z_N(\tau_{m/N}\mathcal D_\eta f)
-Z_N(\tau_{\eta^2m/N}f)\|_2\Big|
\leq e_N(f,\eta).
\end{aligned}
}
\tag{9}
\]

The bound follows by applying $T^m$ to the first difference and replacing only its initial $C_\eta Z_N(f)$ by the coarse dilation. That replacement has the same error regardless of $m$.

Take $\eta_N=1+\epsilon_N$ and $m_N(T)=\lfloor NT/\epsilon_N\rfloor$. The error on the right of (9) vanishes uniformly in $T$ by (5). Consequently the required uniform radial Euler estimate is exactly equivalent to the moving-profile condition

\[
\boxed{
\sup_{|T|\leq T_0}
\left\|C_{\eta_N}^{-1}
Z_N(\tau_{m_N(T)/N}\mathcal D_{\eta_N}f)
-Z_N(\tau_{\eta_N^2m_N(T)/N}f)\right\|_2
\longrightarrow0.
}
\tag{10}
\]

The profiles in (10) have centers of order $\epsilon_N^{-1}$. They are not in the compact family covered by (5). Combined with [the radial-step approximation](radial-step-discretization.md), condition (10) on any sequence with $\sqrt N\epsilon_N\log(e/\epsilon_N)\to0$ would prove continuous chiral Euler translation at speed two.

Ordinary physical spatial stationarity does not supply this missing uniformity. A physical noise translation changes the spatial cut of the carrier field, whereas $T^m$ changes its transformation index at the same cut. Identifying those operations at the growing displacement in (10) is the discrete Euler assertion itself. Likewise, replacing $C_\eta^{-1}TC_\eta$ by an exact fractional lattice shift would assume what (9) is intended to test.

The exact dilation flow, its coarse compact-profile limit, and the fluctuation law above provide an alternative formulation of the remaining diagonal estimate. They do not yet establish (10), justify exchanging the radial and Euler limits, or determine the stationary KPZ profile.
