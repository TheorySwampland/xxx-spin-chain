# A spatial frame corrector and the physical temporal limit

Date: 2026-11-01. Status: analytic ordered-frame estimate and physical spectral consequence, not independently reviewed. No numerical computation was performed.

The temporal Wilson line can be controlled more sharply than by the time integral of its absolute velocity. An exact spatial Lax corrector retains all matrix ordering and gives a frame displacement of order $\sqrt{T}(\log T)^{1/4}/|\lambda|+T/\lambda^2$ in every $L^p$, $1<p<2$. This opens a label-localization window compatible with the positive averaged response in [the flat-frame construction](flat-frame-response.md).

As a consequence, the actual physical Ishimori and chiral groups have the same invariant subspace and converge weakly at long times to their common invariant projection:

\[
\boxed{
P_{\ker A}=P_{\ker B}=P_{\ker A\cap\ker B},
\qquad
G_A(t),G_B(t)\rightharpoonup P_{\ker A\cap\ker B}
\quad(|t|\to\infty).
}
\tag{1}
\]

The statement is on the full physical $L^2$ space of the selected iid spin chain. It does not prove that the common invariant projection contains only constants, give a decay rate, or identify a hydrodynamic profile. In particular it does not convert the signed cubic source kernel into a positive KPZ-scale spectral estimate.

## Ordered spatial corrector for the Wilson line

Use the unit-clock fields and flat connections of the preceding note. At bond $j$ put

\[
Q_j=\frac{n_{j-1}+n_j}{1+n_{j-1}\cdot n_j},
\qquad G_j=\frac{n_{j-1}\times n_j}{1+n_{j-1}\cdot n_j},
\]

\[
C_{A,j}(\lambda)=\frac{i(Q_j-\lambda G_j)\cdot\sigma}{1+\lambda^2},
\qquad
C_{B,j}(\lambda)=\frac{i(\lambda Q_j+G_j)\cdot\sigma}{1+\lambda^2}.
\tag{2}
\]

Let $V_{B,\lambda}(T)$ be the actual ordered frame solution $\dot V=C_{B,0}(\lambda;n(T))V$, $V(0)=I$, under the selected $B$ spin flow. The $A$ frame is defined similarly. No replacement of this solution by an exponential of an ordinary current integral is made.

For $|\lambda|\geq1$, set $c=1+\lambda^2$, $r=|\lambda|/\sqrt c$, and choose the harmless spinor scalar phase so that the spatial factor is close to the identity:

\[
\widetilde C_\lambda(n)
=\frac{|\lambda|I-i\operatorname{sgn}(\lambda)n\cdot\sigma}{\sqrt c},
\qquad
U_j=\widetilde C_\lambda(n_{j-1})\cdots\widetilde C_\lambda(n_0),
\quad U_0=I.
\tag{3}
\]

Changing that scalar phase affects neither spatial nor temporal zero curvature. Define the bounded matrix corrector

\[
F_N=\frac1N\sum_{j=1}^N U_j^\dagger.
\tag{4}
\]

Independence and rotational symmetry give $\mathbb E U_j=r^jI$. Thus, using any fixed equivalent norm on two-by-two matrices,

\[
\boxed{\|F_N-I\|_p\leq C\sqrt{N/c},\qquad1\leq p\leq2.}
\tag{5}
\]

For example the exact Hilbert–Schmidt second moment of $U_j-I$ is $4(1-r^j)\leq Cj/c$, and the triangle inequality proves (5). The corrector has operator norm at most one.

The spinor body-frame generator is $\mathcal D_B F=BF-C_{B,0}F$. The spatial Lax identity gives exactly

\[
\boxed{
\mathcal D_BF_N=-\frac1N\sum_{j=1}^N U_j^\dagger C_{B,j}.
}
\tag{6}
\]

This is where the non-Abelian ordering is retained: all products in (3) and (6) remain in their actual order.

## A matrix martingale estimate

Condition on the physical spins through site $j-1$. Then $U_j$ is known, while $n_j$ is fresh and uniform. Since

\[
\mathbb E[Q_j\mid n_{j-1}]=n_{j-1},
\qquad \mathbb E[G_j\mid n_{j-1}]=0,
\]

direct multiplication of the final factor in (3) gives

\[
\boxed{
\mathbb E[U_j^\dagger C_{B,j}\mid n_0,\ldots,n_{j-1}]
=r^2U_j^\dagger-rU_{j-1}^\dagger.
}
\tag{7}
\]

The analogous $A$ conditional mean is

\[
\operatorname{sgn}(\lambda)
\left[\frac{|\lambda|}{c}U_j^\dagger
-\frac1{\sqrt c}U_{j-1}^\dagger\right].
\tag{8}
\]

