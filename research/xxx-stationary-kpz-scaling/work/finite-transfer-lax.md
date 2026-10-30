# A finite-chain transfer limit for the stochastic Lax trace

Date: 2026-10-29. Status: finite-replica and tracial replacement proof of analytic eigenvalue-law convergence, followed by an explicitly conditional Baxter asymptotic; not independently reviewed outside this exploration. No numerical computation was performed.

The stochastic \(\mathrm{SL}(2,\mathbb C)\) cocycle is the weak-coupling limit of the fundamental quantum monodromy. Its auxiliary trace is the limit of a genuine commuting normal family of finite-chain transfer eigenvalues, sampled with tracial multiplicity. The convergence holds in the compact-open topology of holomorphic functions, so periodic-transfer zero divisors also converge locally in law.

This constructs a finite-chain spectral bridge. It does not identify periodic trace zeros with randomized-boundary zeros or with Bethe roots. A centered Baxter relation specifies a possible local WKB connection to the eigenvalues of the limiting monodromy, but the required WKB convergence is not established here.

## Centered fundamental transfer matrix

Let \(\sigma_a\) act in a two-dimensional auxiliary space and \(\sigma_x\) on physical site \(x\). Define

\[
A_x=\boldsymbol\sigma_a\cdot\boldsymbol\sigma_x,
\qquad
L_x(\mu)=i\mu I+\frac12A_x,
\]

\[
t_N(\mu)=\operatorname{Tr}_a
L_N(\mu)\cdots L_1(\mu).
\tag{1}
\]

The auxiliary trace is unnormalized. This is a centered and scalar-rescaled fundamental rational XXX transfer matrix. In the unitary-gate convention used elsewhere in the unit, its rapidity is shifted by \(\lambda=\mu+i/2\). Reversing the site order merely chooses the reflected periodic convention and does not change the tracial eigenvalue law.

The rational RLL identity gives

\[
[t_N(\mu),t_N(\nu)]=0
\qquad(\mu,\nu\in\mathbb C).
\tag{2}
\]

These operators are normal, not just mutually commuting. Since
\(L_x(\mu)^\dagger=L_x(-\bar\mu)\) and

\[
\sigma_a^yL_x(\mu)^{\mathsf T_a}\sigma_a^y=-L_x(-\mu),
\]

auxiliary transposition reverses the product and proves

\[
\boxed{t_N(\mu)^\dagger=(-1)^Nt_N(\bar\mu).}
\tag{3}
\]

Entries at different physical sites commute when carrying out that auxiliary transposition. Equations (2)–(3) therefore imply simultaneous unitary diagonalization of the entire polynomial family. Choosing one common eigenvector with its normalized tracial multiplicity defines a classical random polynomial eigenvalue function. No thermodynamic Bethe hypothesis is needed for this statement.

## Scaling and scalar normalization

Take \(N=N(\varepsilon)\) with \(N\varepsilon^2\to T>0\), set \(\mu=z/\varepsilon\), and put

\[
b_\varepsilon(z)=\exp\!\left[-\frac{3N\varepsilon^2}{8z^2}\right].
\]

The normalized monodromy and transfer trace are

\[
\boxed{
M_\varepsilon(z)
=b_\varepsilon(z)
\prod_{x=N}^{1}\left(I-\frac{i\varepsilon}{2z}A_x\right),
\qquad
\mathfrak t_\varepsilon(z)=\operatorname{Tr}_a M_\varepsilon(z).
}
\tag{4}
\]

Thus

\[
\mathfrak t_\varepsilon(z)
=b_\varepsilon(z)\frac{t_N(z/\varepsilon)}{(iz/\varepsilon)^N}.
\tag{5}
\]

The scalar factor is nonzero away from \(z=0\), so it does not change finite nonzero transfer zeros. It converts the zero-drift Itô Euler product into the Stratonovich cocycle normalization.

The claimed limit is the cocycle from [the stochastic spin Lax note](stochastic-spin-lax.md):

\[
dM_z=-\frac{i}{2z}\boldsymbol\sigma\cdot dW\ M_z
-\frac{3}{8z^2}M_z\,du,
\qquad M_z(0)=I.
\tag{6}
\]

In particular \(\det M_z=1\).

## Fixed mixed moment limit

Expand any fixed joint word in entries of \(M_\varepsilon(z_r)\) and their adjoints. Regroup its physical factors site by site; different sites commute, while the remaining auxiliary factors live in a finite tensor product of replicas.

At a fresh site, the physical trace has

\[
\tau_x\sigma_x^\alpha=0,
\qquad
\tau_x(\sigma_x^\alpha\sigma_x^\beta)=\delta_{\alpha\beta}.
\]

For a fixed number of replicas the local transfer consequently has the expansion

\[
I+\varepsilon^2
\sum_{r<s}c_rc_s\sum_\alpha S_r^\alpha S_s^\alpha
+O(\varepsilon^3),
\tag{7}
\]

