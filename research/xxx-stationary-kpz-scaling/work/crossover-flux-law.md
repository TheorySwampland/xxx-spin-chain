# The equilibrium flux through an adjacent-gap crossover

Date: 2026-11-01. Status: exact local iid Jacobian, leading crossover flux law, and positive stopped-current estimate for the actual chiral flow; not independently reviewed. No numerical computation was performed.

The crossover between two adjacent small bond gaps has a stationary leading measure that retains both its complex invariant and its orientation phase. Its transfer map preserves the corresponding crossing flux by a deterministic phase shear. A separate exact continuity identity bounds the actual stopped current pulse by $C(\sqrt\epsilon+\epsilon T)$ on compact crossover regions. Thus, up to rescaled horizon $T\leq c\epsilon^{-1/2}$, its positive squared pulse energy at incoming raw flux is $O(\epsilon^2)$.

The crossover equations and their controlled matching to the old and new cylinders are developed in [the adjacent-gap transfer](adjacent-gap-transfer.md). This note specifies their equilibrium measure and flux, and proves the current estimate directly from the actual equations. No incoming phase or exterior variable is replaced by a fresh independent draw.

## Exact iid coordinates

Write the central triple as

\[
m=-n_1,\qquad
n_0=\sqrt{1-\epsilon|x|^2}\,m+\sqrt\epsilon\,x,
\qquad
n_2=\sqrt{1-\epsilon|y|^2}\,m+\sqrt\epsilon\,y,
\tag{1}
\]

where $x,y\in T_mS^2$ and the positive square roots select the neighborhood of $(m,-m,m)$. Define the full gap vectors by

\[
n_0+n_1=\sqrt\epsilon X,
\qquad n_1+n_2=\sqrt\epsilon Y.
\]

Then $x,y$ are their tangent parts and

\[
X=x-\frac{\sqrt\epsilon}{2}|x|^2m+O(\epsilon^{3/2}),
\qquad
Y=y-\frac{\sqrt\epsilon}{2}|y|^2m+O(\epsilon^{3/2})
\tag{2}
\]

on fixed compact tangent sets. At equilibrium, $m$ is uniform and $n_0,n_2$ are conditionally independent uniform sphere spins. Their exact density in (1) is

\[
\boxed{
d\mu_{012}
=\frac{\epsilon^2}{16\pi^2}
\frac{d\mu(m)\,d^2x\,d^2y}
{\sqrt{(1-\epsilon|x|^2)(1-\epsilon|y|^2)}},
\qquad d\mu(m)=\frac{d\Omega(m)}{4\pi}.
}
\tag{3}
\]

Indeed, each tangent-plane graph in (1) has area Jacobian $\epsilon(1-\epsilon|x|^2)^{-1/2}$ or its $y$ version. The remaining spin coordinates retain their original product measure $\mu_{\rm ext}$.

Choose a smooth oriented orthonormal frame in a local chart for $m$, identify its tangent plane with $\mathbb C$, and put

\[
C=\overline x y=h+i\ell,\qquad
\rho=|C|=|x||y|,\qquad
r=\log\frac{|y|}{|x|},\qquad \alpha=\arg x.
\tag{4}
\]

Here $\ell=m\cdot(x\times y)$. The full-gap invariant $X\cdot Y+i\,m\cdot(X\times Y)$ differs from $C$ by $O(\epsilon)$ on compact sets. Using $\alpha$, rather than half the sum of the two phases, avoids an extra torus identification:

\[
x=\sqrt\rho\,e^{-r/2}e^{i\alpha},\qquad
y=\sqrt\rho\,e^{r/2}e^{i(\alpha+\arg C)}.
\]

The polar Jacobian is

\[
d^2x\,d^2y
=\frac\rho2\,d\rho\,d(\arg C)\,dr\,d\alpha
=\frac12\,dh\,d\ell\,dr\,d\alpha.
\]

Consequently

\[
\boxed{
d\mu
=\frac{\epsilon^2}{32\pi^2}
J_\epsilon(C,r)
\,d\mu(m)\,dh\,d\ell\,dr\,d\alpha\,d\mu_{\rm ext},
}
\tag{5}
\]

\[
J_\epsilon(C,r)
=[(1-\epsilon\rho e^{-r})(1-\epsilon\rho e^r)]^{-1/2}.
\]

The correction is $1+O(\epsilon)$ uniformly on compact sets with $\rho$ bounded above and away from zero and $r$ bounded. It is independent of $\alpha$ and $\arg C$. The balanced section $|X|=|Y|$ is exactly $r=0$: the full gap length is a strictly increasing function of its tangent length. The same section can therefore be specified by equality of the actual adjacent bond gaps, without changing its coarea flux.

## Leading stationary crossover

Use physical time $t=\epsilon\tau$. The leading crossover from the adjacent-gap calculation is

\[
x_\tau=-\frac{2\kappa y}{|y|^2}
=-\frac{2\kappa x}{\overline C},
\qquad
y_\tau=\frac{2\kappa x}{|x|^2}
=\frac{2\kappa y}{C},
\qquad m_\tau=0.
\tag{6}
\]