The centered remainder in either case is a matrix martingale difference. Its conditional weak second-moment tail is bounded by $C/(cR^2)$, uniformly in the preceding spins. Indeed

\[
\|C_{A,j}\|^2,\ \|C_{B,j}\|^2
\leq\frac{2}{c(1+n_{j-1}\cdot n_j)},
\]

and the denominator is uniform on $[0,2]$ conditional on the past. The bounded conditional mean does not change the tail order.

For every fixed $1<p<2$, truncating each centered remainder at $\sqrt{N/c}$ and subtracting its conditional mean gives

\[
\left\|\sum_{j=1}^N M_j\right\|_p
\leq C_p\sqrt{\frac{N\log(e+N)}c}.
\tag{9}
\]

To justify the estimate, the truncated martingale has conditional variance at most $C\log(e+N)/c$ per step, so its $L^p$ norm is bounded by its $L^2$ norm. The tail has $p$th moment at most $C_pc^{-p/2}N^{(p-2)/2}$ per step. The martingale difference inequality for $1<p<2$ bounds the tail sum's $p$th moment by a constant times the sum of these moments, yielding $C_p\sqrt{N/c}$. Apply this argument to the finitely many real matrix entries. It requires no independence of consecutive currents.

The conditional means telescope. In the $B$ case their sum is

\[
r(U_N^\dagger-I)+(r^2-r)\sum_{j=1}^N U_j^\dagger.
\]

Its norm divided by $N$ is at most $C[(cN)^{-1/2}+c^{-1}]$. Equations (6)–(9) therefore imply

\[
\boxed{
\|\mathcal D_BF_N\|_p
\leq C_p\left[
\sqrt{\frac{\log(e+N)}{cN}}+c^{-1}\right].
}
\tag{10}
\]

For $A$ the last term can be improved to $c^{-3/2}$; the weaker common bound in (10) suffices below.

## Frame displacement on long times

The matrix body propagator $F\mapsto V_{B,\lambda}(T)^\dagger F(n(T))$ is an isometry on every $L^p$. Apply its Duhamel identity to $F_N$, and compare $F_N$ with the identity using (5). For every positive integer $N$,

\[
\|V_{B,\lambda}(T)-I\|_p
\leq C_p\left[
\sqrt{N/c}+|T|\sqrt{\frac{\log(e+N)}{cN}}+|T|/c\right].
\tag{11}
\]

The same estimate holds for $V_{A,\lambda}$. Choose $N$ of order $|T|\sqrt{\log(e+|T|)}$ for $|T|\geq2$. This proves

\[
\boxed{
\|V_{A,\lambda}(T)-I\|_p+
\|V_{B,\lambda}(T)-I\|_p
\leq C_p\left[
\frac{\sqrt{|T|}[\log(e+|T|)]^{1/4}}{\sqrt{1+\lambda^2}}
+\frac{|T|}{1+\lambda^2}\right].
}
\tag{12}
\]

At bounded times the direct integrated-connection estimate gives $C_p|T|/\sqrt{1+\lambda^2}$. Unitarity always supplies a constant upper bound. These estimates are uniform in the actual selected time process. They incorporate all ordered-area effects through (6), rather than assuming those effects are small.

Since a unitary matrix difference is bounded, (12) also controls its $L^2$ norm by raising the right side to the power $p/2$. For any fixed finite-dimensional rotation representation the same statement holds, with a representation-dependent constant, because its matrix action is Lipschitz on the compact rotation group.

## Covariant source localization

First take a bounded smooth local covariant vector observable $F$: under a simultaneous spin rotation $R$, $F(Rn)=RF(n)$. Let $T_\vartheta F=F\circ D_\vartheta$ and $\lambda=\cot(\vartheta/2)$. The flat covariant pair obeys the exact intertwining

\[
\boxed{
\begin{aligned}
\mathscr U_{A,\lambda}(t)
&=T_\vartheta G_A(t\cos\vartheta)G_B(t\sin\vartheta)T_{-\vartheta},\\
\mathscr U_{B,\lambda}(t)
&=T_\vartheta G_A(-t\sin\vartheta)G_B(t\cos\vartheta)T_{-\vartheta}.
\end{aligned}}
\tag{13}
\]

The first identity is the actual temporal-frame twist identity; the second follows from the companion time Lax equation and the selected commuting hierarchy. Both retain the frame acting on the vector observable. Equivalently they follow by differentiating the normalized Darboux lift along the two centered curves. The source $F_\vartheta=T_\vartheta F$ satisfies

