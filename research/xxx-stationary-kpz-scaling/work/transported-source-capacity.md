# Exact spin capacity of the transported-axis spectral span

Date: 2026-11-01. Status: analytic finite-volume projection formula and asymptotic, not independently reviewed. No numerical computation was performed.

The transported-axis fields used in [the norming-source calculation](thermodynamic-norming-source.md) have an exactly diagonalizable Gram matrix when the real spectral line is parametrized by its unitary angle. Their complete linear span retains total spin exactly, but its optimal squared projection of a fixed local spin tends to zero as $L^{-1/2}$. This optimization permits arbitrary volume-dependent spectral coefficients; it is stronger than the divergence of the norm of one fixed smooth spectral integral. Macroscopic spin packets have a different limit: their retained covariance is an explicit integral operator, rather than zero.

This is a restriction on a specified family of static spin-resolvent trials. It does not exclude nonlinear functions of the monodromy, matrix norming data, transported fields at different cuts used jointly, or the KPZ profile itself.

## Spectral angle and transported field

Let $n_0,\ldots,n_{L-1}$ be independent uniform unit vectors, set $S_j=n_j\cdot\sigma$, and define

\[
C_\theta(n)=\cos(\theta/2)I-i\sin(\theta/2)n\cdot\sigma,
\qquad
U_j(\theta)=C_\theta(n_{j-1})\cdots C_\theta(n_0),
\]

\[
X_j(\theta)\cdot\sigma=U_j(\theta)^\dagger S_jU_j(\theta),
\qquad
Y_L(\theta)=\sum_{j=0}^{L-1}X_j(\theta).
\tag{1}
\]

The angle is $2\pi$-periodic in these adjoint variables. It is related to the real Potapov spectral parameter by $\theta=\pi-2\arctan\lambda$. In particular $Y_L(0)=\sum_j n_j$ is total spin. Every coordinate of $Y_L$ is a trigonometric polynomial of degree at most $L-1$.

Use the complex Hilbert space of square-integrable observables with inner product $\langle A,B\rangle=\mathbb E[\overline A B]$. The exact covariance from the norming-source note becomes

\[
\mathbb E[Y_L^\alpha(\theta)Y_L^\beta(\phi)]
=\frac{\delta_{\alpha\beta}}3
\sum_{j=0}^{L-1}\rho(\theta-\phi)^j,
\qquad
\rho(\theta)=\frac{1+2\cos\theta}{3}.
\tag{2}
\]

For clarity, there is also an elementary physical-source identity:

\[
\boxed{
\mathbb E[n_j^\alpha Y_L^\beta(\theta)]
=\frac{\delta_{\alpha\beta}}3\rho(\theta)^j.
}
\tag{3}
\]

Only $X_j$ contributes. For $r<j$, $X_r$ is independent of the centered spin $n_j$; for $r>j$, conditional integration of the last fresh spin $n_r$ annihilates $X_r$. At $r=j$, average $n_j^\alpha n_j^\gamma=\delta_{\alpha\gamma}/3$ and then average the past adjoint rotation. One rotation about a uniform axis has mean $\rho(\theta)I_3$, and independence gives its $j$th power. This proves (3) without evaluating a field at a random spectral pole.

## Fourier diagonalization

Let $p_j(m)$ be the probability that the integer random walk with independent steps $-1,0,1$, each of probability $1/3$, is at $m$ after $j$ steps. This walk is only an exact device for the static coefficients; it is not a proposed physical time process. Thus

\[
\rho(\theta)^j=\sum_{m=-j}^{j}p_j(m)e^{im\theta},
\qquad
G_L(m)=\sum_{j=0}^{L-1}p_j(m).
\tag{4}
\]

Define the axial Fourier observables

\[
B_{L,m}=\frac1{2\pi}\int_0^{2\pi}
e^{-im\theta}Y_L^z(\theta)\,d\theta,
\qquad |m|\leq L-1.
\tag{5}
\]

Equations (2)–(3) give

\[
\boxed{
\langle B_{L,m},B_{L,n}\rangle
=\frac{G_L(m)}3\delta_{mn},
\qquad
\langle n_j^z,B_{L,m}\rangle=\frac{p_j(m)}3.
}
\tag{6}
\]

Every $G_L(m)$ in this range is positive. The $B_{L,m}$ therefore form an orthogonal basis of

