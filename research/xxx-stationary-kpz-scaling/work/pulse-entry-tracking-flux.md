# Tracking data at the original pulse entry

Date: 2026-11-01. Status: quantitative source matching for the actual stationary pulse domains, not independently reviewed. No numerical computation was performed.

The defect-tracking construction can start at the incoming section of the original pulse domain $D_n$. It does not need a change from this section to a crossover section. The actual strip flux controls longitudinal grazing and initial background defects. An additional exponentially thin collar removes rapid exits and reentries through the slow boundary faces while the defect is still in the original strip.

## Domain and source coordinate

Use $\epsilon=2^{-n}$ and the admissible domains of [the stationary pulse construction](stationary-current-pulse.md). Keep their original cutoff $b_{0,n}\asymp n^{-K_0}$ fixed. Their global defining coordinates can be chosen as

\[
|x|<L_n,\qquad \mathcal K_{-,n}<\mathcal K<\mathcal K_{+,n},
\tag{1}
\]

together with lower bounds of order $b_{0,n}$ on $1+p\cdot w$, $1+n_{-2}\cdot p$, and $1+w\cdot n_3$. Here

\[
x=\frac12\log\frac{1+p\cdot u}{1-w\cdot u},\qquad
c=\frac2{1+p\cdot w},\qquad
\mathcal K=\frac{|P|^2}{c},
\]

\[
p=n_{-1},\quad u=n_0,\quad v=n_1,\quad w=n_2,
\qquad u+v=\epsilon Q.
\tag{2}
\]

The full angular circle is retained. The cylinder angle can be expressed in local charts without making chart boundaries into boundaries of $D_n$. One may take $L_n=O(\log n)$, $\mathcal K_{-,n}\asymp b_{0,n}^4$, and an upper endpoint fixed sufficiently large to contain the shell source in its interior. Boundary levels may be chosen in fixed factor intervals in the full-measure sets provided by coarea. This is a choice within the original domain construction, with the same pulse decomposition and polynomial constant bounds.

There are fixed exponents $B_0,M_0<\infty$, depending only on this original domain family, such that throughout its closure

\[
n^{-B_0}\leq |P|\leq n^{B_0},\qquad
|Q|\leq n^{B_0},
\tag{3}
\]

after increasing $B_0$ to absorb constants and finitely many small $n$. All coordinate densities, source constants, and derivatives used below are bounded by $Cn^{M_0}$. Later background cutoffs and angular cutoffs do not change these fixed exponents.

## Actual strip flux

Write $P=\sqrt{c\mathcal K}(\cos\psi,\sin\psi)$. Formula (9) of [the incoming pulse calculation](scattering-pulse-bound.md) is the exact actual-flow coarea density on $x=sL_n$:

\[
d\nu_{n,s}^{\rm strip}
=\frac{\epsilon c}{32\pi^2}J_\epsilon
[-sV_x(P)-\epsilon s r_\epsilon]_+
\,dy\,d\mathcal K\,d\psi\,d\mu_{\rm ext},
\]

\[
V_x(P)=-\frac{2\kappa\cos\psi}{|P|},\qquad
J_\epsilon=\left(1-\frac{\epsilon^2\mathcal K}{F(u)}\right)^{-1/2},
\qquad |r_\epsilon|\leq Cn^{M_0}.
\tag{4}
\]

All exterior-current coefficients needed for $r_\epsilon$ are controlled by the original domain's outer-bond conditions. Consequently, with a possibly larger fixed $M_0$,

\[
d\nu_n^{\rm strip}
\leq C\kappa\epsilon n^{M_0}
(|\cos\psi|+\epsilon)
\,dy\,d\mathcal K\,d\psi\,d\mu_{\rm ext}.
\tag{5}
\]

Fixed clock-dependent constants can be absorbed into $C$ when $\kappa$ is held fixed. The other incoming faces have total flux at most $C\epsilon^2n^{M_0}$, by the same incoming-pulse calculation. This includes the kinetic and exterior faces; their leading normal velocity vanishes for the frozen fast translation.

For $0<\delta\leq1/2$, integrating (5) over $|\cos\psi|\leq\delta$ gives

\[
\boxed{
\nu_n^{\rm strip}(|P_x|/|P|\leq\delta)
\leq C\epsilon n^{M_0}(\delta^2+\epsilon\delta).
}
\tag{6}
\]

The square in the leading term comes from the actual incoming longitudinal-speed weight. There is no uniform angular Palm assumption.

## Initial reduced background

