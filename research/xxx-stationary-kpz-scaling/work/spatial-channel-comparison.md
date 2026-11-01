# A quantitative spatial-channel comparison and growing-spin reconstruction

Date: 2026-11-01. Status: analytic finite-channel approximation and a compatible growing-auxiliary reconstruction window, not independently reviewed. No numerical computation was performed.

The strong physical-to-cut spin reconstruction extends to a growing auxiliary size. One sufficient regime is

\[
\boxed{N\longrightarrow\infty,\qquad
N^2\log(e+N)=o(\log\log a).}
\tag{1}
\]

This regime is weaker than the recently proved [growing-time semiclassical window](growing-spin-classical-comparison.md), $N^{15}=o(\log\log\log a)$. The two estimates can therefore be used on the same diagonal. The main new estimate compares the exact finite auxiliary spatial channel with the classical sequential sphere diffusion, with a quantitative error before either the channel size or spatial time grows.

## Spatial channel and its classical counterpart

At a physical cut take $n$ independent spin-$s$ auxiliary factors, $a=s+1/2$, and write

\[
V_n=U_n\cdots U_1,
\qquad U_i=\frac{\frac12+\boldsymbol\sigma\cdot\boldsymbol S_i}{a},
\qquad
\mathcal E_{a,n}(X)=\operatorname{tr}_{1/2}
\left[V_n^\dagger(I\otimes X)V_n\right].
\tag{2}
\]

The channel is a contraction in normalized tracial $L^2$. Its spatial step is $a^{-2}$ in the unit-label classical scaling. The limiting generator $\mathcal L_n$ is the finite sequential sphere generator already used in [the carrier source calculation](sequential-carrier-source.md). Its stationary state is the product of $n$ uniform spheres.

For precision, put $D_i^\alpha=(e_\alpha-n_i^\alpha n_i)\cdot\nabla_i$, $O_i=2n_in_i^{\mathsf T}-I$, and let $D_i^*$ be the adjoint in uniform sphere measure, so $(D_i^\alpha)^*=2n_i^\alpha-D_i^\alpha$. Then one orientation of (2) has generator

\[
\boxed{
\mathcal L_n=\frac12\sum_{i=1}^n\Delta_i
+\sum_{i<j}D_i^*\cdot O_{i+1}\cdots O_{j-1}D_j.
}
\tag{3}
\]

An empty product is the identity. Reversing the train gives its adjoint and reverses the auxiliary order; the scalar return used below is unchanged. For $n=2$, (3) gives $\mathcal L_2n_1=-n_1$ and $\mathcal L_2n_2=2n_1-(1+2n_1\cdot n_2)n_2$, fixing the convention against the existing cascade.

## Spin-harmonic identification

One spin-$s$ operator Hilbert space decomposes into the irreducible ranks $\ell=0,\ldots,2a-1$, each once. Choose the normalized tensor-operator phases so that the raising anticommutator matrix elements are positive. Identifying these tensors with the corresponding normalized spherical harmonics defines an isometry from the operator Hilbert space into $L^2(S^2)$.

Let $\Pi_a$ be the orthogonal projection onto those ranks, and let $\mathcal Q_{a,n}$ be its $n$-fold inverse isometry, extended by first projecting each sphere factor. Thus $\|\mathcal Q_{a,n}f\|_2\leq\|f\|_2$. This is a Hilbert-space identification; positivity or multiplicativity of $\mathcal Q_{a,n}$ is not needed.

