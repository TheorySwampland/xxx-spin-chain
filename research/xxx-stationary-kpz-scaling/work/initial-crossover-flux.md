# Initial background regularity in the actual crossover flux

Date: 2026-11-01. Status: exact initial-section flux bound with polynomial-window consequences, not independently reviewed. No numerical computation was performed.

The actual stationary incoming flux at an adjacent-gap crossover assigns arbitrarily small relative polynomial mass to bad background geometry in a polynomially long initial window. The estimate retains the unbounded two exterior currents in the coarea density. It applies to adjacent gaps, skipped-pair gaps, and a second near-antipodal defect outside the designated central triple.

This is an initial-section result. It does not assert that background margins persist under the flow, that later crossings see fresh spins, or that the defect cannot return. Those are separate inputs to the [rapid-return problem](pulse-return-roof.md).

## Section and exact speed

Use the iid coordinates of [the crossover flux calculation](crossover-flux-law.md):

\[
m=-n_1,\qquad
n_0=c_0m+\sqrt\epsilon\,x,\qquad
n_2=c_1m+\sqrt\epsilon\,y,
\]

\[
c_0=\sqrt{1-\epsilon|x|^2},\qquad
c_1=\sqrt{1-\epsilon|y|^2},\qquad
C=\overline x y=h+i\ell,\quad \rho=|C|,\quad
r=\log\frac{|y|}{|x|}.
\tag{1}
\]

Set

\[
s_0=|x|^2=\rho e^{-r},\qquad
s_1=|y|^2=\rho e^r,\qquad
d_0=1-c_0,\qquad d_1=1-c_1.
\]

The full gap vectors and the two exterior chiral currents are

\[
X=\frac{n_0+n_1}{\sqrt\epsilon}
=x-\frac{d_0}{\sqrt\epsilon}m,\qquad
Y=\frac{n_1+n_2}{\sqrt\epsilon}
=y-\frac{d_1}{\sqrt\epsilon}m,
\]

\[
a_L=\frac{n_{-1}+n_0}{1+n_{-1}\cdot n_0},
\qquad
a_R=\frac{n_2+n_3}{1+n_2\cdot n_3}.
\tag{2}
\]

Fix a section \(r=r_*\), and retain any subset of

\[
0<\rho_-\leq\rho\leq\rho_+,\qquad |r_*|\leq R,
\qquad
\boxed{\epsilon\rho_+e^R\leq\frac12.}
\tag{3}
\]

The lower radius may depend on the shell and does not enter the upper bounds below. The last condition keeps the positive tangent graphs in (1) uniformly regular.

The exact adjacent-gap equations, in physical time \(t=\epsilon\tau\), are

\[
X_\tau=-\frac{2\kappa Y}{|Y|^2}
+\sqrt\epsilon\,\kappa a_L,\qquad
Y_\tau=\frac{2\kappa X}{|X|^2}
-\sqrt\epsilon\,\kappa a_R.
\tag{4}
\]

They imply an exact speed formula that requires no exterior-current cutoff. Let
\(\mathfrak a=c_0+c_1+2c_0c_1\). Then

\[
\boxed{
\epsilon\dot r
=\kappa\mathfrak a\,\frac h{\rho^2}
+\kappa\epsilon
\frac{\mathfrak a}{(1+c_0)(1+c_1)}
-\kappa\sqrt\epsilon
\left[
\frac{c_0}{s_0}X\cdot a_L+
\frac{c_1}{s_1}Y\cdot a_R
\right].
}
\tag{5}
\]

To derive it without differentiating a moving tangent frame, use

\[
r=\frac12\log
\frac{d_1(2-d_1)}{d_0(2-d_0)},\qquad
\dot d_0=X\cdot X_\tau,\qquad
\dot d_1=Y\cdot Y_\tau.
\]

Thus
\(\epsilon\dot r=(c_1/s_1)\dot d_1-(c_0/s_0)\dot d_0\).
Also

\[
|X|^2=\frac{2s_0}{1+c_0},\qquad
|Y|^2=\frac{2s_1}{1+c_1},\qquad
X\cdot Y=h+\frac{\epsilon\rho^2}{(1+c_0)(1+c_1)}.
\]

Substitution of (4) gives (5). In particular the motion of \(m\) is already retained in the formula.

On (3), \(c_i\geq2^{-1/2}\), \(\mathfrak a\leq4\), and
\[
\frac{\mathfrak a}{(1+c_0)(1+c_1)}\leq1.
\]
Consequently

\[
\boxed{
|\epsilon\dot r|
\leq C\kappa
\left[
\frac{|h|}{\rho^2}+\epsilon
+\sqrt\epsilon\,\rho^{-1/2}e^{R/2}
(|a_L|+|a_R|)
\right].
}
\tag{6}
\]

This estimate is pointwise on the no-antipodal configuration set. The exterior currents can be arbitrarily large.

## Actual coarea measure

Write
\[
d\sigma=d\mu(m)\,dh\,d\ell\,d\alpha,
\qquad d\mu(m)=d\Omega(m)/(4\pi),
\]
and let \(\mu_{\rm ext}\) be the original product law of all spins outside \(\{0,1,2\}\). The exact equilibrium density is