Remove the two central defect spins from an initial finite tracking window. Test neighboring gaps in its remaining ordered background, and the artificial end-to-end overlap needed for [the buffered marker](buffered-defect-marker.md). The reduced bridge $p,w$ is already regular by the original domain. The finitely many original outer conditions are also already stronger than the later fine cutoff.

Every other tested pair has at least one fresh iid uniform endpoint after conditioning on the core variables in (4). For such a pair, its squared spinor overlap is uniform on $[0,1]$. If there are at most $Cn^F$ tests and the desired initial margin is $4b_n$, then their conditional union probability is at most $Cn^Fb_n$.

The estimate is valid even when tests share endpoints: only a union bound is used. The factor in (5) is uniformly bounded by a polynomial before the remaining exterior variables are integrated. Hence

\[
\boxed{
\nu_n^{\rm strip}(\text{some tested initial gap}<4b_n)
\leq C\epsilon n^{M_0+F}b_n.
}
\tag{7}
\]

This statement concerns the original strip section. [The separate crossover flux calculation](initial-crossover-flux.md) proves an analogous statement when the initial section is a crossover, but is not needed to transfer (7).

## Collar of the slow boundary

Let $f_1,\ldots,f_r$ denote the finitely many slow defining variables: $\mathcal K$ and the three exterior scalar products in (1)–(2). Remove strip entries for which any $f_j$ lies within

\[
\Delta_n=\epsilon^{1/4}
\tag{8}
\]

of one of its defining levels. These collar sets have strip flux bounded by

\[
\boxed{
\nu_n^{\rm strip}(\text{slow collar})
\leq C\epsilon^{5/4}n^{M_0}.
}
\tag{9}
\]

For $\mathcal K$, this follows from its explicit Lebesgue density in (4). For $p\cdot w$, use the uniform dot-product law and the polynomial bound on $cJ_\epsilon$. For either outer bond, condition on its core endpoint and use the uniform fresh-spin dot-product law. Restrictions defining the remaining faces only decrease these integrals. Thus no unproved bound on an arbitrary chart boundary is used.

While the tracked defect remains in the original strip and in a slightly enlarged original domain, the moving-cylinder equations give $|\dot f_j|\leq Cn^{M_1}$ for some fixed $M_1$. In particular the fast kinetic translation contributes zero to $\dot{\mathcal K}$; its actual remainder and the motion of the exterior variables are polynomially bounded. On the horizon $h_n=\epsilon n^A$,

\[
\sup_{t\leq h_n}|f_j(t)-f_j(0)|
\leq C\epsilon n^{A+M_1}=o(\Delta_n).
\tag{10}
\]

For a collar-good entry, no slow face can therefore cause an exit or a reentry before the first strip exit or the first stopped geometric failure. An enlargement by the collar width stays inside the original polynomial regularity region, so the estimate does not assume the conclusion at the boundary.

This exclusion is necessary: monotonicity of $x$ alone would not prevent a trajectory arbitrarily close to a slow face from leaving and reentering through that face.

## Choice of source cutoff

Fix a desired exponent $q>0$ and the physical horizon exponent $A$ first. The original domain gives $B_0,M_0$ in (3)–(5). Choose a fixed angular exponent $D$ such that $2D>M_0+q$, and retain $|P_x|/|P|>n^{-D}$.

Choose a tracking-window exponent $F$ from $A$ and the original momentum annulus. The [tracking argument](uniform-defect-tracking.md) takes such a window independently of the later fine-gap exponent. Now choose $b_n\asymp n^{-K}$ with $K>M_0+F+q$ and small enough in value relative to the original cutoff. Combining (6), (7), (9), and the nonstrip flux gives

\[
\boxed{
\nu_n(\text{discarded originating entry})
\leq C\epsilon n^{-q}.
}
\tag{11}
\]

All exponentially small terms absorb every fixed polynomial. The retained entries have the original polynomial momentum annulus, a polynomially nonzero longitudinal sign, a regular reduced background with room for a later factor-four margin loss, and a slow-boundary collar. The [buffered marker](buffered-defect-marker.md) starts at $|q_*(0)-1|\leq\epsilon\operatorname{poly}(n)$ by its single-defect local identification.

The initial choice of $D$ or $K$ may make comparison constants larger fixed powers of $n$. It does not alter the original pulse decomposition or the horizon condition $A>M+2$ in [the roof estimate](pulse-return-roof.md). In particular no change of source section, renewal assumption, or independence after an entrance has been used.
