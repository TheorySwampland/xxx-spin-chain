# Sign and phase transmission through adjacent small gaps

Date: 2026-11-01. Status: controlled local crossover and matching calculation, not independently reviewed. The batch stopped at Owner's quota threshold. No numerical computation was performed.

A singular bond can transfer into its neighbor without reversing the longitudinal cylinder momentum at leading order. The crossover retains a complex invariant and a deterministic phase shear. It emits the spin encountered by the defect into the vacated background site. These conclusions concern a controlled local transfer with regular exterior currents; they are not a uniform theorem for a growing number of transfers or a no-return theorem for the full chain.

## Exact adjacent-gap equation

Use the chiral field $\mathsf Bn_j=\kappa(a_{j-1}-a_j)$, with $a_j=(n_j+n_{j+1})/(1+n_j\cdot n_{j+1})$. At three consecutive spins put

\[
n_0+n_1=\sqrt\epsilon X,
\qquad n_1+n_2=\sqrt\epsilon Y,
\qquad t=\epsilon\tau,
\qquad J=n_0+n_1+n_2.
\tag{1}
\]

Let $a_L=a_{-1}$ and $a_R=a_2$ be the exterior currents. The exact equations are

\[
\boxed{
X_\tau=-\frac{2\kappa Y}{|Y|^2}+\sqrt\epsilon\kappa a_L,
\qquad
Y_\tau=\frac{2\kappa X}{|X|^2}-\sqrt\epsilon\kappa a_R,
\qquad J_\tau=\epsilon\kappa(a_L-a_R).
}
\tag{2}
\]

The unit-spin constraints also give

\[
|J|^2=1+2\epsilon X\cdot Y,
\quad J\cdot X=\sqrt\epsilon(|X|^2/2+X\cdot Y),
\quad J\cdot Y=\sqrt\epsilon(|Y|^2/2+X\cdot Y).
\tag{3}
\]

Thus the limiting $X,Y$ are tangent to a fixed unit vector $m$, and the three spins approach $(m,-m,m)$. On a fixed compact annulus with bounded exterior currents, (2) converges to

\[
\boxed{X_\tau=-2\kappa Y/|Y|^2,
\qquad Y_\tau=2\kappa X/|X|^2.}
\tag{4}
\]

This is the regime where both adjacent gaps have order $\epsilon$, while their product has order $\epsilon^2$.

## Invariant and explicit solution

Identify the oriented tangent plane at $m$ with $\mathbb C$, and write $x,y$ for $X,Y$. Then

\[
C=\overline x y=h+i\ell,
\qquad h=X\cdot Y,
\qquad \ell=m\cdot(X\times Y)
\tag{5}
\]

is conserved by (4). For $C\ne0$ the solution is

\[
\boxed{
x(\tau)=x(0)e^{-2\kappa\tau/\overline C},
\qquad
y(\tau)=y(0)e^{2\kappa\tau/C}.
}
\tag{6}
\]

Consequently, with $r=\log(|y|/|x|)$ and $\alpha=\arg x$,

\[
\boxed{r_\tau=\frac{4\kappa h}{|C|^2},
\qquad \alpha_\tau=-\frac{2\kappa\ell}{|C|^2}.}
\tag{7}
\]

For $h<0$, $|X|$ grows and $|Y|$ decreases: the high current moves from bond $(0,1)$ to bond $(1,2)$. The sign $h>0$ gives the reverse transfer. At $h=0$ there is no longitudinal transfer in this leading system. It must not be discarded as a uniformly fast case.

The laboratory invariants have exact error equations under (2):

\[
\partial_\tau(X\cdot Y)
=\sqrt\epsilon\kappa(a_L\cdot Y-a_R\cdot X),
\]

\[
\partial_\tau(X\times Y)
=\sqrt\epsilon\kappa(a_L\times Y-X\times a_R).
\tag{8}
\]

These identities are the basis for the growing-overlap control below.

## Controlled logarithmic overlap

Fix $0<\gamma<1/2$, a compact annulus for $|C|$, and a nonresonance margin $|h|\geq h_*>0$. Set

\[
L_\epsilon=2\gamma\log(1/\epsilon).
\]

Consider a right-going transfer entering at $r=L_\epsilon$ and leaving at $r=-L_\epsilon$. Use the exact tangent coordinates at $m=-n_1$ from [the crossover flux calculation](crossover-flux-law.md); their moduli have orders $\epsilon^{\pm\gamma}$ on the two matching sections. Assume the two exterior currents remain bounded on this interval, stopping the actual chain if this condition fails. On a fixed finite ring with all other initial bonds uniformly regular, a first-exit argument provides this condition for the shrinking physical interval considered here.

On this overlap region, the exact tangent equations give

\[
C_\tau=O(\epsilon^{1/2-\gamma}),\qquad
r_\tau=4\kappa h/|C|^2+O(\epsilon^{1/2-\gamma}),
\]

\[
\alpha_\tau=-2\kappa\ell/|C|^2+O(\epsilon^{1/2-\gamma}).
\tag{9}
\]