\[
\|F_\vartheta-F\|_2\leq C_F|\vartheta|
\tag{14}
\]

near zero, because the twist of each of its finitely many input spins is a finite rotation product. Its supremum norm is independent of the angle.

Let $H_A,H_B$ be the commuting physical self-adjoint generators and let $\mu_F$ be their joint scalar spectral measure for the vector source, with the vector components summed. Its first radial moment is finite:

\[
M_F:=\int\sqrt{\omega_A^2+\omega_B^2}\,d\mu_F<\infty.
\tag{15}
\]

Indeed $AF,BF\in L^p$ for every $p<2$, while $F$ is bounded. Hence either physical time increment has squared $L^2$ norm $O(|t|^p)$ near zero, for one fixed $p>1$. Exponential time integration gives a frequency tail $O(|\omega|^{-p})$, so both first absolute frequency moments are finite; their sum bounds (15). This only uses fractional generator domains, consistently with the prior cusp theorem.

Put

\[
X_z=z(z-B)^{-1}F,
\quad
X_{z,\vartheta}=z(z-\mathsf B_\lambda)^{-1}F_\vartheta,
\quad
Y_{z,\vartheta}=\mathsf A_\lambda X_{z,\vartheta}.
\tag{16}
\]

The exact positive angular estimate is

\[
\boxed{
\int_0^{2\pi}\|Y_{z,\vartheta}\|_2^2\,\frac{d\vartheta}{2\pi}
=z\int[\sqrt{z^2+r^2}-z],\mu_F^{\rm rad}(dr)
\leq zM_F.
}
\tag{17}
\]

This follows from (13) and angular integration in the physical joint spectral theorem, or from the radial extended source in [the flat-frame response](flat-frame-response.md). In particular the covariant derivative in (16) is an $L^2$ vector for almost every label, although the unfiltered derivative need not be one.

For $|\vartheta|\leq\epsilon$, the actual frame estimate (12), the Abel integral and (14) give

\[
\boxed{
\sup_{|\vartheta|\leq\epsilon}
\|X_{z,\vartheta}-X_z\|_2
\leq C_F\epsilon+
C_{p,F}\left[
\epsilon z^{-1/2}\log(e+z^{-1})^{1/4}
+\epsilon^2/z\right]^{p/2},
}
\tag{18}
\]

for small $z,\epsilon$. The estimate uses the boundedness of the source and the unitary frame. A probability weight supported on that angle window, bounded by $C/\epsilon$, turns (17) into a localized energy bound $CzM_F/\epsilon$.

Unlike the raw absolute-velocity estimate, (18) is compatible with that localization: take

\[
\boxed{\epsilon=z^\alpha,\qquad\frac12<\alpha<1.}
\tag{19}
\]

Both the frame error in (18) and $z/\epsilon$ then vanish.

## Equality of the physical invariant projections

Fix an ordinary $A$ time $h$. For almost every angle, the covariant generator estimate gives

\[
\|[\mathscr U_{A,\lambda}(h)-I]X_{z,\vartheta}\|_2
\leq |h|\,\|Y_{z,\vartheta}\|_2.
\]

The vectors $X_{z,\vartheta}$ have a common supremum bound $\|F\|_\infty$. Replacing their covariant propagation by the ordinary $G_A(h)$ costs at most that bound times the fixed-time frame displacement, which vanishes uniformly as $\epsilon\to0$. Replacing $X_{z,\vartheta}$ by $X_z$ costs twice (18). Averaging the remaining term on the window and applying (17) proves

\[
\|[G_A(h)-I]X_z\|_2\longrightarrow0
\qquad(z\downarrow0)
\tag{20}
\]

with (19). The physical Abel mean $X_z$ converges strongly to $P_{\ker B}F$. Hence $P_{\ker B}F\in\ker A$. Reversing the two time directions in the same argument gives $P_{\ker A}F\in\ker B$. Since the projections commute,

\[
\boxed{
P_{\ker A}F=P_{\ker B}F=P_{\ker A\cap\ker B}F.
}
\tag{21}
\]

This is an actual physical-source conclusion; it is not only a statement about the label-averaged frame extension.

## Long-time covariance of the physical vector source

The same corrector makes a shrinking angular average useful at long time. Define

\[
C_F(t,s)=\langle F,G_A(t)G_B(s)F\rangle.
\]

Equations (12)–(14) imply

\[
\sup_{|\vartheta|\leq\epsilon}
|C_F(t\cos\vartheta,t\sin\vartheta)-C_F(t,0)|
\longrightarrow0
\tag{22}
\]

