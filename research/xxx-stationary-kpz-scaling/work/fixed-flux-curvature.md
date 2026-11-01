# Positive curvature and a compact fixed-flux source sum

Date: 2026-11-01. Status: exact finite-volume Ward identity, positive resolvent representation and controlled spectral cutoff, not independently reviewed. No numerical computation was performed.

Taking the exact counting-field curvature simplifies the complete fixed-flux quartet echo to a positive two-projector spin form-factor sum. The regular-point transfer degeneracies cause no singularity: their off-diagonal local-spin form factors vanish by a translation Ward identity, and their internal eigenbasis derivatives disappear from the source. A Laplace transform also removes the energy denominators from the current representation.

The resulting finite source has a bound uniform in volume and flux. Its complementary density resolvent can be restricted to a compact scaled momentum-frequency window with an explicit positive error. This gives a controlled finite resummation target, without evaluating its thermodynamic KPZ asymptotic.

## Exact curvature in the full joint basis

Use the notation and Hamiltonian convention of [the fixed-flux construction](fixed-flux-source.md). On a ring of $m\geq3$ sites let

\[
q_j=\sigma_j^z,\quad Q_n=\sum_{j=1}^nq_j,
\quad Q=\sum_{j=1}^mq_j,\quad 1\leq n<m,
\quad A_\phi=K_{\phi,1}\mathsf S.
\]

Let $|\alpha\rangle$ be a complete orthonormal joint eigenbasis of the flux-$\phi$ transfer algebra, with

\[
H_\phi|\alpha\rangle=E_\alpha|\alpha\rangle,
\qquad A_\phi|\alpha\rangle=a_\alpha|\alpha\rangle.
\]

Define $\omega_{\alpha\gamma}=E_\alpha-E_\gamma$ and $r_{\alpha\gamma}=a_\alpha/a_\gamma$. Since $A_\phi q_jA_\phi^{-1}=q_{j+1}$, the exact interval form factor is

\[
(Q_n)_{\alpha\gamma}
=D_n(r_{\alpha\gamma})(q_1)_{\alpha\gamma},
\qquad D_n(r)=\sum_{j=0}^{n-1}r^j.
\tag{1}
\]

The polynomial $D_n$ is used also at $r=1$. The derivative formula for individual regular Bethe charts is supplied by [the fixed-flux form-factor note](fixed-flux-form-factor.md); equation (1) holds for the full joint projectors and needs no regular-root assumption.

The exact curvature of the complete echo is

\[
V_n(t):=-\left.\partial_\eta^2\chi_n^{(m,\phi)}(\eta,t)\right|_{\eta=0}
=\tau_m[(Q_n(t)-Q_n)^2].
\]

Inserting one complete basis gives

\[
\boxed{
V_n(t)=2\sum_{\alpha,\gamma}
w_{\alpha\gamma}|D_n(r_{\alpha\gamma})|^2
[1-\cos(t\omega_{\alpha\gamma})],
\qquad
w_{\alpha\gamma}=2^{-m}|(q_1)_{\alpha\gamma}|^2\geq0.
}
\tag{2}
\]

Thus the quartets have been summed coherently before differentiation. No absolute summability estimate for the expanded quartet expression is required at this stage.

## The Ward identity removes the translation degeneracy

The local spin preserves total magnetization. In a fixed charge sector $Q=q$, one has $A_\phi^m=e^{i\phi q}I$. Therefore every ratio contributing to $w_{\alpha\gamma}$ is an $m$th root of unity. If $r_{\alpha\gamma}=1$, summing (1) over all sites gives

\[
\boxed{(q_1)_{\alpha\gamma}=m^{-1}Q_{\alpha\gamma}.}
\tag{3}
\]

In particular all off-diagonal matrix elements within a degenerate regular-point translation block vanish, while the diagonal element is $q/m$. The entire $k=0$ spin weight is consequently at $\omega=0$.

There is a second exact normalization. Put $k=\arg r\in[-\pi,\pi)$, taking the $m$ discrete momenta. Tracial orthogonality of distinct site spins and discrete Fourier inversion give

\[
\boxed{
\sum_{\alpha,\gamma:\ r_{\alpha\gamma}=e^{ik}}
w_{\alpha\gamma}=\frac1m,
\qquad
\sum_{\alpha,\gamma}w_{\alpha\gamma}|D_n(r_{\alpha\gamma})|^2=n.
}
\tag{4}
\]

