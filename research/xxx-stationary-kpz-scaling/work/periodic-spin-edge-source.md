# Adjacent-spin source weight and descendant resummation

Date: 2026-11-01. Status: exact representation-theoretic resummation, uniform family exclusion and a compact-window lower bound, not independently reviewed. No numerical computation was performed.

The positive half-filled source has a controlled simplification at the periodic boundary condition. Only adjacent total-spin sectors contribute. Their source-weighted edge label has an exact finite-volume law converging to a Rayleigh law on the scale $\sqrt m$, independently of spatial momentum. This excludes small-spin and near-ferromagnetic families uniformly in the positive energy window. Summing the magnetic descendants leaves highest-weight transverse form factors, whose remaining Clebsch–Gordan prefactor can be replaced by one with a uniform $O(m^{-1/2})$ error.

There is also an actual lower bound inside the compact energy window: a typical total-spin strip contributes at least a constant times $n^2z/L$. For $n\asymp L$ and $z\asymp L^{-3/2}$, this is of order $L^{-1/2}$. The certified contribution comes from $|k|\asymp z\ll L^{-1}$; it does not establish an order-one KPZ contribution at $|k|\asymp L^{-1}$.

## Periodic canonical source

Let $m=2N\geq4$, use the periodic XXX Hamiltonian $H=\sum_j\boldsymbol S_j\cdot\boldsymbol S_{j+1}$, and restrict the trace to $J^z=0$, where $\boldsymbol J=\sum_j\boldsymbol S_j$. Write

\[
D_0=\binom mN,\qquad q_j=\sigma_j^z,\qquad
B_{m,n}=\frac{n(m-n)}{m-1}.
\tag{1}
\]

The [canonical comparison](fixed-flux-canonical-regulator.md) applies also with zero boundary flux: its local-density and remote-boundary estimates are uniform in the flux and do not use a Bethe chart. Thus the periodic complete-source expression has the same thermodynamic limit on the established enlarged canonical boxes. No termwise zero-flux limit of a singular Bethe-root formula is needed below.

Choose a joint energy-momentum basis $|S,a,M\rangle$ adapted to total spin, with $a=1,\ldots,d_m(S)$ and

\[
d_m(S)=\binom m{N-S}-\binom m{N-S-1},
\qquad 0\leq S\leq N.
\tag{2}
\]

Lowering within a multiplet preserves its energy and momentum. Let $P_S$ be the projector onto its $M=0$ multiplicity space. The positive source is

\[
\mathcal C_F
=\frac1{D_0L}\sum_{\alpha,\gamma\in\{M=0\}}
|(q_1)_{\alpha\gamma}|^2|D_n(k_{\alpha\gamma})|^2
F(k_{\alpha\gamma},\omega_{\alpha\gamma}),
\tag{3}
\]

where $D_n(k)=\sum_{j=0}^{n-1}e^{ikj}$ and $0\leq F\leq1$. The intended compact source uses

\[
F(k,\omega)=\mathbf1_{0<|k|\leq K/L}
\mathbf1_{|\omega|\leq\Omega z}\frac{z^2}{z^2+\omega^2}.
\tag{4}
\]

The normalization and its relation to the Laplace curvature are those of [the positive curvature calculation](fixed-flux-curvature.md). Formula (3) remains well defined with complete spectral projectors in the presence of energy degeneracies.

## Exact adjacent-spin weight

The local Pauli vector is a global spin-one tensor. It connects only $S'=S,S\pm1$, while its $z$ component within the same spin has the Clebsch–Gordan factor proportional to $M$. Therefore

\[
\boxed{P_Sq_jP_S=0\quad\text{on }M=0,}
\tag{5}
\]

and every source pair belongs to one edge $S\leftrightarrow S+1$.

Remove site one and couple its spin $1/2$ to the remaining spin $J_{m rest}$. A transition between total spins $S$ and $S+1$ requires $J_{m rest}=S+1/2$. At total magnetization zero, the two coupled states have coefficients $1/\sqrt2$ and $\pm1/\sqrt2$ in the site-up/site-down basis. Acting with $q_1$ interchanges them with unit modulus. Thus the complete directed edge strength is exactly

\[
\boxed{
e_m(S):=\operatorname{Tr}_{M=0}(P_Sq_1P_{S+1}q_1)
=d_{m-1}(S+1/2)
=\binom{m-1}{N-S-1}-\binom{m-1}{N-S-2}.
}
\tag{6}
\]

There is no Hamiltonian assumption in this trace identity beyond its total-spin symmetry. The branching identity $d_m(S)=e_m(S-1)+e_m(S)$ makes the conditional upward/downward source probabilities explicit:

\[
\frac{e_m(S)}{d_m(S)}
=\frac{(S+1)(N-S)}{N(2S+1)},
\qquad
\frac{e_m(S-1)}{d_m(S)}
=\frac{S(N+S+1)}{N(2S+1)}.
\tag{7}
\]

Define the probability of an unordered edge, counting both spectral directions, by

\[
\boxed{\rho_m(S)=\frac{2e_m(S)}{D_0},
\qquad 0\leq S<N,\qquad\sum_S\rho_m(S)=1.}
\tag{8}
\]

This is a source-weighted law in the canonical sector. It is different from the full-trace spin-radius distribution in [the giant static law](giant-static-law.md), and the label $S$ is not being identified with one Bethe string.

## Momentum and edge weights factor exactly

Set $a_S=e_m(S)/D_0$ and consider the directed static kernel

\[
K_S(x)=D_0^{-1}\operatorname{Tr}_{M=0}
(P_Sq_{1+x}P_{S+1}q_1).
\]

Both spin projectors commute with every site permutation. All $x\ne0$ therefore give the same value. Their sum with $x=0$ is zero because $\sum_jq_j=0$ on this sector. Consequently

\[
\boxed{
K_S(0)=a_S,
\qquad K_S(x)=-\frac{a_S}{m-1}\quad(x\ne0).
}
\tag{9}
\]

Discrete Fourier inversion proves that the directed edge has spectral weight $a_S/(m-1)$ at every nonzero momentum and zero weight at $k=0$. Counting both directions gives the exact joint marginal

\[
\boxed{
\text{source weight at }(S,k)
=\frac{\rho_m(S)}{m-1},\qquad k\ne0.
}
\tag{10}
\]

In particular the interval source on an edge has total squared weight $\rho_m(S)B_{m,n}$. For any edge family $\mathcal E$ and any filter in (3),

\[
\boxed{
0\leq\mathcal C_{F,\mathcal E}
\leq\frac{B_{m,n}}L\sum_{S\in\mathcal E}\rho_m(S).
}
\tag{11}
\]

The bound has no factor $L$ lost from estimating the interval source by its operator norm. It is uniform in the energy window, the momentum window, the Laplace parameter and the eigenstate multiplicity.

## Rayleigh law and actual family exclusion

Telescoping (6) gives an exact edge tail for $0\leq s\leq N$:

\[
\boxed{
R_m(s):=\sum_{S\geq s}\rho_m(S)
=\left(1-\frac{2s}{m}\right)
\frac{\binom m{N-s}}{\binom mN}
=\left(1-\frac{2s}{m}\right)
\prod_{j=1}^s\frac{N-j+1}{N+j}.
}
\tag{12}
\]

For $s=\lfloor u\sqrt m\rfloor$ at fixed $u\geq0$, expanding the logarithm of this product gives

\[
R_m(\lfloor u\sqrt m\rfloor)\longrightarrow e^{-2u^2}.
\tag{13}
\]

Thus $S/\sqrt m$ has limiting density $4u e^{-2u^2}$ on $u>0$. Two finite-volume inequalities are useful:

\[
\boxed{
R_m(s)\leq e^{-2s^2/(m+1)},
\qquad
1-R_m(s)\leq\frac{2s(s+1)}m.
}
\tag{14}
\]

For the first, write each product ratio as $(1-x_j)/(1+x_j)$ with $x_j=(2j-1)/(m+1)$ and use $\log[(1-x)/(1+x)]\leq-2x$. For the second, use the product inequality $\prod(1-y_j)\geq1-\sum y_j$ and $\sum_{j=1}^s(2j-1)/(N+j)\leq2s^2/m$.

Combining (11) and (14), with $n/L\leq R$, proves that all edges with $S<s_-$ or $S\geq s_+$ contribute at most

\[
\boxed{
R\left[\frac{2s_-(s_-+1)}m
+e^{-2s_+^2/(m+1)}\right].
}
\tag{15}
\]

In particular, $S=o(\sqrt m)$ contributes vanishing weight, and $S/\sqrt m\to\infty$ contributes vanishing weight. These statements hold for the actual compact low-frequency sum (4), without assumptions about its energy distribution.

Near-ferromagnetic states are much more strongly suppressed even when all their magnetic descendants are retained. If a multiplet has at most a fixed $r$ highest-weight down spins, then $S\geq N-r$. Every source pair touching such a multiplet belongs to an edge with $S\geq N-r-1$. Its total edge probability is