where an unstarred replica has \(c_r=-i/(2z_r)\), and an adjoint-entry replica has the corresponding conjugate coefficient and auxiliary transpose convention. The error is uniform on compact spectral sets. The scalar normalizations in (4) add the deterministic terms \(3c_r^2/2\), exactly the Itô drift in (6).

Raising the finite-dimensional local transfer to \(N\), with \(N\varepsilon^2\to T\) and \(N\varepsilon^3\to0\), gives the moment semigroup of (6). Therefore every fixed joint \(*\)-moment of monodromy entries converges to its stochastic-cocycle counterpart. In particular the corresponding moments of transfer traces converge.

Moment convergence alone is not used to assert distributional convergence: matrix stochastic exponentials can have moment-indeterminacy issues. The next replacement argument supplies characteristic-function convergence directly for the commuting transfer eigenvalues.

## Tracial replacement and eigenvalue law

Fix finitely many spectral parameters and a real linear combination of the real and imaginary parts of their normalized transfer traces. Call the resulting self-adjoint physical operator \(X_\varepsilon\). At any one physical site it has the form

\[
X_\varepsilon=B+\varepsilon\sum_{\alpha=1}^3
\sigma_x^\alpha C_\alpha,
\tag{8}
\]

where \(B,C_\alpha\) are self-adjoint operators on the remaining sites and commute with the fresh site.

Replace the physical Pauli triple at that site by three independent real standard Gaussian variables. In the conditional Duhamel expansion of the tracial characteristic function \(\tau e^{iX_\varepsilon}\), the first two coefficients agree exactly: both triples are centered and have covariance \(I\). No commutation between \(B\) and the \(C_\alpha\) is required; their ordered factors appear identically on both sides.

The third-order remainder is bounded by

\[
C\varepsilon^3\sum_\alpha\|C_\alpha\|_3^3.
\tag{9}
\]

