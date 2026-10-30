# An exact boundary-spin algebra in the tracial chain

Date: 2026-10-29. Status: analytic operator-algebra construction from the unitary density identity and exact charge norm, not independently reviewed. No numerical calculation was performed.

For every fixed auxiliary spin $s$ and real rapidity $\lambda$, the half-infinite physical chain contains a bounded copy of the full spin-$s$ matrix algebra in its tracial von Neumann closure. Its generators are limits of explicit finite unitary trains. The canonical transfer-charge density couples the first physical spin to this boundary spin.

This constructs an exact oriented variable behind the scalar charge density. It does not identify its physical-time scaling law. The construction is in the tracial operator closure; no operator-norm convergence of the spatial tail is asserted.

## Finite unitary train

Put $a=s+1/2$, $d_s=2s+1=2a$, $D=\lambda^2+a^2$, and let $S^\alpha$ act in the auxiliary spin-$s$ space. Use the convention from [the operator-density identity](operator-density-bound.md),

\[
U_x=\frac{\frac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol S}{\sqrt D},
\qquad
W_{x,R}=U_xU_{x+1}\cdots U_R.
\tag{1}
\]

Each $U_x$ is unitary: $\boldsymbol\sigma\cdot\boldsymbol S+1/2$ has eigenvalues $\pm a$. The product order in (1) is fixed throughout.

Let $\operatorname{tr}_s=d_s^{-1}\operatorname{Tr}_s$ be normalized auxiliary trace and define

\[
Z_{x,R}(X)=W_{x,R}^\dagger(I\otimes X)W_{x,R},
\qquad
\Phi_{x,R}(X)=\operatorname{tr}_s Z_{x,R}(X).
\tag{2}
\]

The map $Z_{x,R}$ is a unital $*$-homomorphism, and $\Phi_{x,R}$ is unital completely positive and trace preserving. In particular,

\[
\|\Phi_{x,R}(X)\|_{\rm op}\leq\|X\|_{\rm op}.
\]

The physical partial trace over the last site satisfies

\[
\mathbb E_{[x,R]}\Phi_{x,R+1}(X)=\Phi_{x,R}(X).
\tag{3}
\]

Indeed the last unitary disappears under the joint trace over its physical spin and the auxiliary space. Thus these are bounded operator martingales in the increasing physical intervals. Below their explicit Hilbert–Schmidt convergence and norm saturation give more than martingale convergence alone.

## Generator convergence and saturation

For clarity take the charge normalization $Q_{a,\lambda}=aX_{a-1/2}(\lambda)$, and anchor its density at site zero. The exact telescoping identity is

\[
q_{a,\lambda;\leq R}
=\frac aD\sum_{\alpha=x,y,z}\sigma_0^\alpha
\Phi_{1,R-1}(S^\alpha).
\tag{4}
\]

The exact-span pieces have mutually orthogonal Pauli support. They converge in tracial $L^2$ by [the density-transfer bound](charge-locality-rate.md), and their total norm is

\[
\|q_{a,\lambda}\|_{2,\tau}^2
=\frac{a^2s(s+1)}{D^2}.
\tag{5}
\]

For an anchored density the physical $L^2$ norm equals the zero-momentum susceptibility norm: different translations leave an unmatched first nonidentity site. Equation (5) is therefore the diagonal charge Gram already computed from the finite singlet matrix.

Pauli orthogonality at site zero in (4) gives

