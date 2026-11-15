# Actual feedback of a mesoscopic bilocal area

Date: 2026-11-15. Status: analytic selected-chain source estimate and mixed-feedback evaluation; not independently reviewed. No numerical computation was performed.

A bilocal area with separation range $M=o(N)$ retains the same cubic weak spin contact as the macroscopic area, even though its Hilbert norm tends to zero. On a compatible actual chiral filter, its critical residual feedback can be identified: it is minus the physical spin's symmetric resolvent response, up to a vanishing error. In particular the self-pairing has an asymptotically nonpositive feedback. The temporal correction of this area converges, in the scaled graph norm, to the canonical spin-resolvent corrector.

This evaluates the mixed feedback for a controlled family of observables in the actual infinite selected chain. It shows why setting that feedback to zero is not justified by short separation or static orthogonality. The spin resolvent itself remains unevaluated.

## A separation scale distinct from the packet scale

Use the unit-clock selected groups and the inner product $\langle F,H\rangle=\mathbb E[F\cdot H]/3$. Fix real $f,g\in C_c^\infty(\mathbb R)$ and real even $\psi\in C_c^\infty(\mathbb R)$ with $\psi(0)=1$. For $1\leq M\leq N$, define

\[
K_{ij}^{N,M}=\frac{f(i/N)+f(j/N)}2\psi((j-i)/M),\quad i<j,
\qquad K_{ji}^{N,M}=-K_{ij}^{N,M},
\]

\[
Y_{N,M}=-\frac6N\sum_{i<j}K_{ij}^{N,M}n_i\times n_j,
\qquad Z_N(g)=\sqrt{\frac3N}\sum_j g(j/N)n_j.
\tag{1}
\]

There are $O(NM)$ nonzero kernel entries and $O(N)$ nonzero rows. Pair orthogonality and the quadratic moment argument in [the chiral modulus theorem](bilocal-chiral-modulus.md) give, uniformly over $1\leq M\leq N$,

\[
\boxed{\|Y_{N,M}\|_q\leq C_q\sqrt{M/N},\qquad q<\infty.}
\tag{2}
\]

The exact Yangian derivative still has the form

\[
AY_{N,M}=S_{N,M}+R_{N,M},
\qquad
N^{3/2}S_{N,M}
=2\sqrt3\,\psi(1/M)Z_N(D_Nf).
\tag{3}
\]

The adjacent coefficient is $\psi(1/M)(f((k-1)/N)+f(k/N))/2$. Hence [the exact current contact](area-spin-contact.md) gives

\[
\boxed{
N^{3/2}\langle Y_{N,M},AZ_N(g)\rangle
=2\sqrt3\,\psi(1/M)\frac1N\sum_jf(j/N)(D_Ng)(j/N).}
\tag{4}
\]

When $M\to\infty$, this tends to $2\sqrt3\int fg'$, independently of $M/N$. The disappearance of the source norm when $M=o(N)$ is therefore compatible with a nonzero rescaled derivative contact.

## Uniform chiral modulus on the two scales

Write $\Delta K_{kl}=K_{k-1,l}^{N,M}-K_{k,l}^{N,M}$ for $l\notin\{k-1,k\}$ and let $K^{\rm tr}$ be the four-shift kernel in [the exact bilocal chiral derivative](bilocal-chiral-modulus.md). Direct smooth difference estimates give

\[
\sum_{k,l\notin\{k-1,k\}}|\Delta K_{kl}|^2
\leq C\left(\frac NM+\frac MN\right)\leq C\frac NM,
\]

\[
\sum_{i<j}|K^{\rm tr}_{ij}|^2\leq C\frac MN,
\qquad
M\sum_l|\Delta K_{kl}|^2\leq C.
\tag{5}
\]

For the first and third bounds, differentiating the separation cutoff costs $M^{-1}$ and differentiating the packet profile costs $N^{-1}$. For the second bound, the simultaneous shifts in $K^{\rm tr}$ cancel the separation derivative. For $j-i\geq2$, grouping the two terms with separation $j-i-1$ and the two with separation $j-i+1$ leaves only differences of $f$, each $O(N^{-1})$. At adjacent indices the exact identity $K^{\rm tr}_{i,i+1}=K_{i,i+2}-K_{i-1,i+1}$ has the same bound. Thus no diagonal jump has been omitted.

