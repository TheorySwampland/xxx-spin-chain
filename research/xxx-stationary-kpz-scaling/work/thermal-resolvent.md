# Thermal resolvent and an operator-weight hierarchy

Date: 2026-10-29. Status: analytical derivation, not independently reviewed. This note develops a direct microscopic representation of the averaged resolvent in [the equivalent criterion](resolvent-criterion.md). No numerical calculation is used. The thermodynamic limit is taken before the hydrodynamic limit throughout.

## Result

Infinite temperature simplifies the static quantum transfer matrix to rank one, but it does not remove the dynamical auxiliary problem. A different consequence of the tracial state is more useful here: the density resolvent is a positive spectral sum and a one-triplet Green function of an explicitly defined doubled spin chain.

The doubled generator changes the number of rung triplets, equivalently the number of nonidentity Pauli factors, only by one. This gives an exact block continued fraction. Its even truncations increase from below and its odd truncations decrease from above. A locality argument gives an explicit cutoff error for averaged resolvents. On the requested scale, a cutoff of order \(\varepsilon^{-3/2}\log(1/\delta)\) suffices for fixed accuracy \(\delta\), rather than any fixed number of auxiliary excitations.

Two controlled parameters emerge:

* A Lorentzian frequency cutoff \(|\omega|\leq\Lambda\varepsilon^{3/2}z\), with scaled-resolvent error at most \(\|\psi\|_1/[z(1+\Lambda^2)]\).
* An operator-weight cutoff with a derived locality error, stated below.

Neither result evaluates the KPZ limit. They give a positive, systematically controlled microscopic representation on which an integrable resummation could act.

## What the thermal form-factor representation supplies

