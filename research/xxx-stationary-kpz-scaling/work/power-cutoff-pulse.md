# A uniform pulse estimate with power cutoffs

Date: 2026-11-01. Status: explicit cutoff-uniform source and pulse bounds for the selected chiral flow, not independently reviewed. No numerical computation was performed.

The original scattering domain has a fixed polynomial dependence on its regularity cutoff. This permits a power cutoff $b_0=\epsilon^{k_0}$ and a power horizon $h=\epsilon^{1-a}$ in the stationary pulse decomposition. The degree is derived below from the actual coordinate formulas; it is not inferred by substituting powers of $\epsilon$ into a theorem stated only for polynomial shell cutoffs.

All clocks in this note are unit clocks. A fixed $\kappa>0$ changes constants and time units.

## A one-parameter domain

For $0<b<1/4$, use the original four-spin notation $p,u,v,w$ and set

\[
A=1+p\cdot u,\quad B=1-w\cdot u,\quad D=1+p\cdot w,
\quad c=2/D,\quad F=AB,
\]

\[
x=\tfrac12\log(A/B),\qquad
H^2=cAB,\qquad \mathcal K=|P|^2/c.
\tag{1}
\]

Take the full cylinder angle, $|x|<\log(4/b)$, $b^4<\mathcal K<64$, and lower bounds $b$ on $D$ and the two outer denominators $1+n_{-2}\cdot p$, $1+w\cdot n_3$. Fixed factor changes in these levels allow regular coarea choices. This domain contains the original dyadic shell source with its exterior-good event at margin $2b$.

The exact inequality $A+B\geq D/2$ and the bound on $A/B$ give

\[
A,B\geq c_1b^3,\qquad H^2\geq c_1b^3.
\]

The momentum and tangent vector $\pi$ consequently obey

\[
\boxed{
c_1b^2\leq|P|\leq C_1b^{-1/2},\qquad
c_1b^2\leq|\pi|\leq C_1b^{-2}.
}
\tag{2}
\]

Here $|\pi|^2=\mathcal K/F$ and $|P|^2=H^2|\pi|^2$. On the antipodal branch,

\[
v=-\sqrt{1-\epsilon^2|\pi|^2}\,u+\epsilon\pi,
\qquad Q=(u+v)/\epsilon.
\tag{3}
\]

For $\epsilon\leq c_2b^{10}$, the square root is separated from zero, $|Q|$ is comparable to $|\pi|$, and $1+v\cdot w\geq B/2\geq c_2b^3$. These constants are uniform in $b,\epsilon$.

## A fixed coordinate degree

Use the smooth covector representatives

\[
E_1=H^2\nabla x
=\frac{P_u(p+w)+(p\times w)\times u}{D},
\qquad E_2=u\times E_1,
\qquad P_i=\pi\cdot E_i.
\tag{4}
\]

Their first $u$ derivatives are bounded by $Cb^{-1}$, their first $p,w$ derivatives by $Cb^{-2}$, and their second derivatives by $Cb^{-3}$. This follows directly by differentiating (4): its numerator is a fixed smooth polynomial on the product of spheres and its only denominator is $D$. No derivative order grows with the observation time or the number of transfers.

In scaled time $t=\epsilon\tau$, compare the exact pair equations with the frozen cylinder vector field at the same $(u,\pi,p,w)$. The following deliberately coarse bounds suffice:

\[
|Q-\pi|\leq C\epsilon b^{-4},\qquad
|u_\tau-u_\tau^{\rm cyl}|\leq C\epsilon b^{-8},
\qquad
|\pi_\tau-\pi_\tau^{\rm cyl}|\leq C\epsilon b^{-10}.
\tag{5}
\]

For the second bound, apply the derivative estimate for $Q/|Q|^2$ on $|Q|\geq c b^2$ to the first bound. The exact right-current difference has denominator $B(1+v\cdot w)$ and numerator linear in $v+u$, giving $C\epsilon b^{-8}$. Projecting $Q$ tangentially adds terms bounded by $|u_\tau-u_\tau^{\rm cyl}||Q|$ and $|Q-\pi||u_\tau^{\rm cyl}|$, at most $C\epsilon b^{-10}$. This proves the third bound without a time-integrated stability estimate.

