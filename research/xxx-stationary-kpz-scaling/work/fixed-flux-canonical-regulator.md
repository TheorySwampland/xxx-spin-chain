# A single-sector regulator for the fixed-flux source

Date: 2026-11-01. Status: exact canonical-state comparison and positive spectral reduction, not independently reviewed. No numerical computation was performed.

The fixed-flux source can be evaluated in the single total-magnetization-zero sector of a growing even ring. If the ring is larger than the observation light cone by a diverging factor, its normalized current-difference variance converges to the full tracial variance used in the input. The proof supplies an explicit local density bound of order the observed volume divided by the ring volume. It does not replace the input ensemble by a fixed finite-volume canonical ensemble without controlling the limit.

Combined with [the positive curvature reduction](fixed-flux-curvature.md) and [the determinant source](fixed-flux-form-factor.md), this removes the sum over magnetization sectors and the finite-ring zero-momentum contribution. The remaining positive form-factor sum within the half-filled sector has not been evaluated asymptotically.

## Exact local canonical density

Let $m\geq4$ be even, put $q_x=\sigma_x^z$, and let $P_0$ project onto $Q_{\rm tot}=\sum_{x=1}^m q_x=0$. Write

\[
\tau_{m,0}(O)=\frac{\operatorname{Tr}(P_0O)}{d_0},
\qquad d_0=\binom m{m/2}.
\tag{1}
\]

For a set $\Lambda$ of $\ell$ sites, let $D_{m,\ell}$ be its reduced density relative to normalized product trace. It is diagonal in the $q$ basis. Its Pauli expansion is

\[
D_{m,\ell}=\sum_{A\subset\Lambda}c_{|A|}\prod_{x\in A}q_x,
\qquad c_0=1,
\]

\[
\boxed{
c_{2j+1}=0,
\qquad
c_{2j}=(-1)^j\frac{\binom{m/2}{j}}{\binom m{2j}}
=(-1)^j\frac{(2j-1)!!}{(m-1)(m-3)\cdots(m-2j+1)}.
}
\tag{2}
\]

Indeed every configuration in the sector has $m/2$ spins of each sign, so $\prod_{x=1}^m(1+tq_x)=(1-t^2)^{m/2}$. Comparing coefficients and using exchangeability proves (2).

The Pauli monomials are orthonormal in the local product trace. For $\ell<m/2$, put $a=\ell/(m-\ell)<1$. Every denominator factor in (2), for $2j\leq\ell$, is at least $m-\ell$. Therefore

\[
\begin{aligned}
\|D_{m,\ell}-I\|_2^2
&=\sum_{j=1}^{\lfloor\ell/2\rfloor}\binom\ell{2j}c_{2j}^2\\
&\leq\sum_{j\geq1}\frac{\binom{2j}{j}}{4^j}a^{2j}
=\frac1{\sqrt{1-a^2}}-1.
\end{aligned}
\tag{3}
\]

In particular, for $\ell\leq m/3$,

\[
\boxed{
\|D_{m,\ell}-I\|_2\leq C\frac\ell m,
\qquad
|\tau_{m,0}(O)-\tau_m(O)|
\leq C\frac\ell m\|O\|_{2,\tau_m}
}
\tag{4}
\]

for every operator supported in $\Lambda$. The second inequality is tracial Cauchy–Schwarz. It applies to noncommuting and complex operators; diagonality is used only to calculate the reduced density.

The estimate has no factor involving the local Hilbert-space dimension. Its leading order is quadratic in $\ell/m$ before taking the square root, rather than the order obtained by comparing probabilities of individual spin configurations.

## Uniform interval moments and counting curvature

For $Q_n=\sum_{x=1}^nq_x$, $0\leq n\leq m$, equation (2) gives

\[
\boxed{
\tau_{m,0}(Q_n^2)=\frac{n(m-n)}{m-1}.
}
\tag{5}
\]

Its fourth moment is

\[
\begin{aligned}
\tau_{m,0}(Q_n^4)
={}&3n^2-2n
-\frac{2n(n-1)(3n-4)}{m-1}\\
&+\frac{3n(n-1)(n-2)(n-3)}{(m-1)(m-3)}
\leq3n^2-2n.
\end{aligned}
\tag{6}
\]

The equality follows by grouping the four site indices by multiplicity and using $c_2,c_4$. For $n\geq4$, the positive final term is at most the magnitude of the preceding negative term because $n\leq m$; the cases $n<4$ follow directly. Thus the bound is valid throughout the stated range.

Fix any nonzero flux $\phi\notin\pi\mathbb Z$ and use $H_\phi$ from [the fixed-flux source](fixed-flux-source.md). It commutes with $P_0$. Both the finite dynamics and the counting unitary $D_I(\eta)=e^{i\eta Q_I}$ act inside this sector. Consequently