\[
d\mu=
\frac{\epsilon^2}{32\pi^2}J_\epsilon(C,r)
\,d\sigma\,dr\,d\mu_{\rm ext},
\qquad
J_\epsilon=(c_0c_1)^{-1}.
\tag{7}
\]

For either crossing direction, the actual flux on \(r=r_*\) is

\[
d\nu_{\epsilon,\pm}
=\frac{\epsilon}{32\pi^2}
J_\epsilon(C,r_*)\,(\pm\epsilon\dot r)_+
\,d\sigma\,d\mu_{\rm ext}.
\tag{8}
\]

Let \(\nu_\epsilon^{\rm abs}=\nu_{\epsilon,+}+\nu_{\epsilon,-}\).
Every one-direction incoming measure, and every restriction of it by additional core or exterior cutoffs, is bounded by this bidirectional measure. Since \(J_\epsilon\leq2\) on (3), equation (6) is an integrable domination of the actual flux, rather than only its leading asymptotic density.

## Flux bound for an arbitrary initial bad event

Let \(\mathcal B\) be an event of the exterior spins, allowed to depend on the retained central parameters. Suppose

\[
\boxed{
\mathbb P_{\rm ext}(\mathcal B\mid m,C,\alpha,r_*)\leq p,
\qquad 0\leq p\leq1,
}
\tag{9}
\]

uniformly on the retained central section. This probability is under the conditional product equilibrium law before weighting by crossing speed.

The flux weights cannot simply be treated as independent of \(\mathcal B\). Conditional on the central triple, however,

\[
|a_L|=U_L^{-1/2},\qquad
|a_R|=U_R^{-1/2},
\tag{10}
\]

where each \(U\) is uniform on \([0,1]\). The two currents have this law even if \(\mathcal B\) involves their endpoint spins. For any event of conditional probability at most \(p\), the layer-cake bound gives

\[
\boxed{
\mathbb E_{\rm ext}[|a_L|\mathbf1_{\mathcal B}\mid{\rm core}]
\leq2\sqrt p,\qquad
\mathbb E_{\rm ext}[|a_R|\mathbf1_{\mathcal B}\mid{\rm core}]
\leq2\sqrt p.
}
\tag{11}
\]

For example,
\[
\mathbb E[|a_L|\mathbf1_{\mathcal B}]
\leq p+\int_1^\infty\min\{p,t^{-2}\}\,dt
=2\sqrt p.
\]
No independence between the event and the current is used.

Insert (9) and (11) into (6)–(8), then integrate the core. Polar coordinates \(C=\rho e^{i\theta}\) give

\[
\int\frac{|h|}{\rho^2}\,dh\,d\ell
=4(\rho_+-\rho_-),\qquad
\int dh\,d\ell\leq\pi\rho_+^2,
\]

\[
\int\rho^{-1/2}\,dh\,d\ell
\leq\frac{4\pi}{3}\rho_+^{3/2}.
\]

The \(m\) measure has mass one and \(\alpha\) has length \(2\pi\). Hence

\[
\boxed{
\nu_\epsilon^{\rm in}(\mathcal B)
\leq C\kappa\epsilon
\left[
(\rho_++\epsilon\rho_+^2)p
+\sqrt\epsilon\,e^{R/2}\rho_+^{3/2}\sqrt p
\right].
}
\tag{12}
\]

The constant is absolute after the section-coordinate normalization above. It is independent of the lower radius \(\rho_-\). Additional restrictions only decrease the left side; they need not preserve conditional independence.

If \(\mathcal B\) is independent of the two spins \(n_{-1},n_3\) conditional on the central triple, then (11) improves to \(2p\) for each current. In that case the last factor \(\sqrt p\) in (12) can be replaced by \(p\). The square-root version is the general estimate needed when bad geometry includes the boundary gaps themselves.

## Adjacent and skipped gaps in a polynomial window

Take any finite collection \(\mathcal P_n\) of tested pairs of distinct initial spins. Each tested pair must contain at least one exterior spin; its other endpoint may be another exterior spin or a prescribed direction determined by the central triple. This includes ordinary neighboring gaps, next-neighbor gaps in an untouched background sequence, and the skipped-pair gap joining an exterior neighbor to the next central background spin after a pair is removed.

For either sign \(\sigma=\pm1\), the normalized signed gap
\[
U_{ij}^{\sigma}=\frac{1+\sigma n_i\cdot n_j}{2}
\]
is uniform on \([0,1]\) under the conditional product law. The same is true if one endpoint is a fixed core direction. Thus, without requiring independence between the tested gaps,

\[
\mathbb P_{\rm ext}
\left(\min_{(i,j,\sigma)\in\mathcal P_n}U_{ij}^{\sigma}<b
\ \middle|\ {\rm core}\right)
\leq\min\{1,|\mathcal P_n|b\}.
\tag{13}
\]

