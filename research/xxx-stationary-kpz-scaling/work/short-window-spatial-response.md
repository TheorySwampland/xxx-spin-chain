# Transfer from a short spatial current window

Date: 2026-11-01. Status: exact positive transfer inequality and actual finite-range source estimate; the many-defect spatial impulse bound remains separate. Not independently reviewed. No numerical computation was performed.

A short-time spatial current estimate transfers to the full Abel response by a positive spectral inequality. No independence of later returns is needed. Averaging the short observation length over $[h,2h]$ removes the zeros of the ordinary integration multiplier, so a separate triangular primitive estimate is unnecessary.

The resulting target is an actual short-window variance bound, uniform in spatial block size, with the complete collection of starting defects and their time endcaps retained. A one-train martingale estimate alone does not yet supply it.

## Exact positive inequality

Let $U_t=G_B(t)$, and for a centered $L^2$ observable $f$ put
\[
I_t(f)=\int_0^tU_sf\,ds,
\qquad Q_\eta^B=\eta(\eta-B)^{-1}.
\]
There is an absolute constant $C$ such that, for every $h>0$ and $0<\eta h\leq1$,
\[
\boxed{
\|Q_\eta^Bf\|_2^2
\leq\frac C{h^3}\int_h^{2h}\|I_t(f)\|_2^2\,dt.
}
\tag{1}
\]
This is an operator inequality. It remains true after applying any bounded operator commuting with the chiral group, including a finite spatial polynomial and a joint $A$-spectral contraction.

To prove it, write $B=i\omega$ in the spectral representation and set $x=h\omega$. The short-window multiplier is
\[
\frac1{h^3}\int_h^{2h}
\left|\frac{e^{i\omega t}-1}{i\omega}\right|^2dt
=\frac4{x^2}\int_1^2\sin^2(xu/2)\,du.
\tag{2}
\]
Its value at zero is $\int_1^2u^2du$. For $|x|\leq1$, the lower bound for $\sin y/y$ on $|y|\leq1$ bounds (2) below by an absolute positive constant. For $|x|\geq1$, the integral of $\sin^2$ is bounded below by an absolute positive constant: use its antiderivative for large $|x|$ and its strictly positive continuous minimum on the remaining compact annulus. Thus (2) is at least $c/(1+x^2)$.

If $r=\eta h\leq1$, then
\[
\frac{\eta^2}{\eta^2+\omega^2}
=\frac{r^2}{r^2+x^2}\leq\frac1{1+x^2}.
\]
Integration against the nonnegative spectral measure proves (1). This positive multiplier comparison retains coherent correlations between time intervals.

## Actual shell and positive current response

Fix one current component and let
\[
g_j=\left(\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}\right)^z,
\quad E_n=\{2^n\leq|\boldsymbol g_0|<2^{n+1}\},
\quad f_n=g_0\mathbf1_{E_n}\mathbf1_{G_n},
\tag{3}
\]
where $G_n$ is the original finite-range good-geometry event of the pulse construction. This is an actual centered finite-range $L^2$ source. For a finite coefficient sequence $a$, write $a(T)f=\sum_j a_jT^jf$.

The selected $A$ and $B$ groups commute with each other and with the shift. Therefore, for every $z>0$, (1) gives
\[
\boxed{
\begin{aligned}
&z\operatorname{Re}\langle a(T)Q_\eta^Bf_n,
(z-A)^{-1}a(T)Q_\eta^Bf_n\rangle\\
&\qquad=\|Q_z^Aa(T)Q_\eta^Bf_n\|_2^2\\
&\qquad\leq\frac C{h_n^3}\int_{h_n}^{2h_n}
\left\|\int_0^tU_s a(T)f_n\,ds\right\|_2^2dt,
\qquad \eta h_n\leq1.
\end{aligned}
}
\tag{4}
\]
The same bound without $Q_z^A$ controls the complete spatial variance of the Abel current. Equation (4) is uniform in the $A$ frequency, including the hydrodynamic frequencies of interest. Its right side is an actual selected-flow observable over one short time window.

If the actual short-window estimate has the form
\[
\left\|\int_0^tU_s a(T)f_n\,ds\right\|_2^2
\leq C\|a\|_{\ell^2}^2
\left[t\mathcal D_n+\mathcal C_n\right],
\qquad h_n\leq t\leq2h_n,
\tag{5}
\]
then the positive response in (4) is at most
\[
C\|a\|_{\ell^2}^2
\left[\frac{\mathcal D_n}{h_n}
+\frac{\mathcal C_n}{h_n^2}\right].
\tag{6}
\]
The expected scale of $\mathcal D_n$ is the actual squared-impulse intensity per spatial site, while $\mathcal C_n$ includes initial and terminal partial passages. For $h_n=\epsilon_n^{1-a}$, the proved diagonal intensity is $O(\epsilon_n^{1-64k_0}\log(e/\epsilon_n))$. A bound of this size in (5) would give the summable susceptibility gain $\epsilon_n^{a-64k_0}\log(e/\epsilon_n)$ through (6). The diagonal intensity is proved; its promotion to the complete signed spatial variance (5) is the remaining many-defect step.

## The original bad source already has small susceptibility

Put $b_n^{\rm src}=g_0\mathbf1_{E_n}\mathbf1_{G_n^c}$. The original source construction proves
\[
\|b_n^{\rm src}\|_2^2\leq Cb_{0,n}.
\tag{7}
\]
This observable is centered by rotational covariance and depends on the fixed six-site interval $[-2,3]$. Translates separated by six or more sites are independent and centered. Cauchy–Schwarz on the remaining finitely many covariances therefore gives the actual Bessel bound
\[
\boxed{
\left\|\sum_j a_jT^jb_n^{\rm src}\right\|_2^2
\leq Cb_{0,n}\|a\|_{\ell^2}^2.
}
\tag{8}
\]
Every joint temporal spectral contraction preserves (8), since it commutes with the shift and is a contraction on each spatial fiber. In particular it holds for $Q_\eta^B$, $Q_z^AQ_\eta^B$, and their positive current response. For $b_{0,n}=\epsilon_n^{k_0}$, its square-root shell bounds are summable.