Use the endpoint-centered cutoff $q_k^{\leq R}$ from the chiral modulus theorem. Its three-site orthogonality and (5) bound the normalized low-current residual by

\[
C(NM)^{-1/2}\sqrt{\log(e+R)}.
\]

For the high part, the row packet

\[
H_{N,M,k}=\sqrt M\sum_{l\notin\{k-1,k\}}\Delta K_{kl}n_l
\]

has every fixed moment bounded uniformly and is independent of the current bond. Grouping the $O(N)$ rows gives the high-current $L^p$ bound $C_pM^{-1/2}R^{1-2/p}$. The transported quadratic term is smaller than the displayed low-current bound. Taking $R=N^{p/[2(2-p)]}$ proves

\[
\boxed{\|BY_{N,M}\|_p
\leq C_p(NM)^{-1/2}\sqrt{\log(e+N)},\qquad1<p<2.}
\tag{6}
\]

The actual $L^p$ integral equation is justified as in the fixed-scale theorem: at each finite $N,M$ this is a smooth finite cylinder, its path derivative has the stated $L^p$ bound, and stationarity permits Bochner integration.

Put $F_{N,M,\eta}=Q_\eta^B Y_{N,M}$. Combining (6), the Abel weight, the high moments (2), and interpolation gives

\[
\boxed{
\|F_{N,M,\eta}-Y_{N,M}\|_2
\leq C_{p,q}N^{-1/2}M^{1/2-\alpha}\eta^{-\alpha}
\log(e+N)^{\alpha/2},
\qquad
\alpha=\frac{p(q-2)}{2(q-p)}.}
\tag{7}
\]

Here $1<p<2<q<\infty$ are fixed, and $\alpha$ may be arbitrarily close to one from below. Contraction also gives the alternative bound $C\sqrt{M/N}$.

The [filtered contact cutoff estimate](filtered-area-contact.md), with $|G_k|$ cut at $N^8$, now yields

\[
\begin{aligned}
N^{3/2}|\langle F_{N,M,\eta}-Y_{N,M},AZ_N(g)\rangle|
\leq C\big[&M^{1/2-\alpha}\eta^{-\alpha}
\log(e+N)^{(1+\alpha)/2}\\
&+N^{-1}\big].
\end{aligned}
\tag{8}
\]

The high-current term uses the uniform $L^{8/3}$ source error bound from (2); bounding it merely by a constant already gives the $N^{-1}$ remainder shown.

Consequently, if

\[
M=N^\beta+O(1),\qquad \eta=N^{-\epsilon},
\qquad 0<\beta<1,\qquad0<\epsilon<\beta/2,
\tag{9}
\]

one can choose a fixed $\alpha$ with $\alpha(\beta-\epsilon)>\beta/2$. Equations (4) and (8) preserve the cubic contact. An explicit choice is

\[
\boxed{M=\lfloor N^{1/2}\rfloor,\quad\eta=N^{-1/8},
\quad p=8/5,\quad q=8,\quad\alpha=3/4.}
\tag{10}
\]

Its source error is $O(N^{-17/32}\log(e+N)^{3/8})$, and its cubic contact error is $O(N^{-1/32}\log(e+N)^{7/8})$, in addition to the vanishing central-difference and $\psi(1/M)$ errors.

## Actual graph domain

The graph-domain argument of [the filtered area construction](filtered-bilocal-area.md) is uniform with the kernel bounds (5). For clarity, the $A$ residual with a point-current cutoff has norm at most $C(NM)^{-1/2}\sqrt{\log(e+R)}$. The established absolute-current tail and weighted-time multiplication estimate, applied to $H_{N,M,k}$, bound its removed filtered tail by $CM^{-1/2}R^{-\zeta}$ for one fixed $\zeta>0$. Choosing $R=N^{1/(2\zeta)}$ gives