The tangent frame may be parallel transported with $m$; its total change has the same small order integrated in time. To obtain (9), use (8), $|X|,|Y|\leq C\epsilon^{-\gamma}$, and the exact unit-spin constraints. The normal components in the tangent parametrization have relative size $O(\sqrt\epsilon\max\{|X|,|Y|\})$. Dividing each exterior forcing in (2) by the corresponding tangent modulus costs at most $O(\epsilon^{-\gamma})$. All errors are therefore of the displayed order. The possible normal-square corrections are $O(\epsilon^{1-2\gamma})$ and smaller.

Nonresonance makes $r$ monotone for small $\epsilon$. Integrating (9) until the outgoing section yields

\[
C_{\rm out}=C_{\rm in}
+O(\epsilon^{1/2-\gamma}\log(1/\epsilon)),
\]

\[
\boxed{
\alpha_{\rm out}-\alpha_{\rm in}
=-\frac{\ell_{\rm in}}{2h_{\rm in}}
(r_{\rm out}-r_{\rm in})
+O(\epsilon^{1/2-\gamma}\log^2(1/\epsilon)).
}
\tag{10}
\]

The elapsed scaled time is

\[
\tau_{\rm out}-\tau_{\rm in}
=\frac{|C_{\rm in}|^2}{4\kappa h_{\rm in}}
(r_{\rm out}-r_{\rm in})
+O(\epsilon^{1/2-\gamma}\log^2(1/\epsilon)).
\tag{11}
\]

In particular the physical transfer time has order $\epsilon\log(1/\epsilon)$ for fixed nonresonant data. The phase change generally grows logarithmically; there is no phase-independent limiting orientation update.

## Matching the two cylinder charts

For the incoming defect pair $(n_0,n_1)$, the right puncture is the spin $n_2$. The old cylinder coordinate has, near that puncture, the local form minus the logarithm of an oriented tangent coordinate of $n_0-n_2$. For the outgoing pair $(n_1,n_2)$, the left puncture is $-n_0$, and the new coordinate is plus the logarithm of an oriented tangent coordinate of $n_1+n_0$.

At the incoming overlap, $|X|/|Y|\to0$ and

\[
n_0-n_2=\sqrt\epsilon(X-Y),
\qquad (n_0+n_1)/\epsilon=X/\sqrt\epsilon.
\]

The canonical radial and angular contractions in the old chart therefore give

\[
P_x^{\rm old}=h+o(1),\qquad P_y^{\rm old}=-\ell+o(1).
\]

At the outgoing overlap, $|Y|/|X|\to0$, and the new sphere orientation is based at $-m$. Its oriented complex coordinate is the conjugate of the coordinate based at $m$. Contracting $(n_1+n_2)/\epsilon=Y/\sqrt\epsilon$ with the new radial and angular vectors gives the same pair:

\[
\boxed{
(P_x,P_y)_{\rm old}\longrightarrow(h,-\ell)
\longleftarrow(P_x,P_y)_{\rm new}.
}
\tag{12}
\]

More quantitatively the geometric matching error is
$O(\epsilon^{2\gamma}+\epsilon^{1/2-\gamma})$ on fixed regular exterior sets. The first term is the ratio of the small and large adjacent pair sums; the second is the distance to the puncture. Together with (10), this gives transmission with error

\[
O(\epsilon^{2\gamma}
+\epsilon^{1/2-\gamma}\log^2(1/\epsilon)).
\tag{13}
\]

For example $\gamma=1/6$ makes both powers $1/3$. The constants depend on the nonresonance margin and exterior regularity; their uniformity as either degenerates is not asserted.

In particular the longitudinal sign is transmitted, rather than reflected, through this crossover. The emitted background spin satisfies

\[
\boxed{n_{0,\rm out}=n_{2,\rm in}+o(1)}
\tag{14}
\]

for a right-going transfer, while the new defect pair is near $(-n_{2,\rm in},n_{2,\rm in})$. Thus the leading background update is a local permutation: the encountered spin fills the vacated site. Its new left background gap is the old skipped-pair gap between $n_{-1}$ and $n_2$.

The stationary flux and the retained phase are evaluated separately in [the crossover flux law](crossover-flux-law.md). In particular that law does not resample $C$ or the outgoing phase. Its actual stopped pulse bound also remains valid near $h=0$, where the nonresonant crossing theorem above does not apply.

## Scope beyond one transfer

The calculation proves a local sign/phase transfer, and can be concatenated a fixed finite number of times while the required regularity and nonresonance conditions hold. It does not establish uniformity over a growing number of crossings, nor control exterior deterioration, new nearby defects, or accumulated matching errors on a long physical time interval.

A conserved finite-ring trace zero supplies a candidate exact version of the transmitted momentum; see [the defect spectral invariant](defect-spectral-invariant.md). Its thermodynamic isolation is still unproved. Thus monotone propagation through arbitrarily many fresh spins, and the no-return estimate required by the positive pulse response, remain continuation targets rather than conclusions of this note.