\[
R_m(N-r-1)=\frac{2\binom{m-1}{r}}{D_0}
=O_r(m^{r+1/2}2^{-m}).
\tag{16}
\]

Equation (11) makes its normalized compact-window contribution exponentially small. A broader cardinality bound holds without total-spin symmetry: a family of $d$ canonical eigenstates has row weight at most $d\|Q_n\|^2/(D_0L)\leq dn^2/(D_0L)$. Thus any truncation retaining only polynomially many states is also exponentially negligible on the established polynomial-size canonical boxes.

## Magnetic descendants can be summed and their prefactor removed

Let $\sigma^+=(\sigma^x+i\sigma^y)/2$. The spin-one coupling coefficient gives, with phases fixed consistently within each multiplet,

\[
\boxed{
|\langle S+1,b,0|q_1|S,a,0\rangle|^2
=c_S
|\langle S+1,b,S+1|\sigma_1^+|S,a,S\rangle|^2,
\qquad c_S=\frac{2(S+1)}{2S+1}.
}
\tag{17}
\]

Indeed the $q^z$ Clebsch–Gordan coefficient is $\sqrt{(S+1)/(2S+1)}$, while the highest-weight spherical raising coefficient is one and $q^+=2\sigma^+$ introduces the factor two in the squared ratio. For the two-site singlet-to-triplet transition, (17) gives $1=2\cdot(1/2)$, fixing the Pauli normalization.

For filters even under $(k,\omega)\mapsto(-k,-\omega)$, including (4), the two directions of each edge give

\[
\boxed{
\mathcal C_F=\frac2{D_0L}
\sum_{S=0}^{N-1}c_S\sum_{a,b}
|\langle S+1,b,S+1|\sigma_1^+|S,a,S\rangle|^2
|D_n(k_{ba})|^2F(k_{ba},E_{S+1,b}-E_{S,a}).
}
\tag{18}
\]

Only highest-weight transverse form factors remain; no roots at infinity representing individual magnetic descendants are required. A regular Bethe chart may evaluate these amplitudes, while complete projectors retain any singular-chart contribution.

Let $\mathcal C_F^{\rm flat}$ denote (18) with $c_S$ replaced by one. Since $(c_S-1)/c_S=1/[2(S+1)]$, positivity and (11) give an exact uniform error bound. The necessary edge average has a closed form:

\[
\sum_S\frac{\rho_m(S)}{S+1}
=\frac2m\left(\frac{2^m}{D_0}-1\right).
\]

To see this, put $r=N-S-1$ in (6); then $\rho_m(S)/(S+1)=4\binom mr/(mD_0)$ and sum $0\leq r<N$. Hence

\[
\boxed{
0\leq\mathcal C_F-\mathcal C_F^{\rm flat}
\leq\frac{B_{m,n}}{Lm}\left(\frac{2^m}{D_0}-1\right)
=O_R(m^{-1/2})
}
\tag{19}
\]

when $n/L\leq R$. The leading factor in parentheses divided by $m$ is $\sqrt{\pi/(2m)}+O(m^{-1})$. This is a controlled asymptotic simplification of the positive sum, uniform even when its energy window shrinks.

## The first two energy moments on each edge

For a directed transition $S\to S+1$ at nonzero momentum, normalize its positive frequency measure to mass one, using the mass $a_S/(m-1)$ from (9). With $\omega=E_{S+1,b}-E_{S,a}$, its first two moments are

\[
\boxed{
\mathbb E_{S,k}\omega
=\frac{2(S+1)}m(1-\cos k),
}
\tag{20}
\]

\[
\boxed{
\mathbb E_{S,k}\omega^2
=(1-\cos k)
\left[1+
\frac{2m-4(S+1)^2}{m(m-2)}\cos k\right].
}
\tag{21}
\]

The reverse direction has the opposite first moment and the same second moment. These are moment identities, not narrow-line approximations.

Here is a derivation using only permutation symmetry and continuity. Write the Pauli current $J_{ab}=(\sigma_a^x\sigma_b^y-\sigma_a^y\sigma_b^x)/2$. Then

\[
[\boldsymbol J^2,q_1]=2i\sum_{b\ne1}J_{1b}.
\tag{22}
\]

The complete-graph exchange Hamiltonian is $\boldsymbol J^2/2$ plus a scalar. Its directed energy difference is $S+1$. All $m-1$ bonds incident to the source have equal first-moment contribution by permutation symmetry; only two occur in the chain Hamiltonian. The spatial first-moment kernel consequently has onsite value $2a_S(S+1)/(m-1)$. It vanishes away from the source and its two neighbors, because the tested spin then commutes with the bond swap under the trace. Each neighbor value is $-a_S(S+1)/(m-1)$, since the sum of the two spins on that bond commutes with the swap. Discrete Fourier transformation and division by $a_S/(m-1)$ give (20).