Indeed the Fourier coefficients of the first measure are $\tau_m(q_{j+1}q_1)=\delta_{j0}$ for $0\leq j<m$. The zero-momentum contribution to the second sum is exactly $n^2/m$.

The surviving eigenbasis derivative can also be controlled without dividing inside a degenerate block. Introduce the explicit flux gauge

\[
X=\frac1m\sum_{j=1}^m(j-1)q_j,
\qquad W_\phi=e^{-i\phi X},
\qquad
W_\phi^{-1}A_\phi W_\phi=e^{i\phi Q/m}\mathsf S.
\tag{5}
\]

Choose locally smooth joint eigenvectors and write $C_{\alpha\gamma}=\langle\alpha|\partial_\phi\gamma\rangle$. Between different translation eigenvalues in the same charge sector, differentiating $A_\phi$ gives

\[
\boxed{
C_{\alpha\gamma}
=\frac{i(q_1)_{\alpha\gamma}}{1-r_{\alpha\gamma}}
=-iX_{\alpha\gamma},\qquad r_{\alpha\gamma}\ne1.
}
\tag{6}
\]

In the gauge (5), every remaining basis derivative stays inside one ordinary translation block. Its coefficient in the interval source is $1-r^n=0$, so it has no effect on the curvature. This is the required treatment of the regular-point degeneracies, rather than an assumption that $A_\phi$ has simple spectrum.

Equations (4) and (6) yield two exact source metric identities:

\[
\boxed{
2^{-m}\sum_{r_{\alpha\gamma}\ne1}|C_{\alpha\gamma}|^2
=\frac{m^2-1}{12m},
\qquad
2^{-m}\sum_{r_{\alpha\gamma}\ne1}
|1-r_{\alpha\gamma}^{\,n}|^2|C_{\alpha\gamma}|^2
=n-\frac{n^2}{m}.
}
\tag{7}
\]

For the first identity, subtract the translation-block component $(m-1)Q/(2m)$ from $X$. The remaining centered linear spin sum has squared tracial norm $(m^2-1)/(12m)$. The second identity is the squared norm of $Q_n-nQ/m$, using (1) and (3). These identities bound precisely the eigenbasis response retained by the source. They do not bound the unknown rotation of the basis inside a translation block, which the source annihilates.

## A positive two-seam current resolvent

Let $\mathcal L=[H_\phi,\cdot]$ act on the finite tracial operator Hilbert space. Define the wrap current with the sign fixed by the Hamiltonian convention,

\[
J_0=-\partial_\phi H_\phi,
\qquad J_j=A_\phi^jJ_0A_\phi^{-j}.
\]

For ordinary bonds $J_j=2(\boldsymbol S_j\times\boldsymbol S_{j+1})^z$. Exact continuity gives

\[
\Gamma_n:=J_0-J_n=i\mathcal LQ_n.
\tag{8}
\]

In matrix elements this is $i\omega_{\alpha\gamma}(Q_n)_{\alpha\gamma}=(1-r_{\alpha\gamma}^{\,n})(J_0)_{\alpha\gamma}$. The formula remains valid at zero energy difference: the right side then vanishes. There is no need to divide by that difference.

For $z>0$, the normalized Laplace average of (2) becomes

\[
\begin{aligned}
\overline V_n(z)
&:=z\int_0^\infty e^{-zt}V_n(t)\,dt\\
&=2\sum_{\alpha,\gamma}
w_{\alpha\gamma}|D_n(r_{\alpha\gamma})|^2
\frac{\omega_{\alpha\gamma}^2}{z^2+\omega_{\alpha\gamma}^2}.
\end{aligned}
\]

Using (8) gives the denominator-free current representation

\[
\boxed{
\overline V_n(z)
=2\|(z-i\mathcal L)^{-1}\Gamma_n\|_2^2
=2^{1-m}\sum_{\alpha,\gamma}
\frac{|1-r_{\alpha\gamma}^{\,n}|^2
|(J_0)_{\alpha\gamma}|^2}
{z^2+\omega_{\alpha\gamma}^2}.
}
\tag{9}
\]

Here “denominator-free” refers to energy-difference denominators in form-factor derivatives; the bounded positive resolvent denominator remains. All terms in (9) are nonnegative, including at degenerate energies.

The conserved component $nQ/m$ can be removed exactly. Since $\|Q_n-nQ/m\|_2^2=n-n^2/m$ and $\|\Gamma_n\|_2^2=1$ for distinct seam bonds,

