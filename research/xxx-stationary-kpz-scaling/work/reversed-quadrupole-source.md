# A reversed quadrupole source reaches the square-root prefix power

Date: 2026-11-01. Status: analytic finite-channel source estimate and quantitative reconstruction consequence, not independently reviewed. No numerical computation was performed.

The physical-to-cut source reconstruction holds on the sufficient regime

\[
\boxed{
a\longrightarrow\infty,\qquad
R:=\frac{N}{a^2\log^2(e+aN)}\longrightarrow\infty.
}
\tag{1}
\]

This improves the power-four condition in [the quadrupole reconstruction](quadrupole-prefix-reconstruction.md). In particular it allows $a=\sqrt N/(\log N)^q$ for every fixed $q>1$, and every power $a=N^\beta$ with $0<\beta<1/2$. The estimate remains a static source reconstruction, with the exact momentum-dependent rectangle corrector. It does not establish a comparison of the growing-time Hamiltonian dynamics or include $a\geq\sqrt N$.

The new estimate concerns the reversed detector. Removing the physical spin at the root of the normalized residual leaves just five carrier-quadrupole components. Their one-row dilation almost preserves a fixed five-dimensional physical subspace. A projection argument controls every repeated fresh row without requiring a uniform parity estimate on the whole physical operator space. The full forward source, its padding to a common cut, and the remote geometric series are retained separately.

## The normalized source and its range moment