\[
\chi_{m,0;n}(\eta,t)
=\tau_{m,0}\!\left[e^{itH_\phi}D_I(\eta)e^{-itH_\phi}D_I(\eta)^*\right]
\tag{7}
\]

has a positive two-measurement counting law whose two marginals are the hypergeometric law of $Q_n$. This is a trace inside the sector, so the positivity argument does not require $H_\phi$ to be real or reflection invariant.

Let $B_I^{m,\phi}(t)=Q_I-e^{itH_\phi}Q_Ie^{-itH_\phi}$. The cosine remainder and (6) give the same useful real-field curvature bound as in the full trace:

\[
\boxed{
0\leq\frac{\tau_{m,0}[(B_I^{m,\phi}(t))^2]}L
-\frac{2[1-\operatorname{Re}\chi_{m,0;n}(\theta/\sqrt L,t)]}{\theta^2}
\leq4\theta^2(n/L)^2.
}
\tag{8}
\]

Indeed the transferred variable obeys $\mathbb E(r-s)^4\leq16\tau_{m,0}(Q_n^4)\leq48n^2$. No assertion of a Gaussian counting law is involved.

## Transfer on a growing observation time

Let $L(t)=a t^{2/3}$ with fixed $a>0$, and take an even ring length satisfying

\[
\boxed{m(t)/t\longrightarrow\infty.}
\tag{9}
\]

Place every counted interval of length $n\leq RL(t)$ away from the twisted wrap bond. Then

\[
\boxed{
\sup_{0\leq n\leq RL(t)}
\left|
\frac{\tau_{m(t),0}[(B_I^{m(t),\phi}(t))^2]}{L(t)}
-\frac{\tau[B_n(t)^2]}{L(t)}
\right|\longrightarrow0.
}
\tag{10}
\]

Here the second term is the thermodynamic full-trace quantity in [the anchored profile criterion](anchored-current-profile.md). All bounds are uniform in the fixed flux.

To prove (10), choose an interval $\Lambda_t$ containing the source and its propagation cone, with an additional buffer $b(t)=c\log(e+t)$. Its length is

\[
\ell_t\leq n+2v t+2b(t)+C=O_R(t).
\]

It lies strictly inside the ring for large $t$ by (9). Let $E_{\Lambda_t}$ be the product-trace conditional expectation and put $B_\Lambda=E_{\Lambda_t}B_I^{m,\phi}(t)$. The integrated two-seam current representation and locality give

\[
\|B_I^{m,\phi}(t)-B_\Lambda\|_\infty
\leq C(1+t)e^{-\mu b(t)}.
\tag{11}
\]

Taking $c$ large makes the error from replacing $B^2/L$ by $B_\Lambda^2/L$ tend to zero in either state. For example, $\|B\|_\infty,\|B_\Lambda\|_\infty\leq2n$ bounds that error by $4(n/L)$ times the right side of (11).

The local squared source has a uniformly bounded tracial Hilbert norm. Conditional-expectation contraction and tracial time isometry imply

\[
\left\|\frac{B_\Lambda^2}{L}\right\|_{2,\tau_m}
=\frac{\|B_\Lambda\|_{4,\tau_m}^2}{L}
\leq\frac{4\|Q_n\|_{4,\tau_m}^2}{L}
\leq4\sqrt3\frac nL.
\tag{12}
\]

Apply (4) to this operator. The state-comparison error is at most $C_R\ell_t/m(t)=O_R(t/m(t))$. Finally the remote-boundary curvature bound in the fixed-flux note identifies the finite full-trace variance with the thermodynamic variance. The boundary is farther than the propagation cone by a diverging margin, so this last error also vanishes. This proves (10).

The same local-density argument applies directly to the bounded real-field echo. Localize its two-seam cocycle, whose norm is one, and use (4). For real $\theta$ in a fixed compact set,

\[
\sup_{n\leq RL(t)}
\left|
\chi_{m(t),0;n}(\theta/\sqrt{L(t)},t)
-\chi_n(\theta/\sqrt{L(t)},t)
\right|\longrightarrow0.
\tag{13}
\]

Thus either the direct anchored variance or its bounded small-field source can be studied in one canonical sector with the controlled order of limits (9). A choice $m(t)$ of order $t\log(e+t)$ is sufficient.

## One-sector positive spectral measure

Use the complete joint projectors of the fixed-flux transfer algebra restricted to $Q_{\rm tot}=0$. There are exactly $d_0$ of them. Write

\[
H_\phi P_\alpha=E_\alpha P_\alpha,
\qquad A_\phi P_\alpha=a_\alpha P_\alpha,
\qquad a_\alpha^m=1.
\]

For a pair of normalized joint eigenvectors put