\[
\boxed{
0\leq\overline V_n(z)
\leq2\min\left\{n-\frac{n^2}{m},\ z^{-2}\right\}.
}
\tag{10}
\]

The first bound is uniform down to $z=0$. It follows from the contraction multiplier $i\omega/(z-i\omega)$ on the centered interval source. The second follows directly from (9). No Hamiltonian nondegeneracy or termwise infinite-volume limit is used.

## A compact positive momentum-frequency cutoff

Let $L>0$ be the observation length and define the complementary density resolvent

\[
C_{m,n,L}(z)
=\frac1L\sum_{\alpha,\gamma}
w_{\alpha\gamma}|D_n(r_{\alpha\gamma})|^2
\frac{z^2}{z^2+\omega_{\alpha\gamma}^2}.
\tag{11}
\]

Then the exact variance relation is

\[
\boxed{\frac{\overline V_n(z)}L=\frac{2n}L-2C_{m,n,L}(z).}
\tag{12}
\]

It is (11), rather than the variance kernel $\omega^2/(z^2+\omega^2)$ itself, that suppresses high frequencies.

Assume $n/L\leq R$, choose $K,\Omega>0$, and suppose $mK/(2\pi L)\geq1$. Retain in (11) only

\[
0<|k|\leq K/L,
\qquad |\omega|\leq\Omega z,
\]

and denote the result by $C^{\rm cut}_{m,n,L}(z)$. Positivity and (4) give the uniform bound

\[
\boxed{
0\leq C_{m,n,L}(z)-C^{\rm cut}_{m,n,L}(z)
\leq\frac{2\pi}{K}
+\frac{R}{1+\Omega^2}
+R^2\frac Lm.
}
\tag{13}
\]

For the momentum tail use $|D_n(e^{ik})|\leq\pi/|k|$ on $[-\pi,\pi]$. With $k=2\pi\ell/m$ and $N=mK/(2\pi L)\geq1$, the bound $\sum_{\ell>N}\ell^{-2}\leq2/N$ gives $2\pi/K$. For the frequency tail, the Lorentzian is at most $(1+\Omega^2)^{-1}$ and its unfiltered total source mass is $n/L$. Finally, the deleted zero-momentum mass is exactly $n^2/(mL)$, by (3)–(4). Bounding the three discarded sets separately proves (13), irrespective of their overlaps.

Thus $2n/L-2C^{\rm cut}$ is an upper approximation to the normalized Laplace curvature, with error at most twice the right side of (13). Both retained and discarded spectral measures are positive. In scaled variables $p=Lk$, $\nu=\omega/z$, the retained sum lies in the compact window $0<|p|\leq K$, $|\nu|\leq\Omega$. Its detailed source weights remain to be evaluated.

## Transfer to the thermodynamic Laplace curvature

The remote flux remains a controlled regulator on the relevant growing time scale. To give one explicit choice, let

\[
L=\varepsilon^{-1},\qquad
z=\zeta\varepsilon^{3/2},\quad \zeta>0,
\qquad n\leq RL,
\]

\[
T=\varepsilon^{-3/2}\log(1/\varepsilon),
\qquad
r=vT+\frac3\mu\log(1/\varepsilon),
\qquad m=n+2r+O(1),
\tag{14}
\]

with integer rounding of the box geometry. Place the interval at distance at least $r$ from the flux bond. The normalized curvature locality estimate in the fixed-flux note bounds the error for $0\leq t\leq T$ by $O_R(\varepsilon^2\log(1/\varepsilon))$. For the remaining Laplace tail, both normalized variances are at most $4n/L\leq4R$, so the difference contributes $O_R(e^{-zT})=O_R(\varepsilon^\zeta)$. Consequently the finite-flux Laplace curvature converges to the actual thermodynamic one along (14).

Here $m=O_R(\varepsilon^{-3/2}\log(1/\varepsilon))$ and $L/m\to0$. The explicit zero-momentum error in (13) therefore vanishes. One may first take this thermodynamic scaling at fixed $K,\Omega$, then enlarge the compact window. The cutoff does not evaluate the retained sum or justify replacement of its coherent form factors by diagonal overlap probabilities. Its output is a complete positive source problem with a uniform truncation error and an explicit finite-volume regulator.

The [canonical regulator](fixed-flux-canonical-regulator.md) uses $m(t)/t\to\infty$ to transfer this source to the single half-filled sector, where the zero-momentum term vanishes exactly.