\[
\boxed{
F_{N,M,\eta}\in D(A)\cap D(B),\qquad
\|AF_{N,M,\eta}\|_2
\leq C(NM)^{-1/2}\sqrt{\log(e+N)}.}
\tag{11}
\]

This uses only the row moments, not a fixed separation-to-packet ratio. The actual decomposition is

\[
AF_{N,M,\eta}=s_N+r_N,
\qquad s_N=Q_\eta^B S_{N,M},\quad r_N=Q_\eta^B R_{N,M}.
\tag{12}
\]

On (9), the filtered contact, the explicit linear term (3), and preservation of smooth spin packets when $N\eta\to\infty$ imply

\[
N^{3/2}\langle r_N,Z_N(g)\rangle\longrightarrow0,
\qquad
\left\|N^{3/2}s_N-2\sqrt3 Z_N(f')\right\|_2\longrightarrow0.
\tag{13}
\]

Thus this family retains the same static residual orthogonality as the original macroscopic source. Its distinguishing property is $\|F_{N,M,\eta}\|_2=O(\sqrt{M/N})\to0$.

## Evaluated residual feedback

Write $\varepsilon_N=N^{-3/2}$ and $z_N=\lambda\varepsilon_N$, with fixed $\lambda>0$. Let

\[
\mathsf q_z=z^2(z^2-A^2)^{-1}
\]

be the actual symmetric physical-time filter. The mixed feedback defined in [the residual corrector](area-residual-feedback.md) is

\[
\mathfrak b_N(\lambda;f,g)
=\varepsilon_N^{-1}\langle\mathsf q_{z_N}r_N,Z_N(g)\rangle.
\tag{14}
\]

Because $\|A\mathsf q_z\|\leq z/2$, equations (2), (12), and (13) give directly

\[
\boxed{
\mathfrak b_N(\lambda;f,g)
=-2\sqrt3\langle\mathsf q_{z_N}Z_N(f'),Z_N(g)\rangle+o(1).}
\tag{15}
\]

The omitted contribution of $\mathsf q_{z_N}AF_{N,M,\eta}$ is bounded by $C\lambda\sqrt{M/N}$ after division by $\varepsilon_N$. The other error is the $L^2$ error in (13), since $\mathsf q_z$ is a contraction. These bounds are uniform for $\lambda$ in a compact subset of $(0,\infty)$.

Equation (15) concerns the actual selected infinite-chain feedback. In particular, taking $g=f'$ and using positivity of $\mathsf q_z$ proves

\[
-2\sqrt3\|Z_N(f')\|_2^2+o(1)
\leq\mathfrak b_N(\lambda;f,f')\leq o(1).
\tag{16}
\]

The feedback is therefore asymptotically nonpositive in this geometry. Vanishing feedback would require the normalized spin's low-frequency response itself to vanish. Static residual orthogonality in (13) does not provide that conclusion.

## The corrected source becomes a spin-resolvent source

Let $H_{N,z}$ be the corrected source from [the actual residual construction](area-residual-feedback.md):

\[
H_{N,z}=\mathsf q_zF_{N,M,\eta}-A(z^2-A^2)^{-1}s_N.
\]

Define the physical spin-resolvent source

\[
\widehat H_{N,z}
=-2\sqrt3\,\varepsilon_N A(z^2-A^2)^{-1}Z_N(f').
\tag{17}
\]

The bounded multiplier estimates and (13) imply the scaled graph comparison

\[
\boxed{
\|H_{N,z_N}-\widehat H_{N,z_N}\|_2
+\varepsilon_N^{-1}\|A(H_{N,z_N}-\widehat H_{N,z_N})\|_2
\longrightarrow0.}
\tag{18}
\]

For example the first difference is bounded by $\|F_{N,M,\eta}\|_2+(2\lambda)^{-1}\|\varepsilon_N^{-1}s_N-2\sqrt3 Z_N(f')\|_2$; the derivative difference has the corresponding bound with $\lambda/2$ and one. No time-dependent approximation is inserted into these bounds.

Since $A\widehat H_{N,z}=2\sqrt3\varepsilon_N(I-\mathsf q_z)Z_N(f')$, the corrected self-contact is

\[
\boxed{
\varepsilon_N^{-1}\langle AH_{N,z_N},Z_N(f')\rangle
=2\sqrt3\,\rho_{Z_N(f')}(z_N)+o(1),}
\tag{19}
\]

where

\[
\rho_Z(z)=\|Z\|_2^2-\langle Z,\mathsf q_zZ\rangle
\]

is the positive spin spectral deficit. The actual corrected contact is consequently asymptotically nonnegative. It is nontrivial precisely when the spin has nontrivial critical response along the considered sequence.

The canonical source also satisfies

\[
\|\widehat H_{N,z_N}\|_2^2
\leq12\lambda^{-2}\rho_{Z_N(f')}(z_N),
\qquad
\varepsilon_N^{-2}\|A\widehat H_{N,z_N}\|_2^2
\leq12\rho_{Z_N(f')}(z_N).
\tag{20}
\]

These follow from $\omega^2/(z^2+\omega^2)^2\leq z^{-2}\omega^2/(z^2+\omega^2)$ and $(1-\mathsf q_z)^2\leq1-\mathsf q_z$. Thus if the spin deficit tends to zero, this corrected source collapses in the scaled graph norm despite its precursor's nonzero cubic weak contact.

The result identifies a concrete limitation of short-separation completion: its actual temporal feedback becomes the negative spin-resolvent response, and the corrected trial becomes the canonical resolvent trial for the same unknown spin observable. A useful independent lower bound must retain further source information, for example from a genuinely macroscopic area or a controlled nonlinear complement. Equations (15)–(20) neither evaluate the spin resolvent nor settle the stationary KPZ profile.

## Separation of the macroscopic nonlinear response

There is also a uniform spatial cutoff for the nonlinear part of the original macroscopic source. Return to $M=N$ and choose a real smooth even cutoff $\chi$ equal to one near zero and supported in $[-2,2]$. For fixed $0<r<1$, split its separation factor as

\[
\psi(h)=\psi(h)\chi(h/r)+\psi(h)[1-\chi(h/r)].
\]

Denote the resulting filtered sources by $F_N^{\rm near}(r)$ and $F_N^{\rm far}(r)$. Pair orthogonality gives, uniformly when $Nr\geq1$,

\[
\|F_N^{\rm near}(r)\|_2\leq C\sqrt r.
\tag{21}
\]

For every fixed $r$ and all sufficiently large $N$, the far kernel has zero adjacent coefficient. Its Yangian linear source is therefore exactly zero, while the near source retains the entire $s_N$ of the original decomposition. Applying the bounded multiplier $A\mathsf q_{z_N}$ to (21) gives

\[
\boxed{
\left|\varepsilon_N^{-1}
\langle A\mathsf q_{z_N}F_N^{\rm near}(r),Z_N(g)\rangle\right|
\leq C_{f,g,\psi}\lambda\sqrt r.}
\tag{22}
\]

Consequently the original macroscopic feedback has the decomposition

\[
\begin{aligned}
\mathfrak b_N^{\rm macro}(\lambda;f,g)
={}&-2\sqrt3\langle\mathsf q_{z_N}Z_N(f'),Z_N(g)\rangle\\
&+\varepsilon_N^{-1}
\langle A\mathsf q_{z_N}F_N^{\rm far}(r),Z_N(g)\rangle
+O(\lambda\sqrt r)+o_N(1).
\end{aligned}
\tag{23}
\]

The $o_N(1)$ is taken at fixed $r$ and comes only from the linear spin-source replacement. The near-area error is uniform in $N$ and can then be made arbitrarily small by $r\downarrow0$. Thus the extra nonlinear feedback beyond the physical spin resolvent can be isolated in pairs separated by a nonzero macroscopic distance. A local antipodal-current or finite-cluster calculation alone does not evaluate this retained far-pair matrix element. Equation (23) provides an actual spatial truncation of that remaining dynamical observable, with its error controlled independently of the critical physical time.