The exterior endpoints obey

\[
|p_\tau|+|w_\tau|\leq C\epsilon b^{-3/2}.
\tag{6}
\]

Combining (4)–(6), and using exact conservation of $P$ in the frozen cylinder, gives $|P_\tau|\leq C\epsilon b^{-12}$. The $u$ differential of the complex cylinder coordinate has norm $H^{-1}\leq Cb^{-3/2}$. Its parameter differentials in horizontal spinor gauges are bounded by $Cb^{-3}$: differentiate the logarithmic spinor ratio, whose relevant overlaps are bounded below by powers of $b$ from (1). Hence

\[
\boxed{
|P_\tau|+|\zeta_\tau-V(P)|\leq C\epsilon b^{-12},
\qquad V(P)=-2P/|P|^2.
}
\tag{7}
\]

The imaginary coordinate is lifted continuously along the path; no phase reset is used. On the retained annulus $\|DV\|\leq Cb^{-4}$. Integrating (7) therefore proves, up to the actual first exit,

\[
\boxed{
|x(T)-x(0)-V_x(P(0))T|
\leq C\epsilon b^{-16}(T+T^2).
}
\tag{8}
\]

This estimate uses the conserved momentum of the frozen translation. It contains no exponential in $b^{-1}T$.

## Residence and section density

Since $|P|\leq Cb^{-1/2}$, survival in the strip for scaled time $T\geq1$ implies

\[
\boxed{
|\cos\psi|\leq Cb^{-18}(T^{-1}+\epsilon T),
\qquad P=|P|(\cos\psi,\sin\psi).
}
\tag{9}
\]

This includes a harmless bound on $\log(4/b)$. Conditional uniformity of the initial tangent angle gives the same upper bound, capped at one, for the bulk residence probability. It is a deterministic survival implication, so evolving exterior spins need not be independent of that angle.

The exact strip coarea formula from [the original entry note](pulse-entry-tracking-flux.md), together with (7), gives

\[
\boxed{
d\nu_{\epsilon,b}^{\rm strip}
\leq C\epsilon b^{-13}(|\cos\psi|+\epsilon)
\,dy\,d\mathcal K\,d\psi\,d\mu_{\rm ext}.
}
\tag{10}
\]

Indeed $c\leq2/b$, the pair Jacobian is at most two, the leading speed is at most $Cb^{-2}|\cos\psi|$, and the physical speed remainder is bounded by $Cb^{-12}$.

For the slow kinetic faces, $|\dot{\mathcal K}|\leq Cb^{-13}$ by (7) and (6). The remaining exterior faces have bounded conditional first normal-velocity moment. At an outer-bond face the one extra unretained current has conditional first moment two, exactly as in [the incoming pulse calculation](scattering-pulse-bound.md). Thus

\[
\boxed{\nu_{\epsilon,b}^{\rm other}(1)\leq C\epsilon^2b^{-14}.}
\tag{11}
\]

No bound on that unretained current is assumed pointwise.

## Positive pulse bound

The pulse source remains the dyadic-shell current, so its amplitude is at most $2/\epsilon$ even when the surrounding scattering domain is larger. If $A_{\epsilon,T}$ is its absolute impulse stopped at exit or physical time $\epsilon T$, then $A_{\epsilon,T}\leq2(T\wedge\sigma)$.

Integrating (9) against (10) bounds the unnormalized strip survival flux by

\[
C\epsilon b^{-49}
\left[(T^{-1}+\epsilon T)^2
+\epsilon(T^{-1}+\epsilon T)\right].
\]

Layer integration, and (11) for the other faces, yield