For the second moment put

\[
A_S=D_0^{-1}\operatorname{Tr}(P_SJ_{12}P_{S+1}J_{12}),
\quad
B_S=D_0^{-1}\operatorname{Tr}(P_SJ_{12}P_{S+1}J_{23}).
\]

Since $J_{12}=(i/2)(q_1-q_2)P_{12}$ and the spin projectors commute with the swap $P_{12}$, equation (9) gives

\[
A_S=\frac{a_Sm}{2(m-1)}.
\]

Disjoint current bonds have zero covariance: swap the two endpoints of one bond. The corresponding shared-source covariance of $J_{12}$ and $J_{13}$ equals $-B_S$, by swapping sites one and two. Taking the squared directed norm of (22), whose Casimir difference has modulus $2(S+1)$, now gives

\[
(m-1)A_S-(m-1)(m-2)B_S=(S+1)^2a_S.
\]

Thus

\[
B_S=\frac{a_S[m/2-(S+1)^2]}{(m-1)(m-2)}.
\]

Its reality follows also by reversing the three sites. The current momentum weight is $[A_S+2B_S\cos k]/m$. Multiplying by the continuity factor $|1-e^{ik}|^2$ and dividing by $a_S/(m-1)$ proves (21).

For $a\sqrt m\leq S<b\sqrt m$ with fixed $0<a<b<\infty$, equation (21) is uniformly

\[
\mathbb E_{S,k}\omega^2=(1-\cos k)[1+O_b(m^{-1})].
\tag{23}
\]

The $k^2$ frequency cost therefore survives in the typical source-bearing strip. At the ferromagnetic edge $S=N-1$, instead, (20)–(21) have zero frequency variance and $\omega=1-\cos k$, the one-magnon dispersion. More generally, making this second-moment certificate as small as $O(k^3)$ requires $N-(S+1)=O(m|k|)$. At $k\asymp L^{-1}$ that confines the label to $O(m/L)$ magnons from the ferromagnetic edge. Its edge probability is $\exp[-m\log2+o(m)]$ by (12). The narrow magnon edge cannot supply thermal hydrodynamic source mass.

## A positive lower bound inside the compact window

Fix $0<a<b<\infty$ and retain the edge strip $a\sqrt m\leq S<b\sqrt m$. Assume

\[
n\sim uL,\quad u>0,\qquad
z=\zeta L^{-3/2},\quad\zeta>0,\qquad mz\to\infty,
\]

as on the canonical boxes already constructed. Let $K,\Omega>0$ be fixed in (4). Chebyshev's inequality and (23) give

\[
\mathbb P_{S,k}(|\omega|\leq\Omega z)
\geq\left[1-
\frac{(1-\cos k)[1+O_b(m^{-1})]}{\Omega^2z^2}\right]_+.
\tag{24}
\]

On this frequency interval the Lorentzian is at least $(1+\Omega^2)^{-1}$. For $|k|=O(z)$, one also has $|D_n(k)|^2=n^2[1+o(1)]$, because $nz\to0$, and these momenta lie inside $|k|\leq K/L$. The momentum mesh becomes fine on the $z$ scale because $mz\to\infty$.

Use the exact edge-momentum factorization (10), sum (24), and pass to the one-dimensional Riemann integral with $k=zx$. The integral of $[1-x^2/(2\Omega^2)]_+$ over the real line is $4\sqrt2\Omega/3$. Equations (12)–(13) therefore give the actual compact-window lower bound

\[
\boxed{
\liminf
\frac{L}{n^2z}\,
\mathcal C_{F,\{a\sqrt m\leq S<b\sqrt m\}}
\geq
\frac{2\sqrt2\Omega}{3\pi(1+\Omega^2)}
\left(e^{-2a^2}-e^{-2b^2}\right)>0.
}
\tag{25}
\]

The joint limit here is the stated $m,L,n,z$ scaling, and the source uses the actual compact filter (4). This proves a contribution of order at least $L^{-1/2}$ from typical total-spin edges. Its certified momenta are $k\asymp z$, not the full $k\asymp L^{-1}$ range needed for an order-one scaling profile.

Equations (15), (19) and (25) are asymptotic controls on the positive sum: they exclude negligible spin families, remove a descendant prefactor with a uniform error, and provide a polynomial lower bound in the retained energy window. They do not evaluate the highest-weight energy-resolved form factors at typical spin and $k\asymp L^{-1}$, or establish the KPZ profile.