Designated central defect gaps are excluded from this test. A pair of two prescribed core directions instead needs its own retained core margin; it is not an iid event. The pair \((n_0,n_2)\) on the central positive graph is already far from antipodal under (3).

Suppose

\[
|\mathcal P_n|\leq C_0n^A,\qquad
\rho_+\leq n^{B_\rho},\qquad
e^R\leq n^{B_r},
\qquad A,B_\rho,B_r\geq0.
\tag{14}
\]

An untouched window of length \(O(n^A)\) with its neighboring and next-neighbor comparisons has this pair count. Apply (12) with \(b=n^{-K}\), \(K\geq A\). For sufficiently large \(n\) satisfying (3),

\[
\boxed{
\begin{aligned}
\nu_\epsilon^{\rm in}(\mathcal B_{n,K})
\leq C\kappa\epsilon\big[
&n^{A+B_\rho-K}
+\epsilon n^{A+2B_\rho-K}\\
&+\sqrt\epsilon\,
n^{(A+3B_\rho+B_r-K)/2}
\big].
\end{aligned}
}
\tag{15}
\]

In particular, for any prescribed \(q>0\), the explicit choice

\[
\boxed{
K>A+3B_\rho+B_r+2q
}
\tag{16}
\]

gives

\[
\boxed{
\nu_{\epsilon_n}^{\rm in}(\mathcal B_{n,K})
\leq C_q\kappa\,\epsilon_n n^{-q},
\qquad \epsilon_n=2^{-n},
}
\tag{17}
\]

for all sufficiently large \(n\). The exponential shell scale guarantees (3) for every fixed polynomial core. In fact (15) and the choice (16) work whenever (3) holds and \(\epsilon\leq1\); no exponential estimate is needed to absorb the exterior-current bias.

The bound permits any fixed finite polynomial losses in the core parameters. It does not use a conditional iid statement under the incoming flux itself: that law is biased by (8), and the bias is exactly what (11) controls.

## A second defect at a comparable scale

Let a second-defect event require one of the tested background gaps to satisfy

\[
U_{ij}^{\sigma}<t_n,\qquad
t_n\leq C_1\epsilon_n^\beta n^D,\qquad \beta>0,
\tag{18}
\]

outside the designated central defect. Equation (13) gives
\(p\leq C\epsilon_n^\beta n^{A+D}\). Substitution into (12) yields

\[
\boxed{
\begin{aligned}
\nu_{\epsilon_n}^{\rm in}(\mathcal B_n^{(2)})
\leq C\kappa\epsilon_n\big[
&\epsilon_n^\beta n^{A+D+B_\rho}
+\epsilon_n^{\beta+1}n^{A+D+2B_\rho}\\
&+\epsilon_n^{(\beta+1)/2}
n^{(A+D+3B_\rho+B_r)/2}
\big].
\end{aligned}
}
\tag{19}
\]

Thus, with
\[
\beta_*=\min\{\beta,(\beta+1)/2\}>0,
\]
the right side is at most
\(C\kappa\epsilon_n^{1+\beta_*}n^{M_0}\) for an explicit finite polynomial exponent, for example
\[
M_0=\max\{A+D+2B_\rho,\ (A+D+3B_\rho+B_r)/2,\ 0\}.
\]
Consequently

\[
\boxed{
\nu_{\epsilon_n}^{\rm in}(\mathcal B_n^{(2)})
\leq C_q\kappa\,\epsilon_n n^{-q}
\quad\text{for every fixed }q>0
}
\tag{20}
\]

after increasing the shell threshold.

Two meanings of comparable scale are covered. A crossover-sized background gap of order \(\epsilon_n\) corresponds to \(\beta=1\), giving an \(O(\epsilon_n^2)\) bound up to polynomial factors. A current of order \(\epsilon_n^{-1}\) has
\[
|g|^2=(1-U)/U,
\]
so its gap is of order \(\epsilon_n^2\), corresponding to \(\beta=2\). The general boundary-biased bound is then \(O(\epsilon_n^{5/2})\) up to polynomial factors. For a second defect wholly beyond the two flux-weight endpoints, the independence refinement after (12) improves this to \(O(\epsilon_n^3)\).

## Scope for iterating a transfer

The estimate proves that one actual incoming crossover section has flux-small initial exceptional sets for every polynomial window and polynomial regularity threshold of the stated type. The untouched spins are sampled from the original product equilibrium law before the coarea speed is inserted; the resulting nonuniform incoming law has been retained throughout.

It does not prove that those initial gaps remain regular until the defect reaches them. It does not control a second defect created dynamically, assert independence of later incoming configurations, or identify successive local spectral zeros with one uniformly isolated thermodynamic zero. In particular, lower bounds on individual background gaps do not by themselves bound the reduced monodromy trace away from zero uniformly in window length.

To use (17)–(20) in the [polynomial-horizon return argument](pulse-return-roof.md), a separate deterministic or probabilistic propagation theorem must carry the initial margins through the needed transfers and relate every rapid return to one of the bounded initial exceptional events or another flux-small event. The present result supplies the initial-flux input to that theorem, and nothing about dynamical persistence or returns is assumed.