\[
\mathcal V_L=\operatorname{span}_{\mathbb C}
\{Y_L^z(\theta):0\leq\theta<2\pi\}.
\]

The same projection of an axial spin is obtained if the other two Cartesian components are added: their cross-covariances with it and with the axial span vanish by rotation invariance. Restricting the spectral angle to any open interval also gives the same finite-dimensional span, since a trigonometric polynomial vanishing on an open interval vanishes identically.

## Complete physical-spin compression

Let $P_L$ denote the orthogonal projection onto $\mathcal V_L$. Equation (6) gives the exact formula

\[
\boxed{
P_L n_j^z
=\sum_{m=-(L-1)}^{L-1}
\frac{p_j(m)}{G_L(m)}B_{L,m}.
}
\tag{7}
\]

Consequently its compression to the normalized physical one-spin basis $e_j=\sqrt3 n_j^z$ is

\[
\boxed{
K_L(j,\ell)=\langle e_j,P_Le_\ell\rangle
=\sum_m\frac{p_j(m)p_\ell(m)}{G_L(m)},
\quad 0\leq j,\ell<L.
}
\tag{8}
\]

This matrix is positive semidefinite, symmetric and entrywise nonnegative. Its rows sum to one:

\[
\sum_{\ell=0}^{L-1}K_L(j,\ell)
=\sum_m p_j(m)=1.
\tag{9}
\]

It is also a contraction, as the compression of an orthogonal projection. In particular the total-spin mode is retained exactly, consistently with $Y_L(0)=\sum_j n_j$.

For an arbitrary complex physical packet $N_h=\sum_{j=0}^{L-1}h_jn_j^z$,

\[
\boxed{
\|P_LN_h\|_2^2
=\frac13\sum_m
\frac{\left|\sum_jh_jp_j(m)\right|^2}{G_L(m)}.
}
\tag{10}
\]

This is the optimal static source capacity over the complete spectral span. It includes coefficients depending on $L$ and, at finite $L$, distributions in spectral angle. It does not assume that the filter is smooth, positive, or independent of volume.

Equation (8) also has a conditional-probability interpretation. Draw an age $J$ uniformly from $\{0,\ldots,L-1\}$ and then a walk endpoint $M$ with law $p_J$. The conditional law of $J$ given $M=m$ is $p_J(m)/G_L(m)$. The two conditional expectation maps between age and endpoint compose to $K_L$. This interpretation explains its stochastic normalization without assigning random-walk dynamics to the spins.

## Vanishing local capacity

For the first spin, $p_0(m)=\mathbf1_{m=0}$, so (7) reduces to

\[
\boxed{
P_Ln_0^z=\frac{B_{L,0}}{G_L(0)},
\qquad
\|P_Ln_0^z\|_2^2=\frac1{3G_L(0)}.
}
\tag{11}
\]

The coefficient asymptotic follows directly by a Laplace estimate of

\[
p_j(0)=\frac1{2\pi}\int_{-\pi}^{\pi}\rho(\theta)^j\,d\theta.
\]

Near zero, $\rho(\theta)=1-\theta^2/3+O(\theta^4)$; away from zero its absolute value is strictly smaller than one. Hence

\[
p_j(0)\sim\frac{\sqrt3}{2\sqrt{\pi j}},
\qquad
G_L(0)\sim\sqrt{\frac3\pi}\sqrt L,
\]

\[
\boxed{
\|P_Ln_0^z\|_2^2
\sim\frac{\sqrt\pi}{3\sqrt3}\,L^{-1/2}.
}
\tag{12}
\]

Equivalently, the maximal fraction of the local spin variance captured by any nonzero trial $A\in\mathcal V_L$ is

\[
\sup_{A\in\mathcal V_L\setminus\{0\}}
\frac{|\langle n_0^z,A\rangle|^2}
{\|n_0^z\|_2^2\|A\|_2^2}
=\frac1{G_L(0)}
\sim\sqrt{\frac\pi3}\,L^{-1/2}.
\tag{13}
\]

For each fixed depth $j$, the same argument gives $G_L(m)\sim\sqrt{3/\pi}\sqrt L$ for every $|m|\leq j$. Since $\sum_mp_j(m)^2=p_{2j}(0)$,

\[
\|P_Ln_j^z\|_2^2
\sim\frac{\sqrt\pi}{3\sqrt3}\,
p_{2j}(0)L^{-1/2}.
\tag{14}
\]