when $t\to+\infty$ and $\epsilon=t^{-\alpha}$ with $1/2<\alpha<1$. Here the static source replacement costs $O_F(\epsilon)$, and the frame costs a power of $\epsilon\sqrt t\log(t)^{1/4}+t\epsilon^2$, both vanishing.

Choose a smooth probability weight $w$ supported in $[-1,1]$. For each fixed joint frequency, the weighted angular factor is

\[
\int w(u)
e^{it[\omega_A\cos(\epsilon u)+\omega_B\sin(\epsilon u)]}\,du.
\]

If $\omega_B\ne0$, it tends to zero: $t\epsilon\to\infty$ makes its leading Fourier transform vanish, while $t\epsilon^2\to0$ removes the phase error for each fixed frequency. On the axis $\omega_B=0$, equation (21) says that $\mu_F$ has no mass except at the joint origin. At that origin the angular factor is one. Dominated convergence in the finite positive joint measure, combined with (22), therefore gives

\[
\boxed{
\lim_{|t|\to\infty}\langle F,G_A(t)F\rangle
=\lim_{|t|\to\infty}\langle F,G_B(t)F\rangle
=\|P_{\ker A\cap\ker B}F\|_2^2.
}
\tag{23}
\]

The negative-time statement follows by conjugation, and the $B$ statement follows by interchanging the axes. Polarization gives cross correlations. This argument uses the exact frame estimate to remove the label trace; it does not declare the physical joint spectral measure radial.

## Extension to the full physical Hilbert space

The vector proof extends to every fixed finite global-spin rank. Replace the frame action by the corresponding finite-dimensional unitary rotation representation. Its displacement is bounded by a representation-dependent constant times the fundamental frame displacement. The Haar/Schur identification of a covariant tensor with its scalar body-frame component supplies the same angular estimate, and bounded smooth local tensor observables have the same fractional generator-domain property.

Finite-rank local polynomials are dense in the physical $L^2$ space: approximate first by finitely many spins, then by coordinate polynomials on their compact sphere product, and decompose each polynomial into its finitely many global rotation irreducibles. The time groups preserve these irreducible sectors. Equations (21) and (23), followed by norm approximation and the unitary bounds, therefore prove the full-space statement (1).

In particular neither time generator has a nonzero eigenvalue. The theorem does not imply absolute continuity of the remaining temporal spectrum: a singular continuous measure may also have a Fourier transform tending to zero. The exact absolute-continuity result in the rotation-invariant sector remains stronger in that respect.

## Qualitative suppression of the actual cross-flow current

There is a direct consequence for the ordinary, unframed point current $G_0$. The two invariant sigma-algebras coincide modulo null sets: their conditional-expectation projections agree on all bounded indicators by (1). Consequently their invariant conditional expectations also agree on every $L^p$, $1<p<\infty$.

The [actual Ishimori integrated-current bound](regularized-current-resolvent.md) gives

\[
\left\|\frac1T\int_0^T G_A(t)G_0\,dt\right\|_2
\leq C T^{-1/2}\log(e+T)^{1/4}\longrightarrow0.
\]

The current belongs to $L^p$ for every $p<2$. Thus its $A$-invariant conditional expectation vanishes, and so does its $B$-invariant conditional expectation. The mean ergodic theorem in the reflexive space $L^p$ now gives

\[
\boxed{
\left\|z(z-B)^{-1}G_0\right\|_p\longrightarrow0,
\qquad
\left\|\frac1T\int_0^TG_B(t)G_0\,dt\right\|_p\longrightarrow0,
\quad1<p<2.
}
\tag{24}
\]

This controls the actual $B$-filtered physical current, not the Wilson-line-dressed current of the flat-frame note. It provides neither a rate nor an $L^2$ bound for that filtered current. In particular it does not supply the positive Hilbert-space response required by the current-gauge criterion. The remaining issue is an integrability and quantitative spectral estimate, rather than a surviving invariant current component.

## Scope for the KPZ and current questions

For a physical spin component, (23) determines the existence of a long-time local covariance limit, but leaves its common invariant mass unidentified. It is not a rate, a small-momentum uniform estimate, or convergence to the Prähofer–Spohn profile. The shrinking angular window in the proof depends on the time scale and supplies no quantitative Fourier decay for the joint spectral measure away from the axes.

The improved frame control repairs the localization conflict stated at the end of the flat-frame note for bounded sources and gives the qualitative physical-current statement (24). It does not transfer the $O(z)$ dressed-current norm to the ordinary filtered singular current. That transfer still involves the explicit connection remainder in its current gauge, rather than only a bounded source or a fixed-time covariance. Positive $L^2$ control and a useful rate remain separate dynamical estimates.