It preserves $C$ and gives

\[
\boxed{
C_\tau=0,\qquad
r_\tau=\frac{4\kappa h}{\rho^2},\qquad
\alpha_\tau=-\frac{2\kappa\ell}{\rho^2}.
}
\tag{7}
\]

The leading density in (5) is stationary under this flow. In the original tangent variables the divergence vanishes directly: $x_\tau$ is independent of $x$ and $y_\tau$ is independent of $y$. Equivalently, the velocities in (7) depend only on the invariant $C$, and so preserve $dh\,d\ell\,dr\,d\alpha$. This is the local measure inherited from iid spins; it is not a renewal prescription.

## Coarea crossing law

Restrict to a compact crossover section $r=r_*$ with $0<\rho_-\leq\rho\leq\rho_+<\infty$, a fixed frame chart, and regular exterior bonds. On this set the actual scaled vector field differs from (6) by $O(\sqrt\epsilon)$. In particular,

\[
\dot r
=\epsilon^{-1}\left[
\frac{4\kappa h}{\rho^2}+O(\sqrt\epsilon)\right].
\tag{8}
\]

The correction includes the motion of $m$ and its tangent frame. It is uniform on the specified compact section with the two neighboring exterior currents bounded. This is an instantaneous local expansion; no uniform long-time matching is needed to compute the crossing density.

For increasing-$r$ crossings, multiply the boundary density in (5) by $(\dot r)_+$. The actual incoming coarea measure is

\[
\boxed{
d\nu_{\epsilon,+}
=\frac\epsilon{32\pi^2}J_\epsilon(C,r_*)
\left[\frac{4\kappa h}{\rho^2}+O(\sqrt\epsilon)\right]_+
\,d\mu(m)\,dh\,d\ell\,d\alpha\,d\mu_{\rm ext}.
}
\tag{9}
\]

The negative-direction crossing uses the negative part. Thus the leading bidirectional flux is

\[
\boxed{
d\nu_{\epsilon,0}^{\rm abs}
=\epsilon\frac\kappa{8\pi^2}
\frac{|h|}{h^2+\ell^2}
\,d\mu(m)\,dh\,d\ell\,d\alpha\,d\mu_{\rm ext}.
}
\tag{10}
\]

For one direction replace $|h|$ by $h_+$ or $(-h)_+$. On any fixed compact section, the actual measure differs from its leading version by $O(\epsilon^{3/2})$ in total variation: use the Lipschitz property of the positive part in (9), and $J_\epsilon-1=O(\epsilon)$. Grazing directions are included in this statement rather than removed. The total crossing flux is $O(\epsilon)$.

With no extra angular restriction, write $C=\rho e^{i\theta}$ on the increasing-$r$ side. The leading measure becomes proportional to

\[
\cos\theta\,\mathbf1_{\{-\pi/2<\theta<\pi/2\}}
\,d\rho\,d\theta\,d\alpha.
\tag{11}
\]

Hence the radial flux is flat in $d\rho$, the conditional incoming angle density is $\tfrac12\cos\theta$ on that half-circle, and $\alpha$ is uniform. These statements are about the coarea law, rather than uniform sampling in the crossover volume. Restrictions coupling an angle to exterior geometry must be retained in the measure instead of silently using (11).

## Deterministic flux-preserving phase shear

For two finite ratio sections with $h(r_{\rm out}-r_{\rm in})>0$, the limiting transfer time and phase are

\[
\tau_{\rm tr}
=\frac{\rho^2(r_{\rm out}-r_{\rm in})}{4\kappa h},
\]

\[
\boxed{
m_{\rm out}=m_{\rm in},\qquad C_{\rm out}=C_{\rm in},\qquad
\alpha_{\rm out}
=\alpha_{\rm in}-\frac{\ell}{2h}(r_{\rm out}-r_{\rm in})
\pmod{2\pi}.
}
\tag{12}
\]

The map has unit Jacobian in $(h,\ell,\alpha)$ and the leading crossing density (10) is independent of $r,\alpha$. It therefore preserves that flux exactly between the sections. The noncrossing set $h=0$ has zero leading flux, while its neighborhood still produces arbitrarily long transfer times and phase winding.

The phase is not preserved pointwise, nor is it resampled. Conditional on $C$ and the incoming phase, the outgoing phase is determined by (12). Its uniform marginal stays uniform under the shear. The matching to the old and next cylinder, including their common momentum and direction sign, is a separate coordinate identification in [the adjacent-gap transfer](adjacent-gap-transfer.md).

There is one explicitly evaluable phase statistic for the full limiting incoming law (11). At fixed $\rho$, put $U=\ell/h=\tan\theta$. Its density is

\[
\frac{dU}{2(1+U^2)^{3/2}}.
\]

For an integer harmonic $m_0$, with $a=|m_0(r_{\rm out}-r_{\rm in})|/2$, equation (12) yields

\[
\boxed{
\mathbb E_{\rm in}
e^{im_0(\alpha_{\rm out}-\alpha_{\rm in})}
=\mathcal F(a),\qquad
\mathcal F(a)=\int_0^\infty e^{-s-a^2/(4s)}\,ds
=aK_1(a),
}
\tag{13}
\]