[Göhmann–Karbach–Klümper–Kozlowski–Suzuki, equations (33) and (36)](https://arxiv.org/html/1708.04062v3) represents dynamical correlations by a sum over quantum-transfer-matrix eigenstates. The expression with the regularization and Trotter limits outside the full sum is the safe starting point. The individual-term limiting expression (36) is explicitly formal. Its amplitudes and temporal phases involve inverse eigenvalue ratios and logarithmic derivatives, so a vanishing eigenvalue cannot simply be dropped before those operations.

[Göhmann–Kozlowski–Minin, equation (33)](https://arxiv.org/html/2307.13789v2) extends the construction to arbitrary local operators. It does not provide an absolute long-time summability estimate at the isotropic infinite-temperature point. Its explicit multiple-integral evaluation concerns the massive antiferromagnetic zero-temperature regime. The generic rational \(R\)-matrix formulation applies to XXX, but those particular asymptotic weights cannot be imported unchanged.

Laplace integration of the complete bounded microscopic correlation is legitimate. Laplace integration term by term in a nonpositive QTM expansion requires a separate uniform summability estimate; boundedness of the full correlation does not provide it.

## Static rank one is a singular simplification

At zero inverse temperature, zero field, and zero time, the alternating static QTM on \(2N\) auxiliary sites is

\[
T_N^{\mathrm{stat}}(0)=|R_N\rangle\langle L_N|,
\qquad \langle L_N|R_N\rangle=2.
\]

Here \(L_N\) and \(R_N\) are the two alternating products of unnormalized Bell pairs, pairing respectively \((1,2),(3,4),\ldots\) and \((2,3),(4,5),\ldots,(2N,1)\). Direct contraction gives the rank-one formula. Its nonzero eigenvalue is two, but

\[
\|L_N\|^2=\|R_N\|^2=2^N,\qquad
\left\|\frac{|R_N\rangle\langle L_N|}{2}\right\|=2^{N-1}.
\]

The same vectors and norms appear in [Göhmann et al., Lemma 2.1, equations (2.15)–(2.16)](https://arxiv.org/html/1811.12020v2). Thus a spectral gap alone does not give uniform ordinary operator-norm perturbation theory in the Trotter number: the spectral projector is exponentially ill-conditioned. This does not exclude the structured high-temperature estimates developed in that paper.

For dynamics, the inhomogeneities \(\pm it/(\kappa N)\) survive at zero inverse temperature; see equation (24b) of the 2023 paper. Therefore its dynamical QTM cannot be replaced by the static rank-one matrix. Coincident inhomogeneities also make inverse-problem formulae singular, as discussed after equation (22) of the 2017 paper. The static collapse is a reason to resum singular combinations before taking the limit, not an established finite-excitation truncation.

## Positive Hamiltonian form-factor sum

The alternative representation keeps positivity. On a periodic chain, for an allowed momentum \(k\), set

\[
A_k=\frac1{\sqrt L}\sum_xe^{-ikx}q_x,
\qquad q_x=2S_x^z,\qquad
\tau_L(A_k^\dagger A_k)=1.
\]

In an energy eigenbasis,

\[
\nu_{L,k}(d\omega)
=2^{-L}\sum_{r,s}|\langle r|A_k|s\rangle|^2
\delta_{E_r-E_s}(d\omega)
\]

is a probability measure. Reflection or the operator-parity argument below makes it symmetric in this model. Consequently

\[
\boxed{
R_L(k,z)=2^{-L}\sum_{r,s}|\langle r|A_k|s\rangle|^2
\frac{z}{z^2+(E_r-E_s)^2}.
}
\]

At fixed \(z>0\), the thermodynamic limit exists by the correlation representation and \(|F(k,t)|\leq1\), giving the spectral formula in [the correlation note](exact-structure.md). Unlike the QTM state sum, every displayed spectral term is nonnegative.

Let \(\zeta=\varepsilon^{3/2}z\). Retain only \(|\omega|\leq\Lambda\zeta\). Since

\[
\varepsilon^{3/2}\frac{\zeta}{\zeta^2+\omega^2}
=\frac1z\frac{1}{1+(\omega/\zeta)^2},
\]

the omitted part obeys the exact uniform bound

\[
0\leq\varepsilon^{3/2}R(\varepsilon p,\zeta)
-\varepsilon^{3/2}R^{[\Lambda]}(\varepsilon p,\zeta)
\leq\frac1{z(1+\Lambda^2)}.
\]

After integration against a complex momentum test \(\psi\), the error is at most

\[
\boxed{\frac{\|\psi\|_1}{z(1+\Lambda^2)}.}
\]

This is a controlled truncation in physical energy difference. It says that the target can be identified from an increasingly narrow near-degenerate spectral window. It does not make the number of contributing thermal states small.

In particular, low particle number above the ferromagnetic vacuum is not a useful high-temperature parameter. If both Hamiltonian states are restricted to at most a fixed \(r\) down spins, their subspace has dimension \(d_{L,r}=\sum_{j=0}^r\binom Lj\). The total retained spectral weight is bounded by \(2^{-L}\|A_k\|^2d_{L,r}\leq Ld_{L,r}/2^L\), which tends to zero. The QTM excitation label is different from this physical magnon count, so this estimate is not a bound on its state sum.

## Doubled-chain representation

Vectorize tracial operators with the product Bell state

\[
|\Omega\rangle=\bigotimes_x\frac{|\uparrow\uparrow\rangle_x+
|\downarrow\downarrow\rangle_x}{\sqrt2},\qquad
|A\rangle=(A\otimes I)|\Omega\rangle.
\]

Then \(\langle A|B\rangle=\tau(A^\dagger B)\), and the Liouvillian is represented by \(H\otimes I-I\otimes H^{\mathsf T}\). Apply the on-site spin-flip unitary to the lower copy. The reference becomes a product of rung singlets, and the generator becomes the interaction

\[
\mathbb L=\sum_x\big(\mathbf S_{x,\mathrm u}\cdot\mathbf S_{x+1,\mathrm u}
-\mathbf S_{x,\mathrm d}\cdot\mathbf S_{x+1,\mathrm d}\big).
\]

This is an interaction defining the GNS generator; no bounded infinite Hamiltonian sum is asserted. Each bond difference annihilates the singlet product. Define rung operators

\[
\mathbf T_x=\mathbf S_{x,\mathrm u}+\mathbf S_{x,\mathrm d},\qquad
\mathbf D_x=\mathbf S_{x,\mathrm u}-\mathbf S_{x,\mathrm d}.
\]

Then

\[
\boxed{\mathbb L=\frac12\sum_x
\big(\mathbf T_x\cdot\mathbf D_{x+1}
+\mathbf D_x\cdot\mathbf T_{x+1}\big).}
\]

The operator \(\mathbf T\) annihilates a rung singlet and acts within its triplet subspace. The operator \(\mathbf D\) exchanges the singlet and triplet subspaces. Hence every nonzero term changes the triplet number by exactly one. The vector of \(q_x\) is a normalized single-rung triplet. The density resolvent is therefore a one-triplet Green function in this branching hierarchy, even though the two leg interactions are separately of XXX form.

## Pauli-weight block fraction

The same structure is transparent without doubling. Let \(\mathcal H_n\) be the span of Pauli words with exactly \(n\) nonidentity sites, and let \(P_n\) denote its orthogonal projection in \(L^2(\tau)\). For spin halves,

\[
P_m\mathcal LP_n=0\qquad\text{unless }m=n\pm1,
\qquad \mathcal L=[H,\cdot].
\]

Indeed, a bond commutator meeting one nonidentity Pauli factor creates a second one. If it meets two, the identity

\[
[a\otimes b,c\otimes d]
=\frac12\big([a,c]\otimes\{b,d\}+\{a,c\}\otimes[b,d]\big)
\]

and \(\{\sigma^a,\sigma^b\}=2\delta_{ab}I\) show that it removes one, or vanishes. There is no diagonal weight block. The vacuum \(\mathcal H_0\) is decoupled.

Write \(B_n=P_{n+1}\mathcal LP_n\). A word of weight \(n\) touches at most \(2n\) bonds, each with three commutator contributions of magnitude at most \(1/2\). A row-sum and column-sum bound therefore gives

\[
\|B_n\|\leq3(n+1).
\]

The parity operator \(\Gamma|_{\mathcal H_n}=(-1)^n\) anticommutes with \(\mathcal L\). For positive real \(z\), diagonal blocks of \((z-i\mathcal L)^{-1}\) are thus positive self-adjoint operators, equal to the corresponding blocks of \(z(z^2+\mathcal L^2)^{-1}\).

Cut the hierarchy at weight \(n=N\), with \(N\) here unrelated to the QTM Trotter number. Let \(\mathcal L^{[N]}=P_{\leq N}\mathcal LP_{\leq N}\). Define tail blocks recursively by

\[
\mathcal R_N^{[N]}(z)=z^{-1}I_{\mathcal H_N},\qquad
\boxed{\mathcal R_n^{[N]}(z)=
\big[zI_{\mathcal H_n}+B_n^\dagger\mathcal R_{n+1}^{[N]}(z)B_n\big]^{-1}.}
\]

The initial block is \(P_1(z-i\mathcal L^{[N]})^{-1}P_1\). This is an exact block continued fraction, not a scalar memory closure.

The inverse map reverses the order of positive operators. Since every tail block is bounded above by \(z^{-1}I\), repeated Schur complementation gives

\[
\mathcal R_1^{[2]}\leq\mathcal R_1^{[4]}\leq\cdots
\leq\mathcal R_1\leq\cdots
\leq\mathcal R_1^{[5]}\leq\mathcal R_1^{[3]}\leq\mathcal R_1^{[1]}.
\]

These are quadratic-form inequalities on the one-spin subspace. They follow first on a finite ring and pass to the infinite-volume wave-packet resolvents. The locality estimate below proves that both sequences converge to the same full block at every fixed \(z>0\).

The first two momentum multipliers are explicit:

\[
R^{[1]}(k,z)=\frac1z,\qquad
R^{[2]}(k,z)=\frac{z}{z^2+1-\cos k}.
\]

The second uses \(B_1^\dagger B_1=1-\cos k\) in the fixed spin component, the exact frequency sum rule already derived. At zero momentum, restricting the current channel to weights two and three produces the same two-spin variational form optimized in [the transport bound](transport-bound.md). The bilocal lower bound is thus the first nontrivial sector of this larger hierarchy, rather than an unrelated approximation.

## Locality controls the cutoff error

Here a cutoff is made quantitative. Let \(A\) have \(\|A\|_{2,\tau}=1\) and support in an interval of \(\ell\) sites. Let \(n\geq\ell+2\), put \(P=P_{\leq n}\), and choose a centered interval of \(n\) sites containing the support of \(A\). Its buffer distance can be taken as

\[
d_n=\left\lfloor\frac{n-\ell}{2}\right\rfloor.
\]

For fixed Lieb–Robinson constants \(C,\mu,v>0\), conditional expectation onto that interval gives

\[
\|(1-P)U_tA\|_{2,\tau}
\leq C\ell\|A\|\,e^{-\mu(d_n-v|t|)}.
\]

The reason is that every operator on the interval has weight at most \(n\); the omitted weight projection is therefore bounded by the usual spatial approximation error. This step does not assume that an operator has a sharp light cone.

Since the generator changes weight only by one,

\[
\|P\mathcal L(1-P)\|=\|P_n\mathcal LP_{n+1}\|
\leq3(n+1).
\]

Let \(U_t^{[n]}=e^{it\mathcal L^{[n]}}\). Duhamel's formula applied to \(PU_tA\) yields

\[
\begin{aligned}
\|U_tA-U_t^{[n]}A\|_2
&\leq\|(1-P)U_tA\|_2
+\int_0^{|t|}\|P\mathcal L(1-P)U_sA\|_2\,ds\\
&\leq C\ell\|A\|
\left(1+\frac{3(n+1)}{\mu v}\right)
e^{-\mu(d_n-v|t|)}.
\end{aligned}
\]

For later times use the trivial bound two. Define

\[
R_A(\zeta)=\langle A,(\zeta-i\mathcal L)^{-1}A\rangle,
\qquad
R_A^{[n]}(\zeta)=\langle A,(\zeta-i\mathcal L^{[n]})^{-1}A\rangle.
\]

Split the Laplace integral at \(T_n=d_n/(2v)\). For every \(\zeta>0\),

\[
\boxed{
\zeta|R_A(\zeta)-R_A^{[n]}(\zeta)|
\leq C\ell\|A\|
\left(1+\frac{3(n+1)}{\mu v}\right)e^{-\mu d_n/2}
+2e^{-\zeta d_n/(2v)}.
}
\]

In particular the truncation converges for fixed \(\zeta\). For hydrodynamic frequencies \(\zeta=\varepsilon^{3/2}z\), the error in \(\varepsilon^{3/2}R_A\) is the right side divided by \(z\). The second exponential makes explicit why a fixed weight cutoff is not a uniformly controlled approximation as the frequency tends to zero.

## Applying the bound to momentum averages

The previous estimate concerns local vectors, while the target is spatially averaged. The bridge is an exact class of positive wave-packet tests. Take \(g\in C_c^\infty(\mathbb R)\) with \(\|g\|_2=1\), and define

\[
A_\varepsilon[g]=\sqrt\varepsilon\sum_xg(\varepsilon x)q_x.
\]

Its tracial norm tends to one; normalize it exactly if desired. Its support has length \(\ell_\varepsilon=O(\varepsilon^{-1})\), and its operator norm is at most \(\sqrt{\ell_\varepsilon}\) after normalization. Fourier transformation gives

\[
\langle A_\varepsilon[g],U_tA_\varepsilon[g]\rangle
=\frac1{2\pi}\int_{-\pi}^{\pi}
\left|\sqrt\varepsilon\sum_xg(\varepsilon x)e^{-ikx}\right|^2
F(k,t)\,dk.
\]

Poisson summation and the rapid decay of \(\widehat g\) turn this into

\[
\frac1{2\pi}\int_{\mathbb R}|\widehat g(p)|^2F(\varepsilon p,t)\,dp+o(1),
\]

with the error uniform in \(t\), using \(|F|\leq1\). The same statement holds for the weight-truncated multipliers because their modulus is also at most one. Thus the local-vector cutoff estimate controls the averaged resolvent with \(\psi=|\widehat g|^2/(2\pi)\).

These tests suffice: Fourier transforms of compactly supported smooth functions are dense in \(L^2\), so their squared moduli approximate arbitrary nonnegative \(L^1\) weights in \(L^1\). The bound on the multipliers extends convergence to all complex \(L^1\) tests by linearity and density, as in the equivalent resolvent criterion.

For fixed \(z>0\) and target accuracy \(\delta>0\), take a buffer \(n-\ell_\varepsilon\) of order

\[
\varepsilon^{-3/2}z^{-1}\log\!\left(\frac{1}{z\delta}\right)
\]

with a sufficiently large positive constant and a positive lower bound inside the logarithm. The first cutoff-error term then decays faster than any power of \(\varepsilon\), despite its polynomial prefactor, and the second is at most the prescribed accuracy. Consequently

\[
\boxed{n=O\!\left(\varepsilon^{-3/2}\log(1/\delta)\right)}
\]

is a sufficient asymptotic cutoff order at fixed \(z\), with the harmless modification \(\log(1/\delta)\mapsto1+\log(1/\delta)\). This is a rigorous sufficient rate from locality, not a claim that it is optimal.

## Remaining microscopic problem

The block construction is positive and has certified truncation error, but a block of fixed weight can still contain arbitrarily large separations between its nonidentity sites. Its momentum fiber is therefore an interacting relative-coordinate problem, not automatically a finite matrix or a known Fredholm determinant. Moreover, the sufficient cutoff grows with the physical time scale. The bound does not produce a finite-particle proof of KPZ.

The useful next target is now precise: exploit the two integrable XXX legs, or reorganize the thermal form-factor sum, to evaluate the growing-weight block fraction in the near-degenerate frequency window. Any proposed determinant reduction should reproduce the alternating resolvent bounds and the local second-frequency moment. If only finitely many blocks are retained, the locality error must remain visible rather than being treated as negligible at \(z\downarrow0\).

No Fredholm formula or uniform fixed-excitation closure for the requested isotropic infinite-temperature limit has been derived here. What has been obtained is a direct positive microscopic hierarchy, a controlled spectral cutoff, and a controlled operator-weight cutoff at exactly the weak averaged-resolvent topology of the original conjecture.