Thus initial bad geometry does not require a growing-window locality estimate in the susceptibility argument. Multiplying its ordinary variance by the tracking-window size would introduce an unnecessary loss. The good source in (3) has a bounded static spatial spectrum as well: subtract (8) from the exactly flat spectrum of the radial shell source.

## Spatial endcap and the order of limits

A proof only for normalized long intervals must retain its finite-length error. Suppose the actual estimate is
\[
\mathbb E\left|
\sum_{j=1}^N\int_0^tU_sf_{n,j}\,ds
\right|^2
\leq C\left[Nt\mathcal D_n+N\mathcal C_n+\mathcal B_n\right],
\qquad h_n\leq t\leq2h_n.
\tag{9}
\]
Here $\mathcal B_n$ is a genuine spatial-boundary cost. Equation (4) then gives
\[
\frac1N\left\|\sum_{j=1}^NQ_\eta^Bf_{n,j}\right\|_2^2
\leq C\left[
\frac{\mathcal D_n}{h_n}
+\frac{\mathcal C_n}{h_n^2}
+\frac{\mathcal B_n}{Nh_n^2}\right].
\tag{10}
\]
If
\[
\sum_n\left(
\sqrt{\mathcal D_n/h_n}
+\sqrt{\mathcal C_n}/h_n
+\sqrt{\mathcal B_n}/h_n\right)<\infty,
\tag{11}
\]
Minkowski and the actual pointwise $L^2$ amplitude convergence prove a uniform Fejér bound for the full untruncated Abel current. The spatial-boundary term then vanishes as $N\to\infty$. The bad-geometry contribution is already summable by (8).

A shell-by-shell bound after taking $N\to\infty$, with no finite-$N$ control of $\mathcal B_n$, is insufficient for this passage. Ordinary $L^2$ convergence of amplitude cutoffs permits spatial spectral peaks to concentrate into narrower bands near zero. Equations (9)–(11), or the stronger coefficient estimate (5), prevent that order-of-limits problem.

## What stationary flux supplies

For a stationary marked entry process, Campbell's formula gives exactly
\[
\mathbb E\sum_{(j,s):\,0<s<t}
|a_j|^2|J_{j,s}|^2
=t\|a\|_{\ell^2}^2\int|J|^2d\nu.
\tag{12}
\]
This retains the actual local flux bias. It supplies the diagonal term in (5) if the complete spatial impulse sum is decomposed into martingale differences plus controlled endcaps. It does not by itself eliminate cross terms between distinct originating defects.

The [retained-phase passage calculation](full-passage-phase-cocycle.md) gives a martingale plus a bounded frame coboundary for one leading train, and [the actual passage estimate](actual-passage-current-bound.md) controls its approximation and fixed-shell mark. These results address repeated passages of one defect, with its full phase retained. To use (12) for the actual many-defect field, the initial root decomposition must also justify the cross-root Gram, account for overlapping exploration windows, and include initial and terminal incomplete passages. Applying an iid law at a random Palm state would not supply those facts.

The positive transfer (4) shows why no subsequent long-time return analysis is needed once that short-window spatial estimate is obtained. At present this note does not assert (5) or (9) for the whole defect collection, and therefore does not claim bounded zero-momentum susceptibility.

## The unresolved actual boundary force

The [local seam decomposition](passage-seam-gauge.md) makes the comparison issue concrete. A frozen-cylinder primitive gives the weak identity
\[
\widetilde f_n=B H_n+S_n+R_n^{\rm int}+R_n^{\rm boundary},
\]
where $S_n$ has the evaluated passage impulse and the interior residual has a small finite-range $L^2$ bound on its retained region. The outermost-spin derivatives of $H_n$, however, multiply fresh exterior currents. They form $R_n^{\rm boundary}$ and cannot be included in the small unconditional $L^2$ residual.

This is consistent with the finite-cylinder generator obstruction already adopted in [the baseline](current-spectrum-baseline.md), rather than a new contradiction of that result. Its mechanism is simple. Let $a$ be the leftmost site on which a smooth finite-range $H$ depends. Conditional on all other spins, the fresh left current can be written
\[
a_{a-1}=n_a+v,
\qquad
\mathbb P(v\in dv\mid n_a)
=\frac{d^2v}{\pi(1+|v|^2)^2}
\]
in the tangent plane at $n_a$. The only occurrence of this fresh variable in $BH$ is $\kappa\nabla_{n_a}H\cdot v$. Every nonzero linear projection of $v$ has infinite second moment. Thus $BH\in L^2$ forces $\nabla_{n_a}H=0$ almost surely; iterating over its support leaves only constants. Adding another finite guard cutoff moves this exterior term to a new endpoint.

Finite-time differences of bounded $H$ remain square integrable, so this obstruction does not rule out an integrated boundary estimate. It does rule out dropping the displayed boundary force from an instantaneous finite-range $L^2$ source identity. Neither a small pointwise train-comparison error nor a one-train martingale bound supplies the spatial Gram of that remaining actual term.

The saved result is therefore the exact transfer (4), the summable original bad-source estimate (8), and a precise short-window spatial target. The actual boundary-force contribution and the coverage of all starting defects remain necessary before an ideal many-root impulse estimate can be promoted to bounded susceptibility of the selected current.