with $\mathcal F(0)=1$. The integral representation follows by writing $(1+U^2)^{-3/2}$ as its Gamma integral and then doing the Gaussian Fourier integral; the last equality is the standard integral definition of the modified Bessel function. A Laplace expansion at $s=a/2$ gives $\mathcal F(a)\sim\sqrt{\pi a/2}\,e^{-a}$.

Equation (13) is an average over the retained invariant $C$. Conditional on $C$, the character in (13) has modulus one. The transfer remains a unitary composition operator on its full flux space, so this marginal coherence decay is not an operator-norm contraction, a loss of invariant memory, or an independent-renewal statement. The formula also cannot be imported unchanged after an angular cutoff or conditioning that changes (11).

## Exact stopped crossover current

The actual flow gives a positive pulse estimate without a scattering approximation. Continue to use the full gap variables $X,Y$ from (2), and put

\[
a_j=\frac{n_j+n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad g_j=n_j\times a_j.
\]

The chiral continuity equation implies exactly

\[
\boxed{
X_\tau=\sqrt\epsilon\,\kappa(a_{-1}-a_1),
\qquad
Y_\tau=\sqrt\epsilon\,\kappa(a_0-a_2).
}
\tag{14}
\]

Stop at any first exit that ensures

\[
0<c_-\leq |X|,|Y|\leq c_+,
\qquad |a_{-1}|+|a_2|\leq M,
\tag{15}
\]

and at a deterministic rescaled horizon $T$. A compact ratio-and-invariant crossover region with regular outer bonds supplies these conditions. Write the resulting stopped horizon as $S\leq T$. Since $1+n_0\cdot n_1=\epsilon|X|^2/2$ and $1+n_1\cdot n_2=\epsilon|Y|^2/2$,

\[
a_0=\frac{2X}{\sqrt\epsilon|X|^2},\qquad
a_1=\frac{2Y}{\sqrt\epsilon|Y|^2},
\qquad
|n_{0,\tau}|+|n_{1,\tau}|\leq C\sqrt\epsilon.
\tag{16}
\]

Integrate the two exact current identities obtained from (14):

\[
\begin{aligned}
I_0&:=\int_0^{\epsilon S}g_0(t)\,dt\\
&=\frac{\sqrt\epsilon}{\kappa}[n_0\times Y]_0^S
-\frac{\sqrt\epsilon}{\kappa}\int_0^S n_{0,\tau}\times Y\,d\tau
+\epsilon\int_0^S n_0\times a_2\,d\tau,
\end{aligned}
\tag{17}
\]

\[
\begin{aligned}
I_1&:=\int_0^{\epsilon S}g_1(t)\,dt\\
&=-\frac{\sqrt\epsilon}{\kappa}[n_1\times X]_0^S
+\frac{\sqrt\epsilon}{\kappa}\int_0^S n_{1,\tau}\times X\,d\tau
+\epsilon\int_0^S n_1\times a_{-1}\,d\tau.
\end{aligned}
\tag{18}
\]

Equations (15)–(16) give the pathwise bound

\[
\boxed{|I_0|+|I_1|\leq C(\sqrt\epsilon+\epsilon T).}
\tag{19}
\]

It holds even in the resonant sector and for a trajectory stopped before completing a transfer. In the frozen leading model, its first terms reduce to

\[
I_0^{\rm lead}=\frac{\sqrt\epsilon}{\kappa}
m\times(Y_{\rm out}-Y_{\rm in}),\qquad
I_1^{\rm lead}=\frac{\sqrt\epsilon}{\kappa}
m\times(X_{\rm out}-X_{\rm in}).
\tag{20}
\]

These endpoint primitives explain why a long angular crossover orbit need not accumulate a large leading vector-current pulse. The actual estimate (19) retains the change of the spin frame through its $\epsilon T$ remainder.

## Positive energy at actual incoming flux

For $T\leq c\epsilon^{-1/2}$, (19) gives $|I_0|^2+|I_1|^2\leq C_c\epsilon$ uniformly over the stopped compact crossover. The actual incoming section measure (9) has mass $O(\epsilon)$. Therefore

\[
\boxed{
\int\bigl(|I_0|^2+|I_1|^2\bigr)\,d\nu_\epsilon^{\rm in}
\leq C_c\epsilon^2,
\qquad T\leq c\epsilon^{-1/2}.
}
\tag{21}
\]

This is a positive estimate for actual stopped pulses with their actual stationary entry intensity. It needs no independence of the exterior evolution and the incoming invariant or phase. The corresponding conditional incoming second moment is $O(\epsilon)$ whenever the retained section has total flux bounded below by a positive multiple of $\epsilon$.

The bound is local to compact crossover geometry and the stated time window. It does not control later exterior exits, arbitrary numbers of transfers, or cross terms between successive pulses. Exact flux preservation and the phase shear retain the state that a repeated-encounter analysis must carry forward. The full filtered-current estimate and the stationary KPZ profile remain open.