\[
\|q_{a,\lambda;\leq R}-q_{a,\lambda;\leq R'}\|_2^2
=\frac{a^2}{D^2}\sum_\alpha
\|\Phi_{1,R-1}(S^\alpha)-\Phi_{1,R'-1}(S^\alpha)\|_2^2.
\]

Hence each generator has a bounded $L^2$ limit,

\[
B_x^\alpha=\lim_{R\to\infty}\Phi_{x,R}(S^\alpha),
\qquad \|B_x^\alpha\|_{\rm op}\leq s.
\tag{6}
\]

Equations (4)–(5) show that

\[
\sum_\alpha\tau((B_x^\alpha)^2)=s(s+1)
=\sum_\alpha\operatorname{tr}_s((S^\alpha)^2).
\tag{7}
\]

Each individual squared norm is at most its auxiliary value by conditional-expectation contraction. Equality of the sums forces equality term by term. SU(2) covariance also makes all three equal to $s(s+1)/3$.

## Multiplication survives the limit

Work in the product of the tracial physical von Neumann algebra with the finite auxiliary matrix algebra. Conditional expectation onto the physical algebra gives the exact orthogonal decomposition

\[
\begin{aligned}
\|Z_{x,R}(S^\alpha)-\Phi_{x,R}(S^\alpha)\otimes I\|_2^2
&=\operatorname{tr}_s((S^\alpha)^2)
-\tau(\Phi_{x,R}(S^\alpha)^2)\\
&\longrightarrow0.
\end{aligned}
\tag{8}
\]

Thus $Z_{x,R}(S^\alpha)\to B_x^\alpha\otimes I$ in $L^2$. All operators are uniformly bounded. Multiplication is continuous in $L^2$ on such bounded sets: $\|A_RB_R-AB\|_2\leq\|A_R\|\|B_R-B\|_2+\|A_R-A\|_2\|B\|$.

The exact finite-train spin relations therefore pass to the limit:

\[
\boxed{
[B_x^\alpha,B_x^\beta]
=i\epsilon_{\alpha\beta\gamma}B_x^\gamma,
\qquad
\sum_\alpha(B_x^\alpha)^2=s(s+1)I.
}
\tag{9}
\]

More generally, the generators $S^\alpha$ generate $M_{d_s}(\mathbb C)$. For every polynomial $P$,

\[
Z_{x,R}(P(\boldsymbol S))
\longrightarrow P(\boldsymbol B_x)\otimes I
\]

in $L^2$. All finite-matrix polynomial relations are preserved, so this defines a unital $*$-homomorphism

\[
\boxed{
\iota_{s,\lambda;x}:M_{d_s}(\mathbb C)\longrightarrow
\mathcal M_{[x,\infty)},
\qquad \iota(S^\alpha)=B_x^\alpha.
}
\tag{10}
\]

It is injective because the source matrix algebra is simple and the map is unital. It preserves normalized trace by (2). This is a full matrix-algebra embedding, rather than only a match of second moments.

The convergence is exponentially fast in $L^2$ at fixed $(s,\lambda)$. For example, the total squared residual in (8) is the omitted density-range norm in (5), multiplied by $D^2/a^2$, and is at most $s(s+1)\rho^{R-x}$ with $\rho=\|\mathbb T_{a,\lambda}\|<1$. On $\lambda=a$, the [sharper Hardy bound](biased-charge-kernel.md) permits $\rho\leq1-1/(16a^2)$.

## Exact density spectrum

Since $B_1$ acts in the right half-chain, it commutes with the physical spin at zero. The density is

\[
\boxed{q_{a,\lambda}=\frac aD\boldsymbol\sigma_0\cdot\boldsymbol B_1.}
\tag{11}
\]

The usual addition of spin $1/2$ and spin $s$, or direct use of (9), gives

\[
(\boldsymbol\sigma_0\cdot\boldsymbol B_1)^2
+\boldsymbol\sigma_0\cdot\boldsymbol B_1=s(s+1)I.
\]

Consequently the density has exactly the two eigenvalues

\[
\frac{as}{D},\qquad-\frac{a(s+1)}D,
\]

with tracial weights $(s+1)/(2s+1)$ and $s/(2s+1)$. In particular its operator norm is exactly $a(s+1)/D$.

On the selected ray $\lambda=a$,

\[
q_a^2+\frac{q_a}{2a}
=\left(\frac14-\frac1{16a^2}\right)I,
\qquad
\boxed{\left(2q_a+\frac{I}{2a}\right)^2=I.}
\tag{12}
\]

The centered scalar density is thus an affine function of a Hermitian unitary. Its limiting one-point law as $a\to\infty$ is the symmetric two-point law at $\pm1/2$. This statement concerns the unprojected anchored density. Reflection-odd projection combines different boundary-spin embeddings and does not preserve the two-eigenvalue formula automatically.

## A local recursive exchange

Let $\mathscr U_x=(\frac12+i\lambda+\boldsymbol\sigma_x\cdot\boldsymbol B_{x+1})/\sqrt D$. It is unitary by (9). Applying the tail embedding to the first factor of the finite train proves

\[
\boxed{B_x^\alpha=\mathscr U_x^\dagger B_{x+1}^\alpha\mathscr U_x.}
\tag{13}
\]

Define the transformed physical spin $\widetilde{\boldsymbol S}_x=\mathscr U_x^\dagger(\boldsymbol\sigma_x/2)\mathscr U_x$. Then

\[
[\widetilde S_x^\alpha,B_x^\beta]=0,
\qquad
\boxed{\widetilde{\boldsymbol S}_x+\boldsymbol B_x
=\boldsymbol S_x+\boldsymbol B_{x+1}.}
\tag{14}
\]

The second identity uses conservation of the total spin of the local physical–auxiliary pair. Equations (13)–(14) give a spatial exchange recursion. They are not a stochastic closure or a physical-time equation.

## Biased state in a controlled window

Let $\omega_h$ be the physical product state and $\rho_{s,h}=e^{2hS^z}/\operatorname{Tr}_s e^{2hS^z}$. The joint state $\omega_h\otimes\rho_{s,h}$ is invariant under every finite train, because (1) conserves physical plus auxiliary magnetization.

The [biased density estimate](biased-charge-kernel.md) gives bounded generator limits in $L^2(\omega_h)$ on $\lambda=a$ when $a|h|\leq1/8$. The multiplication proof also transfers directly. A residual $E_R=Z_R(S^\alpha)-\Phi_R(S^\alpha)\otimes I$ is supported on $R$ physical sites and the fixed auxiliary space, has uniformly bounded operator norm, and has tracial squared norm $O(e^{-\gamma_aR})$ with $\gamma_a\geq1/(16a^2)$. Hölder's inequality gives

\[
\|E_R\|_{2,\omega_h\otimes\rho_{s,h}}^2
\leq C_{a,h}(1+\tanh^2h)^{R/2}
\|E_R\|_{\rm op}\|E_R\|_{2,\tau\otimes\operatorname{tr}_s}
\longrightarrow0.
\tag{15}
\]

Indeed $\tanh^2h\leq1/(64a^2)<\gamma_a$ in the stated window. Auxiliary density comparison contributes only the fixed factor $C_{a,h}$.

It follows that the same finite-train relations define a bounded spin-$s$ embedding in the biased representation, and unitary invariance fixes its full state:

\[
\boxed{
\omega_h\bigl(\iota_{s,a;x}(X)\bigr)
=\operatorname{Tr}_s(\rho_{s,h}X)
\qquad(X\in M_{d_s}).
}
\tag{16}
\]

This is a statement about the concrete sequence in each state representation. It does not assume that the infinite biased product state is normal in the tracial representation.

## Single-boundary large-spin limit and scope

Set $n_x^\alpha=B_x^\alpha/a$. At a single boundary,

\[
[n_x^\alpha,n_x^\beta]
=\frac{i}{a}\epsilon_{\alpha\beta\gamma}n_x^\gamma,
\qquad
\sum_\alpha(n_x^\alpha)^2=1-\frac1{4a^2}.
\tag{17}
\]

These variables become commutative in operator norm at fixed boundary. Their tracial polynomial moments converge to the uniform probability law on the unit sphere: every limiting law is supported on that sphere, and SU(2) invariance fixes it uniquely. Equivalently, the $z$-component spectrum gives the Riemann sum $d_s^{-1}\sum_{m=-s}^s f(m/a)\to\frac12\int_{-1}^1f(u)\,du$.

For $h=b/a$ with fixed $|b|<1/8$, (16) gives the corresponding one-boundary tilted sphere law, with density proportional to $e^{2bn_z}$. This identifies a collective orientation variable directly from the microscopic charge construction. It differs from the physical cell magnetization, whose Gaussian law is recorded elsewhere.

The algebra generally lives outside the quasilocal $C^*$ algebra. For example, if $d_s$ is not a power of two, its minimal projections have trace $1/d_s$, whereas a projection in the norm-completed qubit algebra has dyadic trace. The latter fact follows by approximating it in norm by a finite-volume projection and using invariance of trace for projections at norm distance less than one. Thus an operator-norm-local embedding cannot exist in that case. The bounded tracial construction avoids this obstruction.

Subsequent derivations close the spatial part: [the one-carrier law](boundary-spin-spatial-law.md) controls commutators and proves the spherical Brownian limit, while [the joint-carrier law](joint-boundary-spin-law.md) constructs the common-noise diffusion for every finite label family. Its driving physical spin noise can be [reconstructed from two orientations](orientation-noise-reconstruction.md).

The [physical-time identity](boundary-spin-time-law.md) is also exact at fixed auxiliary parameters. The remaining gap is its long-time limit with growing auxiliary spin, including the residual-force memory. None of these spatial constructions establishes the stationary KPZ two-point profile.