\[
w_{\alpha\gamma}^{(0)}
=d_0^{-1}|\langle\alpha|q_1|\gamma\rangle|^2,
\quad e^{ik_{\alpha\gamma}}=a_\alpha/a_\gamma,
\quad\omega_{\alpha\gamma}=E_\alpha-E_\gamma.
\tag{14}
\]

The weights are positive and sum to one. Translation covariance and the static canonical covariance give the exact momentum marginal

\[
\boxed{
\sum_{\alpha,\gamma:\,k_{\alpha\gamma}=k}
w_{\alpha\gamma}^{(0)}
=\begin{cases}
0,&k=0,\\
1/(m-1),&k\in(2\pi/m)\mathbb Z\setminus2\pi\mathbb Z.
\end{cases}
}
\tag{15}
\]

Indeed its discrete Fourier transform is $\tau_{m,0}(q_{1+x}q_1)$, equal to one at $x=0$ and $-1/(m-1)$ at every other site. The zero-momentum weight vanishes exactly, consistently with $Q_{\rm tot}=0$. This does not remove possible zero-energy pairs at nonzero momentum.

For $D_n(k)=\sum_{x=0}^{n-1}e^{ikx}$ define the positive density contribution

\[
\mathcal C_{m,0;n,L}(z)
=\frac1L\sum_{\alpha,\gamma}
w_{\alpha\gamma}^{(0)}|D_n(k_{\alpha\gamma})|^2
\frac{z^2}{z^2+\omega_{\alpha\gamma}^2}.
\tag{16}
\]

The exact Laplace curvature is

\[
\boxed{
z\int_0^\infty e^{-zt}
\frac{\tau_{m,0}[(B_I^{m,\phi}(t))^2]}L\,dt
=\frac{2n(m-n)}{L(m-1)}-2\mathcal C_{m,0;n,L}(z).
}
\tag{17}
\]

Only half-filled form factors occur. Their regular Bethe charts admit the column-replacement determinant of the companion note; singular charts retain the finite-volume projector continuation specified there.

There is a uniform compact spectral cutoff. If $n/L\leq R$ and $mK/(2\pi L)\geq1$, retain in (16) only pairs with $0<|k|\leq K/L$ and $|\omega|\leq\Omega z$, using $k\in[-\pi,\pi]$. Call the resulting sum $\mathcal C^{K,\Omega}$. Then

\[
\boxed{
0\leq\mathcal C_{m,0;n,L}(z)-\mathcal C^{K,\Omega}_{m,0;n,L}(z)
\leq\frac m{m-1}
\left[\frac{2\pi}{K}+\frac R{1+\Omega^2}\right].
}
\tag{18}
\]

For the momentum tail use $|D_n(k)|\leq\pi/|k|$, (15), and the elementary sum of $\ell^{-2}$ on the discrete momentum grid. For the frequency tail use $z^2/(z^2+\omega^2)\leq(1+\Omega^2)^{-1}$ and the exact static sum $\sum w^{(0)}|D_n|^2=n(m-n)/(m-1)$. The cutoff is applied to the complementary density term in (17); the variance's multiplier $\omega^2/(z^2+\omega^2)$ does not itself suppress high frequencies.

## A single canonical box for the scaled Laplace target

Put $L=\varepsilon^{-1}$ and $z=\zeta\varepsilon^{3/2}$, with fixed $\zeta>0$. One sufficient choice is

\[
T_\varepsilon=\varepsilon^{-3/2}\log(1/\varepsilon),
\qquad
m_\varepsilon\asymp\varepsilon^{-3/2}\log^2(1/\varepsilon),
\tag{19}
\]

with even $m_\varepsilon$, and a local propagation buffer of order $\log(1/\varepsilon)$. For $t\leq T_\varepsilon$ the local source occupies $O_R(T_\varepsilon)$ sites, so (4) and (12) give state-comparison error $O_R(1/\log(1/\varepsilon))$. The locality error tends to zero after choosing the buffer coefficient sufficiently large. For $t>T_\varepsilon$, both normalized variances are bounded by a constant times $R$, using (5) and time isometry; their Laplace tails are $O_R(\varepsilon^\zeta)$.

Consequently the single-sector finite-ring expression (17), on (19), has the same limit as the actual thermodynamic scaled Laplace curvature, uniformly over $n\leq RL$. The static term tends to $2n/L$, and (18) then reduces its dynamical part to positive half-filled form factors in a compact scaled momentum-frequency window, with an error made arbitrarily small by $K,\Omega\to\infty$.

This is a controlled reduction of the source and the ensemble. It does not evaluate the retained low-frequency determinant sum, justify a fixed-excitation truncation at half filling, or establish a KPZ limit. In particular, the canonical regulator works because the containing box is enlarged beyond the time cone; it gives no unrestricted exchange of the canonical, thermodynamic, and long-time limits.