Tracial Hölder applies because every intervening exponential of the self-adjoint argument is unitary. For hybrid systems containing both quantum sites and replaced Gaussian sites, the coefficients in (8) have uniform fourth-moment bounds. To see this, insert the corresponding auxiliary Pauli matrices in the four-replica transfer calculation. At each remaining site the centered first-order term vanishes, and the finite-replica operator norm is at most \(1+C\varepsilon^2\); Gaussian moments through order four are finite. Over \(N\) sites the bound is \(C'e^{CN\varepsilon^2}\), uniformly in which sites have been replaced. The deterministic factors \(b_\varepsilon\) are bounded on each compact spectral set.

Summing (9) over the sites gives a total characteristic-function error

\[
O(N\varepsilon^3)\longrightarrow0.
\tag{10}
\]

The completely Gaussian product is a classical Euler–Maruyama product with the same Gaussian triple at every retained spectral parameter. Its scalar normalization gives precisely (6). Hence every real linear combination in (8) converges in characteristic law to the corresponding combination of \(\operatorname{Tr}M_z\).

Because the quantum transfer traces form a commuting normal family, these are characteristic functions of their actual common eigenvalue law. We have proved

\[
\boxed{
(\mathfrak t_\varepsilon(z_1),\ldots,\mathfrak t_\varepsilon(z_m))
\ \Longrightarrow\
(\operatorname{Tr}M_{z_1},\ldots,\operatorname{Tr}M_{z_m}).
}
\tag{11}
\]

This is a classical distributional statement about tracially sampled finite-chain eigenvalues, not a replacement of noncommuting monodromy entries by random numbers at finite \(N\).

## Holomorphic law and zero divisor

An exact second moment provides analytic tightness. For two spectral parameters,

\[
\boxed{
\begin{aligned}
\tau_N\!\left(\mathfrak t_\varepsilon(w)^*
\mathfrak t_\varepsilon(z)\right)
={}&b_\varepsilon(z)\overline{b_\varepsilon(w)}\\
&\times\left[
\left(1+\frac{3\varepsilon^2}{4z\bar w}\right)^N
+3\left(1-\frac{\varepsilon^2}{4z\bar w}\right)^N
\right].
\end{aligned}
}
\tag{12}
\]

The two terms are the singlet and triplet eigenvalues of the two-replica auxiliary channel. At \(N=0\) they sum to \(4\), as required by the unnormalized auxiliary trace.

Equation (12) gives uniform second-moment bounds on every compact subset away from zero. Sample the common quantum eigenvalue function using the simultaneous eigenbasis. The scalar submean inequality on a slightly larger compact set bounds its expected squared supremum. Montel compactness therefore makes these analytic laws tight. The finite-dimensional convergence (11) identifies every subsequential limit.

Thus

\[
\boxed{
\mathfrak t_\varepsilon
\ \Longrightarrow\ \operatorname{Tr}M_z
\quad\text{in the compact-open holomorphic topology on }
\mathbb C\setminus\{0\}.
}
\tag{13}
\]

Equivalently, these are entire-function laws in \(w=1/z\). Their value at \(w=0\) is always \(2\), so the limiting function is not identically zero. Continuity of the local zero divisor under locally uniform holomorphic convergence then gives local convergence in law of periodic-transfer zeros, with multiplicity.

Both finite and limiting trace functions have the reality property

\[
\mathfrak t_\varepsilon(\bar z)
=\overline{\mathfrak t_\varepsilon(z)},
\qquad
\operatorname{Tr}M_{\bar z}
=\overline{\operatorname{Tr}M_z}
\]

at the level of common eigenvalue samples. For real nonzero \(z\), the limiting trace lies in \([-2,2]\), since \(M_z\in\mathrm{SU}(2)\).

## Three different spectral ensembles

The following objects must remain distinct.

* The periodic-transfer eigenvalue limit is \(\operatorname{Tr}M_z\), established by (13). Its zeros are limits of finite-chain transfer eigenvalue zeros under tracial sampling.
* The randomized-boundary amplitude is \(v^\dagger M_z u\), with fixed initial spinor and one isotropic independent terminal spinor. Its zero process has the exact intensity and long-cell covariance proved in the stochastic Lax note.
* Baxter's polynomial \(Q\) has Bethe rapidities as roots. Its zeros are neither of the preceding sets merely by definition or by the mean-intensity match.

No boundary-error estimate identifying the first two complete zero laws is proved here. In particular an \(O_{L^p}(1)\) logarithmic endpoint correction, even if available, would not by itself transfer all extensive higher cumulants.

## A centered Baxter relation

The exact fundamental Baxter relation, in the centered convention (1), can be written for a transfer eigenstate as

\[
\boxed{
\frac{t_N(\mu)}{i^N}Q_N(\mu)
=(\mu-i/2)^NQ_N(\mu+i)
+(\mu+i/2)^NQ_N(\mu-i).
}
\tag{14}
\]

This is the rational specialization of the transfer/Baxter relation; see [String-charge duality, equation (15)](https://arxiv.org/html/1512.04454v2). The sign of Bethe rapidities can be reversed together with the reflected transfer convention without changing the following symmetric relation.

Take even \(N\), and define the centered Baxter function

\[
q_\varepsilon(z)=z^{-N/2}Q_N(z/\varepsilon).
\tag{15}
\]

An irrelevant constant power of \(\varepsilon\) may be included. Substitution in (14) gives the exact identity

\[
\boxed{
\mathfrak t_\varepsilon(z)
=c_{+,\varepsilon}(z)
\frac{q_\varepsilon(z+i\varepsilon)}{q_\varepsilon(z)}
+c_{-,\varepsilon}(z)
\frac{q_\varepsilon(z-i\varepsilon)}{q_\varepsilon(z)},
}
\tag{16}
\]

\[
c_{\pm,\varepsilon}(z)
=\exp\!\left[-\frac{3N\varepsilon^2}{8z^2}\right]
\left(1\mp\frac{i\varepsilon}{2z}\right)^N
\left(1\pm\frac{i\varepsilon}{z}\right)^{N/2}.
\tag{17}
\]

The terms of order \(N\varepsilon\) cancel, and the terms of order \(N\varepsilon^2\) cancel the scalar normalization exactly. Therefore

\[
c_{\pm,\varepsilon}(z)=1+O_K(\varepsilon)
\tag{18}
\]

uniformly on a compact spectral set separated from zero, when \(N\varepsilon^2\) is bounded. The exponent \(3/8\) in the stochastic Lax normalization is thus also selected by the centered Baxter equation.

For a highest-weight eigenstate, the degree of \(Q_N\) is \(N/2-S\), with total spin \(S\). The tracial critical-cell law has \(S=O(\sqrt N)\), so subtracting \((N/2)\log z\) leaves a plausible action of order \(\varepsilon^{-1}\). This observation does not prove a WKB limit.

More precisely, suppose on a zero-free simply connected spectral patch that

\[
p_\varepsilon(z)=i\varepsilon\partial_z\log q_\varepsilon(z)
\longrightarrow p(z)
\tag{19}
\]

locally uniformly. Analyticity then controls the shifted Taylor remainders, and (16) implies

\[
\boxed{\operatorname{Tr}M_z=2\cosh p(z).}
\tag{20}
\]

This is an implication under (19), not a proof of (19). The limiting cocycle already has the algebraic spectral curve

\[
\Lambda+\Lambda^{-1}=\operatorname{Tr}M_z,
\]

so a local \(p\) in (20) would be a logarithm of one of its eigenvalues. Its branch points occur at \((\operatorname{Tr}M_z)^2=4\), whereas trace zeros satisfy \(\operatorname{Tr}M_z=0\). Neither condition is the statement that \(Q_N\) has a root at that point.

## Scope

Equation (13) is a finite-chain, tracially sampled spectral invariant limit and supplies a stronger bridge than a coincidence of mean intensities. It retains the commuting transfer algebra and its complex analytic structure.

Uniform control of the centered Baxter logarithmic derivative, matching of fused auxiliary charges on the simultaneous giant scale, and comparison of periodic and randomized boundary data remain separate steps. No relation to physical Hamiltonian time or to the stationary KPZ profile follows from the transfer central limit theorem alone.