Use the notation of the [quadrupole source identity](quadrupole-prefix-reconstruction.md#the-rooted-source-is-an-exact-quadrupole):

\[
F_a^\beta=-\sum_\alpha\sigma_0^\alpha Q_a^{\alpha\beta}(B_{a,1}/a),
\qquad
Q_a^{\alpha\beta}(n)=\tfrac12\{n^\alpha,n^\beta\}
-\frac{1-1/(4a^2)}3\delta_{\alpha\beta}I.
\tag{2}
\]

The five independent components of $Q_a$ have physical rank two and even spin-time-reversal parity. They are centered. Set $F_{a,L}=\mathbb E_{[0,L-1]}F_a$ and $F_a=\sum_{\ell\geq3}F_{a,\ell}$ for its orthogonal exact-span expansion. The previously proved uniform estimates are

\[
\begin{aligned}
&\|F_a\|_\infty+\sup_k\|F_a(k)\|_k\leq C,\\
&\sup_k\|F_a(k)-F_{a,L}(k)\|_k
\leq\eta_L:=Ce^{-\kappa L/a^2},\\
&H_m:=\sum_{\ell\geq3}\ell^m\|F_{a,\ell}\|_2
\leq C_m a^{2m+1}.
\end{aligned}
\tag{3}
\]

The same exponential bound holds in physical Hilbert norm for the conditional expectations of the five components of $Q_a$. Constants below are absolute for $a\geq3/2$, $c\geq2a$ and $L\geq C_0a^2$, after fixing a sufficiently large absolute $C_0$. The quadrupole vanishes for the excluded spin-one-half target.

## Relative rotation for the reversed train

Write $\mathsf O_c$ for the ordered quantum vector coefficient in [the relative-source estimate](quantum-relative-source.md). The uniform fused estimate in [the power-four argument](quadrupole-prefix-reconstruction.md#a-polynomial-fused-relative-rotation-bound) gives

\[
\|\theta_c(B_{a,1}/a)-\mathsf O_c(B_{c,1})(B_{a,1}/a)\|_\infty
\leq Ca/c,
\qquad
\|\mathsf O_c^2-I\|_\infty\leq C/c.
\tag{4}
\]

The square in (4) is the ordered matrix product on vector indices. Its bound follows directly from the three quantum eigenvalues $-1+c^{-1}$, $1-c^{-2}$ and $-1-c^{-1}$.

Put $\overline B_{c,j}=\theta_c^{-1}B_{c,j}$. The exact [reflection identity](prefix-channel-saturation.md#signed-prefix-by-reflection) identifies this with the reflected carrier at cut $j$. Thus $\overline B_{c,1}$ belongs to the physical past $(-\infty,0]$ and commutes with $B_{a,1}$ and the whole source interval $[1,L-1]$. Apply $\theta_c^{-1}$ to (4) and multiply by $\mathsf O_c(\overline B_{c,1})$ on the left. The second estimate in (4) yields

\[
\boxed{
\|\theta_c^{-1}(B_{a,1}/a)
-\mathsf O_c(\overline B_{c,1})(B_{a,1}/a)\|_\infty
\leq Ca/c.
}
\tag{5}
\]

There is no displacement of a carrier through the source in (5): the reversed carrier is already at its independent left boundary.

Expand the quadratic polynomial $Q_a$ using (5). Since the two factors on its right commute, its leading term is an auxiliary-matrix linear combination of the five original quadrupole components and the physical identity. Noncommuting entries of $\mathsf O_c$ are retained in their displayed order. Their contraction may contribute an identity coefficient; this coefficient is included rather than declared zero. The error has operator norm at most $Ca/c$.

Let $P_L$ denote the five conditional expectations of $Q_a(B_{a,1}/a)$ onto $[1,L-1]$, and let $\mathcal V_L$ be their physical span. Conditional expectation is rotation covariant, so $\mathcal V_L$ is a rank-two irreducible subspace of centered, even operators. Its Gram matrix is uniformly bounded above and below after an orthonormal choice of the five tensor components. Indeed the untruncated normalized spin quadrupole has such a Gram matrix for every $a\geq3/2$, and its exponentially small truncation error preserves the lower bound when $L\geq C_0a^2$.

Let $\mathscr W$ be one reversed carrier-row conjugation on this finite physical interval, with a fresh auxiliary identity. It is an isometry of operator Hilbert spaces. The finite-train embedding of its auxiliary factor is $\overline B_{c,1}$, and is trace preserving. Therefore (5), the quadratic expansion, and truncation imply the operator bound

\[
\boxed{
\|(I-\Pi_{\mathcal V_L}-\Pi_0)\mathscr W\Pi_{\mathcal V_L}\|_{2\to2}
\leq C(a/c+\eta_L)=:\delta.
}
\tag{6}
\]

Here $\Pi_0$ projects onto physical identity, and the physical projections act trivially on all auxiliary factors. The bound also holds with arbitrary spectator operator factors: it is a Hilbert-space operator bound tensored with their identity. The finite dimension five and the uniform Gram lower bound are essential to this inference.

## A one-row absorption bound at fixed physical rank

For every centered physical operator on an interval of length at most $L$, the original-site survival estimate gives

\[
\|\Pi_0\mathscr W(I-\Pi_0)\|_{2\to2}
\leq C\sqrt L/c=: \varepsilon_g.
\tag{7}
\]

There is a stronger estimate for even physical rank-two input $P$:

\[
\boxed{\|\Pi_0\mathscr W P\|_2\leq CLc^{-2}\|P\|_2.}
\tag{8}
\]

To prove (8), decompose $P$ into its orthogonal anchor pieces at the outer endpoint of this train. Conditional expectations commute with rotations and parity, so every piece still has rank two and even parity. Remove its outer physical Pauli. Each resulting coefficient is odd, hence centered, and lies in physical ranks at most three. After tracing the preceding physical sites, covariance puts its one-row auxiliary source in auxiliary ranks at most three. The exact Pauli emission bound is consequently $C/c$, using the auxiliary adjoint-spin Casimir with this fixed rank cutoff. It costs $C(L+1)/c$ only when that fixed-rank information is discarded.

The preceding source has norm at most $C\sqrt j/c$ times its coefficient norm by (7), where $j\leq L$ is its interval length. The outer emission therefore bounds the anchor contribution by $C\sqrt j/c^2$ times the anchor norm. Orthogonality of anchor pieces and Cauchy–Schwarz give

\[
\sum_{j\leq L}\frac{C\sqrt j}{c^2}\|P_j\|_2
\leq\frac{C}{c^2}\Big(\sum_{j\leq L}j\Big)^{1/2}\|P\|_2
\leq\frac{CL}{c^2}\|P\|_2.
\]

The same proof works in either train orientation. The exact emission formula and its spectator version are in [the parity-source calculation](parity-source-contraction.md#a-one-site-transfer-bound-on-low-auxiliary-rank). In particular (8) yields $\|\Pi_0\mathscr W\Pi_{\mathcal V_L}\|\leq\varepsilon_0:=CL/c^2$.

## A projection bound for all repeated rows

The following elementary dilation estimate uses amplitudes, so it requires no assumption that successive physical parity populations close. Suppose a one-row isometry $\mathscr W$ has an absorbing identity,

\[
\mathscr W I=I\otimes I,
\]

and a centered physical subspace $\mathcal V$ satisfies (6)–(8). Iterate it with independent fresh auxiliary factors. For an initial unit vector in $\mathcal V$, decompose the operator state after $r$ rows into physical identity, $\mathcal V$, and their orthogonal complement. Let $z_r$ and $w_r$ be the norms of the identity and complementary components. Identity absorption implies

\[
w_{r+1}\leq w_r+\delta,
\qquad
z_{r+1}\leq z_r+\varepsilon_0+\varepsilon_g w_r.
\]

All prior auxiliary factors are spectators, so the same bounds hold at every row. Starting from $w_0=z_0=0$ gives

\[
\boxed{
\|\Gamma_r^{\rm rev}P\|_2
\leq\left[r\varepsilon_0+\frac{r(r-1)}2\varepsilon_g\delta\right]\|P\|_2,
\qquad P\in\mathcal V.
}
\tag{9}
\]

The identity component is exactly the full auxiliary source after tracing every physical site. No auxiliary record or coherence has been removed. Substituting (6)–(8), and using $a\leq C\sqrt L$, yields

\[
\boxed{
\|\Gamma_r^{\rm rev}P_L\|_2
\leq Cr^2\left(\frac L{c^2}+\frac{\sqrt L\,\eta_L}{c}\right).
}
\tag{10}
\]

The norm on the left may sum the finitely many tensor components. Its constant is independent of $a,c,L,r$.

## The entire tail at a common cut

Fix $r$ rows, let $\mathcal E$ be their finite composite auxiliary channel, and let $|z|=1$. Put

\[
\mathcal D_z(X)=\operatorname{Re}\langle X,(I-z\mathcal E)X\rangle,
\qquad
\|Q\|_{\mathcal D_z^*}
=\sup_{\mathcal D_z(X)>0}\frac{|\langle Q,X\rangle|}{\sqrt{\mathcal D_z(X)}}.
\tag{11}
\]

The usual interpretation on the null space is understood. All sources below are centered and have finite displayed dual norm.

For an exact-span forward source $Q_\ell$, the established parity Dirichlet bound and original-root survival give, uniformly in $z$,

\[
\|Q_\ell\|_{\mathcal D_z^*}
\leq C\ell^{5/2}\frac r{c^2}\|F_{a,\ell}\|_2,
\qquad
\|Q_\ell\|_2\leq C\frac{\sqrt r}{c}\|F_{a,\ell}\|_2.
\tag{12}
\]

The second estimate uses the occupied original left endpoint and therefore has no additional factor $\sqrt\ell$.

Padding a source to the end of the common length-$L$ block does not automatically preserve its Dirichlet constant. The following bound supplies the needed correction:

\[
\boxed{
\|\mathcal E^dQ\|_{\mathcal D_z^*}
\leq\|Q\|_{\mathcal D_z^*}+\sqrt2\,d\|Q\|_2,
\qquad d\geq0.
}
\tag{13}
\]

Indeed $\mathcal E^dQ-z^{-d}Q=(I-z\mathcal E)Y$ with $\|Y\|_2\leq d\|Q\|_2$. Contractivity gives
$\|(I-\bar z\mathcal E^*)X\|_2^2\leq2\mathcal D_z(X)$, which proves (13) by duality.

The common-cut source of $F_{a,L}$ is $Q^{\rm src}_{L}=\sum_{\ell\leq L}\mathcal E^{L-\ell}Q_\ell$. Equations (3), (12) and (13) therefore give

\[
\boxed{
\|Q^{\rm src}_{L}\|_{\mathcal D_z^*}
\leq C\left(\frac{a^6r}{c^2}+\frac{La\sqrt r}{c}\right).
}
\tag{14}
\]

For the reversed detector, the outer endpoint is the fixed left root at site zero. Removing it from (2) leaves exactly $P_L$. Its one-site Stinespring lift is therefore controlled by (10). The exact phase-dependent subtraction gives

\[
\boxed{
\|Q^{\rm det}_{L}\|_{\mathcal D_z^*}
\leq Cr^2\left(\frac L{c^2}+\frac{\sqrt L\,\eta_L}{c}\right).
}
\tag{15}
\]

The reversed channel uses phase $\bar z$ and has precisely the same real form (11). This is the source–detector orientation for which the independent past carrier in (5) is required.

The remote covariance at separations $j\geq L$ is the exact geometric resolvent pairing of (14) and (15), up to a scalar phase. The centered inverse exists by finite-composite absorption. If $X=(I-z\mathcal E)^{-1}Q_L^{\rm src}$, then $\mathcal D_z(X)\leq\|Q_L^{\rm src}\|_{\mathcal D_z^*}^2$. Thus the entire signed remote tail is bounded by

\[
\boxed{
C\left(\frac{a^6r}{c^2}+\frac{La\sqrt r}{c}\right)
r^2\left(\frac L{c^2}+\frac{\sqrt L\,\eta_L}{c}\right).
}
\tag{16}
\]

This includes the finite padding to the common cut. It uses no growing inverse-channel norm and no absolute sum of the remote spatial correlations.

## Average the actual source and retain its corrector

The grouped overlap estimate and uniform propagation of the approximate finite-block eigenvector in [the quadrupole argument](quadrupole-prefix-reconstruction.md#propagate-the-source-through-all-equal-carrier-powers) remain unchanged. Its scalar coefficient is $b_c=-(1-c^{-2})/3$. Negative disjoint translates vanish by right causality. Combining that overlap estimate, (3), and (16), and then taking the exact Cesàro average, yields

\[
\boxed{
\begin{aligned}
\sup_k\left\|\frac1n\sum_{r<n}\theta_c(k)^rF_a(k)\right\|_k^2
\leq C\bigg[&\frac1n+\sqrt L\,\eta_L+\frac Lc\\
&+\left(\frac{a^6n}{c^2}+\frac{La\sqrt n}{c}\right)
n^2\left(\frac L{c^2}+\frac{\sqrt L\,\eta_L}{c}\right)\bigg].
\end{aligned}
}
\tag{17}
\]

In particular the two nonexponential remote terms are $Ca^6Ln^3/c^4$ and $CaL^2n^{5/2}/c^3$.

Set $\Lambda=\log(e+aN)$ and use $R$ from (1). For sufficiently large $R$, choose allowed rounded bath sizes and integers within fixed factors of

\[
\boxed{
n=R^{1/5},\qquad
c=a^2\Lambda R^{1/4},\qquad
L=C_1a^2\Lambda.
}
\tag{18}
\]

Choose the fixed $C_1$ so that $\eta_L\leq C(aN)^{-10}$. All requirements $c\geq2a$, $L\geq C_0a^2$ hold eventually. The nonexponential terms in (17) are respectively bounded by

\[
CR^{-1/5},\qquad CR^{-1/4},\qquad
C\Lambda^{-3}R^{-2/5},\qquad
C(a\Lambda)^{-1}R^{-1/4}.
\]

The remaining terms containing $\eta_L$ are smaller than $CR^{-1/5}$: here $R\leq N$, $a^2\leq N$ eventually, and every other factor in (17) is polynomial in $a,N$. Consequently

\[
\boxed{\sup_k\|J^F_{a;n,c}(k)\|_k\leq CR^{-1/10}.}
\tag{19}
\]

For completeness, retain the actual momentum correction. With $d=e^{ik}-1$, $D_a=B_a-v_aq$ and $\zeta_a=a^2(1-r_ae^{ik})$, the exact identity is

\[
a^2F_a=\zeta_aD_a-v_aa^2r_ad\,q,
\qquad |\zeta_a|\geq1.
\]

Thus $a^{-2}\|J^D\|_k\leq C[\|J^F\|_k+a^2|d|]$. The unchanged triangular rectangle primitive $P_{n,c}$ obeys $\sup_k\|P_{n,c}\|_k\leq Cnc^2$, and its exact identity is

\[
D_a-J^D=(1+v_ad-\Theta_a)P_{n,c}.
\tag{20}
\]

At $k=p/(v_aN)$ and $|m|\leq T_0N$, the exact unitary telescoping argument from [the polynomial prefix proof](polynomial-prefix-reconstruction.md#a-quantitative-euler-source-estimate) therefore gives

\[
\begin{aligned}
&\sup_{\substack{|p|\leq P_0\\|m|\leq T_0N}}
\left\|\Theta_a\!\left(\frac p{v_aN}\right)^mq-e^{ipm/N}q\right\|\\
&\qquad\leq C_{P_0,T_0}\left[\|J^F\|_{\rm fiber,\infty}
 +\frac{nc^2}{a^2N}+N^{-1}\right].
\end{aligned}
\]

The primitive term from (18) is at most $CR^{-3/10}$. Equations (19)–(20) prove

\[
\boxed{
\sup_{\substack{|p|\leq P_0\\|m|\leq T_0N}}
\left\|\Theta_a\!\left(\frac p{v_aN}\right)^mq-e^{ipm/N}q\right\|
\leq C_{P_0,T_0}[R^{-1/10}+N^{-1}].
}
\tag{21}
\]

The Ward identity and variance saturation already proved in the prefix argument now give, with $L_{a,N}=\operatorname{round}(4\chi_aN)$,

\[
\boxed{
\frac{\|Q_{a,N}-M_{L_{a,N}}\|_2^2}{\chi_aN}\longrightarrow0,
\qquad
\frac{\langle K_N,\mathcal E_{a,N}^{L_{a,N}}K_N\rangle}{\chi_aN}\longrightarrow0.
}
\tag{22}
\]

The associated Schwartz-packet reconstruction includes the component outside the physical one-spin space. A common trace-preserving physical time evolution preserves this reconstruction error. The theorem supplies no comparison of two different Hamiltonian evolutions; the remaining quantum-to-classical dynamical estimate is separate.