For one site set $J=L-R$ and $K=L+R$, where $L^\alpha X=S^\alpha X$ and $R^\alpha X=XS^\alpha$. Under this identification, $J^2=-\Delta$ exactly. The [exact rank-transition coefficient](residual-carrier-channel.md#local-operator-rank-transition) is

\[
\bigl|K:\ell\longrightarrow\ell+1\bigr|_{\mathrm{red}}^2
=(\ell+1)\left[4a^2-(\ell+1)^2\right].
\tag{4}
\]

The reduced coefficient for multiplication by a sphere coordinate has square $\ell+1$. Hence $K/(2a)$ differs from coordinate multiplication precisely by the edge factor

\[
q_{a,\ell+1}=\sqrt{1-\frac{(\ell+1)^2}{4a^2}}.
\tag{5}
\]

The downward edge has the corresponding factor $q_{a,\ell}$. The bound $0\leq1-\sqrt{1-x}\leq x$ for $0\leq x\leq1$ shows that, with the output projection understood,

\[
\left\|\left[\frac{K^\alpha}{2a}\mathcal Q_{a,1}
-\mathcal Q_{a,1}M_{n^\alpha}\right]f\right\|_2
\leq\frac C{a^2}\|f\|_{H^2}.
\tag{6}
\]

Terms crossing the highest retained rank obey the same estimate because their rank is already of order $a$. Input modes outside the retained range can also be handled by their Sobolev tail. These observations will be used for products of local blocks below.

## One-gate block expansion

Expand conjugation by $U_i$ in the physical Pauli basis. On a scalar physical input, the auxiliary blocks are

\[
E=I-\frac{J^2}{2a^2},
\qquad
F_\alpha=\frac{2K_\alpha-[J^2,K_\alpha]}{4a^2},
\qquad
G_\alpha=F_\alpha^*.
\tag{7}
\]

These are the exact blocks in [the residual channel note](residual-carrier-channel.md). The physical-vector block follows from direct Pauli multiplication:

\[
\boxed{
H_{\alpha\beta}
=\frac{\{K_\alpha,K_\beta\}-\{J_\alpha,J_\beta\}}{4a^2}
+\delta_{\alpha\beta}
\left(-I+\frac{J^2+I}{2a^2}\right)
+\frac{i}{2a^2}\epsilon_{\gamma\beta\alpha}J_\gamma.
}
\tag{8}
\]

In particular the leading vector block is the sphere reflection $O=2nn^{\mathsf T}-I$. Each exact block has $L^2$ norm at most one, as a block of unitary physical-auxiliary conjugation in its orthonormal Pauli basis.

The identity

\[
[J^2,M_{n^\alpha}]=2M_{n^\alpha}-2D^\alpha
\]

and (5)–(8) give the following operator estimates after spin-harmonic identification:

\[
\begin{aligned}
E&=I+\frac{\Delta}{2a^2},\\
F_\alpha&=a^{-1}D^\alpha+O_{H^4\to L^2}(a^{-3}),\\
G_\alpha&=a^{-1}(D^\alpha)^*+O_{H^4\to L^2}(a^{-3}),\\
H_{\alpha\beta}&=M_{O_{\alpha\beta}}+O_{H^2\to L^2}(a^{-2}).
\end{aligned}
\tag{9}
\]

All constants here are absolute. For example, multiplying (6) by the angular-momentum commutator costs at most two further Sobolev orders, proving the stated $F$ error. The exact rank formula also gives $\|Ff\|_2+\|Gf\|_2\leq Ca^{-1}\|f\|_{H^1}$. Equation (8) and (6) give the vector-block error. There is no term of order $a^{-1}$ in that block.

## A quantified generator approximation

Use the product-sphere Sobolev norm

\[
\|f\|_{H^r}=
\left\|\left(1-\sum_{i=1}^n\Delta_i\right)^{r/2}f\right\|_2,
\qquad r_n=2n+8.
\]

Multiplication of the $4\times4$ physical blocks gives the scalar channel (2). A scalar-to-scalar path must enter and leave the physical-vector sector in pairs. Its order-$a^{-2}$ term is therefore exactly (3): either one scalar diffusion block, or one $F/G$ pair joined by the leading reflection blocks. Every other contribution contains at least four inverse powers of $a$. The corrections to an $F/G$ pair or an intervening reflection also have order $a^{-4}$ by (9).

Consequently there is an absolute $C$ and a choice

\[
C_n\leq\exp\!\left[C n^2\log(e+n)\right]
\]

such that

\[
\boxed{
\left\|\mathcal E_{a,n}\mathcal Q_{a,n}f
-\mathcal Q_{a,n}\left(f+a^{-2}\mathcal L_nf\right)\right\|_2
\leq C_na^{-4}\|f\|_{H^{r_n}}.
}
\tag{10}
\]

Here is explicit control of the potentially growing constants and projections. There are at most $4^{n+1}$ physical-index paths. Each local block changes its local harmonic rank by at most two, and its Sobolev weight ratio is bounded by $3^r$ at order $r$. The products of $n$ blocks therefore cost at most $3^{nr}$ in the Sobolev estimates. Retaining all derivatives in the remainder requires at most $2n+4$ orders; the extra four orders in $r_n$ control the rank-boundary terms. For an input discarded by $\Pi_a$, a return into the retained range can only involve modes within two ranks of its boundary, and its Sobolev tail is bounded by the same $a^{-4}$ right side after the coefficient powers are included. These estimates are bounded by the displayed $C_n$. They do not require a fixed finite-dimensional operator norm approximation on the whole high-rank space.

## Spatial semigroup comparison

The finite cascade has smooth polynomial vector fields on $(S^2)^n$. Let $P_n(u)=e^{u\mathcal L_n}$. The following Sobolev bound may be taken with the same form of $C_n$, after increasing its absolute constant:

\[
\boxed{\|P_n(u)f\|_{H^{r_n}}
\leq e^{C_nu}\|f\|_{H^{r_n}},\qquad u\geq0.}
\tag{11}
\]

To see the parameter control, the cascade's noise fields are products of at most $n$ tangent projections and orthogonal reflections; its drift is a sum of at most $Cn^2$ such products and their first derivatives. Their derivatives through order $r_n+2$ are bounded by $(Cn)^{C(r_n+2)}$. Commute products of the $3n$ sphere rotation derivatives through the sum-of-squares generator. Integration by parts absorbs the highest noise derivative in its negative square, while all commutator and drift terms are bounded by the order-$r_n$ Sobolev energy. There are at most $(3n)^{r_n}$ derivative words and at most exponentially many Leibniz terms at that order. Gronwall's inequality proves (11), with a bound smaller than $\exp[Cn^2\log(e+n)]$ for its energy constant. The product invariant measure and smooth compact state space are used here; no spectral gap or ellipticity is assumed.

Both $P_n(u)$ and $\mathcal E_{a,n}$ are $L^2$ contractions. The ordinary semigroup Taylor remainder is

\[
\|P_n(a^{-2})f-f-a^{-2}\mathcal L_nf\|_2
\leq C_na^{-4}\|f\|_{H^{r_n}}.
\]

Telescope this one-step estimate and (10), using (11). For every integer $L\geq0$ and $u=L/a^2$,

\[
\boxed{
\left\|\mathcal E_{a,n}^{L}\mathcal Q_{a,n}f
-\mathcal Q_{a,n}P_n(u)f\right\|_2
\leq C_nu\,a^{-2}e^{C_nu}\|f\|_{H^{r_n}}.
}
\tag{12}
\]

The estimate is uniform in auxiliary size. It concerns the spatial channel, not Hamiltonian-time evolution. The large physical step count $L$ has been absorbed into the scaled spatial time $u$.

## The return needed for source saturation

Put $K_n=\sum_{j=1}^nS_j^z$ and $g_n=\sum_{j=1}^nn_j^z$ in the classical product space. The rank-one isometry gives exactly

\[
\frac{K_n}{a}=q_a\mathcal Q_{a,n}g_n,
\qquad q_a^2=1-\frac1{4a^2},
\qquad \chi_a=\frac{a^2q_a^2}{3}.
\tag{13}
\]

In particular the normalization cancels the rank-one coefficient. Since $g_n$ lies in the retained harmonic space, its pairing with $\mathcal Q_{a,n}P_n(u)g_n$ agrees exactly with its classical pairing; there is no initial-state approximation error. Also $\|g_n\|_{H^{r_n}}=3^{r_n/2}\sqrt{n/3}$.

Choose $L=\operatorname{round}(4\chi_an)$. Then $u=L/a^2=4n/3+O((n+1)/a^2)$. Apply (12) and the classical generator bound to adjust this small time difference. After enlarging the absolute $C$,

\[
\boxed{
\left|
\frac{\langle K_n,\mathcal E_{a,n}^{L}K_n\rangle}{\chi_an}
-\frac3n\langle g_n,P_n(4n/3)g_n\rangle
\right|
\leq\frac1{a^2}
\exp\!\left[(n+1)\exp\{Cn^2\log(e+n)\}\right].
}
\tag{14}
\]

Thus (1), with $n=N$, makes this discrepancy vanish. The same is true with $n$ any fixed positive multiple of $N$, including integer rounding.

The classical normalized return in (14) tends to zero as $n\to\infty$. This is a consequence of the existing [continuum block reconstruction](continuum-spin-chain-packet.md): the two carrier prefixes at physical separation $4n/3$ approximate disjoint white-noise intervals, whose covariance is zero. The [prefix channel identity](prefix-channel-saturation.md) gives the equivalent exact relation to its classical reconstruction error. No decay rate for this classical return is claimed here.

## Growing-spin physical packet reconstruction

The [exact prefix saturation identity](prefix-channel-saturation.md) gives

\[
\left\|Q_{a,n}-\sum_{x=0}^{L-1}S_x^z\right\|_2^2
=\frac L4-n\chi_a
+2\langle K_n,\mathcal E_{a,n}^{L}K_n\rangle.
\tag{15}
\]

Combining (14)–(15) shows that its squared error, divided by $\chi_an$, is at most the vanishing classical prefix error plus twice the explicit right side of (14) and $O((a^2n)^{-1})$. This is a quantitative quantum error and a proved classical limiting error; an unknown fixed-$a$ Euler convergence constant has been removed from the diagonal argument.

The exact reflection identity in the prefix note transfers the same bound to negative prefixes. Differences of signed prefixes give compact step profiles. Product-trace packet norms are uniform in $a$ after susceptibility normalization, so ordinary $L^2$ approximation then gives, for every Schwartz $f$,

\[
\boxed{
\left\|
\frac1{\sqrt{\chi_aN}}\sum_jf(j/N)\theta_a^j(B_{a,0}^z)
-\frac1{\sqrt{v_aN}}\sum_x f\!\left(\frac{x}{v_aN}\right)\sigma_x^z
\right\|_2\longrightarrow0,
\quad v_a=4\chi_a,
}
\tag{16}
\]

on every diagonal satisfying (1). By isometry the comparison remains uniform over all common charge or Hamiltonian observation times. Uniform higher packet moments also transfer every fixed ordered mixed moment as in the fixed-$a$ reconstruction theorem.

## Compatible physical charge and classical flow

The condition $N^{15}=o(\log\log\log a)$ automatically implies (1). Equations (16) and [the growing-time spin comparison](growing-spin-classical-comparison.md) can therefore be applied together. Set the physical observation length to $\delta^{-2}=v_aN$. The calibrated charge $K_a=Q_a/(2a^3\gamma_a)$, $\gamma_a=v_a/a^2$, induces the cut clock

\[
t_{\mathrm{cut}}=-\frac{\sqrt{\gamma_a}}2TN^{3/2}
\]

at physical time $T\delta^{-3}$. Its difference from $-TN^{3/2}/\sqrt3$ is $O_{T_0}(N^{3/2}/a^2)$. The classical packet generator bound $\|\mathcal A_\infty Z_{\infty,N}(f)\|_1\leq C_fN^{-1/2}$, proved in the rapidity discretization note, makes this small clock change negligible in covariance by the uniform fourth-moment interpolation. A change of packet length by relative $O(a^{-2})$ is likewise negligible by the exact static packet norm and smoothness of $f$.

The classical continuum-source reconstruction is uniform in time and identifies these packets with the regularized physical Gaussian source. Hence this supplies an explicit version of the calibrated-charge matching diagonal in [the profile reduction](kpz-profile-reduction.md). For example, for all sufficiently small $\delta$, choose a provisional index length

\[
N_\delta^{\mathrm{target}}
=\bigl[\log\log\log(1/\delta)\bigr]^{1/16},
\]

choose the allowed half-integer $a_\delta$ nearest to

\[
\sqrt{\frac{3}{4\delta^2N_\delta^{\mathrm{target}}}+\frac14},
\]

and use the actual length $N_\delta=\delta^{-2}/v_{a_\delta}$. The rounding changes the length by a relative $O(a_\delta^{-1})$; $N_\delta/N_\delta^{\mathrm{target}}\to1$, $a_\delta\to\infty$, and $\xi_\delta=\delta a_\delta\to0$. Both growing-window conditions hold. This choice is defined for every sufficiently small spacing, not only for a subsequence.

The resulting microscopic calibrated-charge covariance matches the selected classical regularized-source covariance on the critical observation scale. The physical fundamental flow $H$ has still not been compared with $K_{a_\delta}$, and the selected classical KPZ profile remains unproved. The enormous auxiliary sizes permitted by this sufficient diagonal also do not fit the separately proposed late-current regime $n_{\mathrm{iteration}}\gg a^4$ within the present primitive bound. An estimate of that kind would still need a different compatible argument.