\[
\boxed{
\int A_{\epsilon,T}^2\,d\nu_{\epsilon,b}
\leq C\epsilon b^{-50}\log(e+T),
\qquad 1\leq T\leq\epsilon^{-1/2}.
}
\tag{12}
\]

Before restricting $T$, the strip bound is $C\epsilon b^{-49}$ times

\[
\log(e+T)+\epsilon T^2+\epsilon^2T^4
+\epsilon T+\epsilon^2T^3.
\]

Every extra term is bounded in the range of (12). The other faces contribute at most $C\epsilon^2b^{-14}T^2$. Thus the time range and the polynomial degree are both uniform, rather than an unspecified $b$-dependent comparison window.

The original bad-exterior part has squared norm at most $Cb$ on each shell. The late-age source has squared norm at most

\[
Cb^{-18}(T^{-1}+\epsilon T).
\tag{13}
\]

The initial Abel overhang has squared norm at most

\[
C\eta^2\epsilon^2b^{-18}(T+\epsilon T^3)
\leq C\eta^2\epsilon^2b^{-18}T
\tag{14}
\]

in the range of (12). Equations (12)–(14) follow with the actual shell indicator; they are sufficient for the stationary pulse decomposition.

## Source discard at power scales

Take $b_0=\epsilon^{k_0}$, $T=\epsilon^{-a}$, with $0<a<1/2$ and $10k_0<1$. A common exponent

\[
\boxed{m=64}
\tag{15}
\]

dominates every source and pulse constant above. In particular the squared late-age and bad-geometry remainder is bounded by

\[
C[\epsilon^{k_0}+\epsilon^{a-mk_0}
+\epsilon^{1-a-mk_0}],
\tag{16}
\]

while diagonal pulse energy is at most $C\epsilon^{1-mk_0}\log(e/\epsilon)$.

For a tracking window with $O(\epsilon^{-f})$ fresh initial gap tests, a later fine margin $b=\epsilon^k$, and an angular discard $|\cos\psi|\leq\epsilon^{d_0}$, the original incoming flux bounds are

\[
\boxed{
\begin{aligned}
\nu(\text{angular discard})
&\leq C[\epsilon^{1+2d_0-mk_0}
+\epsilon^{2+d_0-mk_0}],\\
\nu(\text{initial fine-gap failure})
&\leq C\epsilon^{1+k-f-mk_0},\\
\nu(\text{nonstrip origin})
&\leq C\epsilon^{2-mk_0}.
\end{aligned}
}
\tag{17}
\]

The gap bound is a conditional iid union bound at the original section, multiplied by (10). It does not use a product law at a stopping time.

A slow-boundary collar of width $\Delta=\epsilon^c$ has incoming flux at most $C\epsilon^{1+c-mk_0}$. It excludes a slow-face exit and reentry during $h=\epsilon^{1-a}$ if

\[
\boxed{4k_0<c<1-a-mk_0.}
\tag{18}
\]

The first inequality keeps the collar inside a fixed factor enlargement of every slow-domain margin, including the kinetic lower endpoint $b_0^4$. The second makes its width larger than the possible slow-variable drift $C\epsilon^{1-a-mk_0}$.

## Exponent needed by the roof inequality

Suppose the actual first-return estimate is $\nu(\tau<h)\leq C\epsilon^{1+\rho}$. The already proved positive roof inequality and (12) then give

\[
\boxed{
\int\frac{A_{\epsilon,T}^2}{\tau}\,d\nu
\leq C[\epsilon^{a-mk_0}\log(e/\epsilon)
+\epsilon^{\rho-a}].
}
\tag{19}
\]

The second term uses $A_{\epsilon,T}^2/\tau\leq4\epsilon^{-1-a}$, including arbitrarily short roofs. A positive high-amplitude tail therefore requires

\[
a>mk_0,\qquad \rho>a,
\tag{20}
\]

in addition to the deterministic power-window tracking conditions and the source conditions above. The fine margin $k$ does not enter $m k_0$: it is used only to prove the return estimate, not to redefine the pulse domain or its current source.