The depth is held fixed in (14). Macroscopic packets have the following separate limit.

## Macroscopic packet compression

For continuous $h:[0,1]\to\mathbb C$, put

\[
N_{L,h}=L^{-1/2}\sum_{j=0}^{L-1}h(j/L)n_j^z,
\qquad
g_u(y)=\sqrt{\frac3{4\pi u}}e^{-3y^2/(4u)},
\qquad
G(y)=\int_0^1g_u(y)\,du.
\tag{15}
\]

Here $u>0$, and $g_u$ is simply the scaling limit of the coefficients $p_j$. Equation (10) implies

\[
\boxed{
\lim_{L\to\infty}\|P_LN_{L,h}\|_2^2
=\frac13\int_{\mathbb R}
\frac{\left|\int_0^1h(u)g_u(y)\,du\right|^2}{G(y)}\,dy.
}
\tag{16}
\]

One can prove this limit directly from the Fourier integral for $p_j(m)$. The expansion of $\rho$ used above gives

\[
\sqrt L\,p_{\lfloor Lu\rfloor}(\lfloor\sqrt L y\rfloor)
\longrightarrow g_u(y)
\]

uniformly on compact $y$ sets and on $u$ intervals bounded away from zero. The elementary Fourier bound $p_j(m)\leq C(j+1)^{-1/2}$ controls the omitted $j<\varepsilon L$ contribution to $G_L(m)/\sqrt L$ by $C\sqrt\varepsilon$. Thus this denominator converges locally uniformly to the positive $G(y)$. First take $h$ supported away from zero and use Riemann sums on bounded $y$ sets. For the remaining walk endpoints, Cauchy–Schwarz in the $j$ sum bounds their contribution in (10) by

\[
\frac{\|h\|_\infty^2}{3L}
\sum_{j<L}\mathbb P(|M_j|>R\sqrt L)
\leq C\|h\|_\infty^2 e^{-cR^2},
\tag{17}
\]

where $M_j$ is the bounded-step walk in (4). Its exponential bound follows from the product moment-generating function, or the elementary bounded-increment exponential inequality. This supplies uniform tail control. Finally, removing $h$ on $[0,\varepsilon]$ changes the input squared norm by $O(\varepsilon)$; projection is a contraction. This proves (16) for every continuous $h$.

The limit is the quadratic form of the positive symmetric kernel

\[
\mathsf K(u,v)=\int_{\mathbb R}
\frac{g_u(y)g_v(y)}{G(y)}\,dy,
\qquad 0<u,v\leq1.
\tag{18}
\]

It extends as a contraction on $L^2([0,1])$, and its rows integrate to one. Indeed, draw $U$ uniformly in $[0,1]$ and then $Y$ with conditional density $g_U(y)$. Equation (16), multiplied by three, is $\mathbb E|\mathbb E[h(U)\mid Y]|^2$. Since all the conditional densities are strictly positive, equality with $\int_0^1|h|^2$ holds only for constant $h$ up to null sets. Nonconstant macroscopic packets therefore lose a strictly positive fraction of their norm in this projection, while the retained form need not vanish.

Equations (16)–(18) distinguish a fixed local source from a spin packet spread across the whole segment. They are static source formulas. The Gaussian function $g_u$ describes spectral Gram coefficients, not the temporal spin profile; inserting it as a physical diffusion kernel would have no justification.

## Consequence for a spectral trial

At any fixed positive resolvent parameter $s$, the real spin resolvent has the variational form with energy $s\|A\|_2^2+s^{-1}\|\mathcal LA\|_2^2$ on the generator domain. If the trial space is restricted to $\mathcal V_L$, its optimized lower-bound value is at most $s^{-1}\|P_Ln_0^z\|_2^2$. This follows by dropping the nonnegative generator term and optimizing the remaining quadratic form. By (12), this restricted variational capacity vanishes in the thermodynamic-first limit, even if some of the transported fields have favorable temporal estimates. The bound also holds when only a generator-domain subspace of $\mathcal V_L$ is used.

This does not say that the physical spin resolvent vanishes, nor that every spectral construction fails. The full matrix spectral data reconstruct the spin exactly through a nonlinear inverse. It says that arbitrary linear filtering of one cut's deterministic-parameter transported axes cannot provide a nonzero local thermodynamic trial. For spatial packets, (10) is the exact replacement for an assumed independent-mode source Gram. Their large-scale temporal analysis remains open.
