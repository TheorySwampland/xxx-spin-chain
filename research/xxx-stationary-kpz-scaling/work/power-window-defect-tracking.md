# Power-window tracking and rapid return

Date: 2026-11-01. Status: cutoff-uniform local estimate, stopped deterministic tracking theorem, and actual first-return flux theorem; not independently reviewed. No numerical computation was performed.

The directional-defect construction extends from a polynomial in the shell index to a sufficiently small positive power of the inverse defect amplitude. The required local error has one fixed algebraic degree in the inverse regularity and momentum cutoffs. This degree is fixed before any power exponent is chosen. The iteration uses the same open-window spectral zero and additive background updates, so the degree does not grow with the number of transfers.

Combined with the original-section estimate in [the power-cutoff pulse construction](power-cutoff-pulse.md), this gives an actual rapid-return flux with a positive power gain larger than the chosen pulse-horizon exponent. The current consequence is developed separately from this geometric statement.

## A uniform local degree

Use the selected chiral equation and the cylinder conventions of [the polynomial-window construction](uniform-defect-tracking.md). Set

\[
0<b\leq\tfrac14,\qquad
0<p_-\leq1\leq p_+,\qquad 0<h_-\leq p_-,
\]

\[
\Lambda=2+b^{-1}+p_++p_-^{-1}+h_-^{-1},
\qquad L_\epsilon=1+\log(1/\epsilon).
\tag{1}
\]

Here ordinary and reduced-background normalized gaps are at least $b$, the retained momentum modulus lies between $p_-$ and $p_+$, and the absolute longitudinal momentum is at least $h_-$. The clock is fixed; constants below may depend on it.

There exist absolute finite integers $D,G$ and constants $C,c>0$ with the following property. They are independent of $b,p_\pm,h_-,\epsilon$, the observation horizon, the window size, and the number of completed transfers. On the outer cylinder, writing $d=\min(1+p\cdot u,1-w\cdot u)$ and assuming $\epsilon(1+p_+)/d\leq c$,

\[
\begin{aligned}
\left|P_\tau\right|
&\leq C\kappa b^{-3}(1+p_+)^2\frac\epsilon d,\\
\left|\zeta_\tau+\frac{2\kappa(P_x+iP_y)}{|P|^2}\right|
&\leq C\kappa b^{-1}(1+p_+)\frac\epsilon d.
\end{aligned}
\tag{2}
\]

In particular their sum is at most $C\epsilon\Lambda^5/d$. No inverse lower momentum is needed in this instantaneous estimate. It enters later in velocity comparison and crossing-time estimates.

On the matching sections $|x|=\frac13\log(1/\epsilon)$, and through the intervening adjacent-gap passage, every local identification, invariant, phase, and emitted-spin error used in the tracking construction is bounded by

\[
\boxed{E_{\rm loc}=C\epsilon^{1/3}\Lambda^D L_\epsilon^2.}
\tag{3}
\]

The statement applies when the displayed error, with a sufficiently large fixed increase of $D$, is small relative to the retained margins, and when

\[
G\log\Lambda\leq\tfrac1{12}\log(1/\epsilon).
\tag{4}
\]

The latter condition leaves a fixed positive fraction of $\log(1/\epsilon)$ between successive matching sections. A numerical optimization of $D,G$ is unnecessary. What matters is that one pair of finite integers works before any cutoff powers are chosen.

Here is the derivation of that uniformity, including the operations that could otherwise introduce a cutoff-dependent exponent. In the cylinder use

\[
A=1+p\cdot u,\quad B=1-w\cdot u,\quad
c=\frac2{1+p\cdot w},\quad H^2=cAB,
\]

\[
E_1=\frac c2\{P_u(p+w)+(p\times w)\times u\},
\qquad E_2=u\times E_1,\quad P_i=q\cdot E_i.
\tag{5}
\]

The tangent momentum is $q=Q-(u\cdot Q)u$, where $u+v=\epsilon Q$. The exact constraints are $u\cdot Q=\epsilon|Q|^2/2$ and $|E_i|^2=H^2$. In particular $|q|=|P|/H$, $d/2\leq H^2\leq4d/b$, and on the small branch $|Q|^2\leq2|q|^2$. Formula (5) gives $\|D_uE_i\|\leq Cb^{-1}$ and $\|D_{p,w}E_i\|\leq Cb^{-2}$. If $u_\tau^0=-2\kappa q/|q|^2$ is the frozen cylinder field, its exact residual is

\[
u_\tau-u_\tau^0
=\kappa\epsilon\left(\frac{p+u}{A}-u\right)
+\frac{\kappa\epsilon^2q}{2(1-\epsilon^2|Q|^2/4)}.
\tag{5a}
\]

Its norm is at most $C\kappa(\epsilon/\sqrt A+\epsilon^2|P|/\sqrt d)$. The formulas in (5), their first parameter derivatives, and the angular differential form comprise a fixed finite list of rational expressions in real spin coordinates and square roots of positive quadratic expressions. A finite spinor atlas can be chosen with gauge denominators bounded below by an absolute constant.

The weighted endpoint identity

\[
a(v,w)-a(-u,w)
=\frac\epsilon{1+v\cdot w}
\{Q-a(-u,w)(Q\cdot w)\}
\tag{6}
\]

is contracted with $E_i$ before its norm is taken. Indeed $E_i\cdot Q=P_i$, $|E_i\cdot a(-u,w)|\leq CH/\sqrt B$, and $|Q\cdot w|\leq C(|q|\sqrt B+\epsilon|q|^2)$. The smallness assumption makes $1+v\cdot w$ comparable to $B$. The contracted bound is therefore $C\epsilon|P|/B$. The normal correction uses $u\cdot D_uE_i\xi=-E_i\cdot\xi$. Subtract the exact frozen identity $f_0\cdot E_i+q\cdot D_uE_i u_\tau^0=0$, where $f_0=\kappa[a(p,u)-a(-u,w)]$. The remaining normal term is bounded by $C\kappa[\epsilon|P|+\epsilon^2|P|^2/(\sqrt b\,d)]$, and the $q\cdot D_uE_i(u_\tau-u_\tau^0)$ term by $C\kappa\epsilon b^{-1}(|P|+\epsilon|P|^2)/d$. These identities remove the potentially excessive powers of $d^{-1/2}$ from the momentum equation. Endpoint terms use

\[
|p_\tau|+|w_\tau|
\leq C\epsilon(b^{-1/2}+A^{-1/2}+B^{-1/2}),
\]

and $\|D_{p,w}E_i\|\leq Cb^{-2}$. Their contribution is bounded by $C\kappa\epsilon b^{-3}(1+p_+)^2/d$, proving the first line of (2). For the angular coordinate choose endpoint spinors in horizontal gauges along time. The parameter term is bounded by $|p_\tau|/\sqrt{2A}+|w_\tau|/\sqrt{2B}$; the $u$ differential has norm at most $C/\sqrt d$. Applied to (5a), these give the second line of (2). The horizontal gauges retain the accumulated phase. This argument uses the weighted cancellation in (6); an unweighted estimate of the full endpoint error would not suffice at the matching section.

For $|x|\leq\frac13\log(1/\epsilon)$, the identity $A/B=e^{2x}$ and the puncture separation give

\[
A+B\geq b,\qquad d\geq c b\epsilon^{2/3}.
\tag{7}
\]

Thus (2) is bounded by $C\epsilon^{1/3}\Lambda^{D+1}$ there. Changing the names of the absolute integers absorbs the additional power.

For completeness, the local spectral identification has the same property. Pauli multiplication gives the exact identity

\[
P_vP_u=\frac\epsilon4(Q-i u\times Q)\cdot\sigma
+\frac{\epsilon^2|Q|^2}{8}I.
\]

Together with the spinor matrix-element formula and (5), it implies

\[
\left|\frac K\epsilon-(P_x+iP_y)\right|
\leq C\frac{\epsilon p_+^2}{bd}
\leq C\epsilon^{1/3}\Lambda^4.
\tag{8}
\]

The normal component of $Q$ contributes to the same right-hand side. This is a direct local estimate; it is not a finite-volume implicit-function constant.

At the adjacent-gap passage set $u+v=\sqrt\epsilon X$, $v+w=\sqrt\epsilon Y$, and $m=(u+v+w)/|u+v+w|$. The exact equations are

\[
X_\tau=-2\kappa Y/|Y|^2+\sqrt\epsilon\kappa a_L,
\quad Y_\tau=2\kappa X/|X|^2-\sqrt\epsilon\kappa a_R,
\]

\[
J_\tau=\epsilon\kappa(a_L-a_R),\qquad J=u+v+w.
\tag{9}
\]

Put $C_0=X\cdot Y+i m\cdot(X\times Y)$ and $r=\log(|Y|/|X|)$. Their differentiated identities involve only (9), the unit-spin constraints, and division by $|X|^2,|Y|^2,|J|,|C_0|$. On the overlap, the extracted powers are $|X|,|Y|\leq\epsilon^{-1/6}\Lambda^{d_*}$ and $|X|^{-1},|Y|^{-1}\leq\epsilon^{-1/6}\Lambda^{d_*}$ for one absolute integer $d_*$. All remaining denominators are bounded by powers of the four quantities already in (1). Consequently the exact identities give, with another absolute finite degree,

\[
|(C_0)_\tau|
+\left|r_\tau-\frac{4\kappa\operatorname{Re}C_0}{|C_0|^2}\right|
+\left|\alpha_\tau+\frac{2\kappa\operatorname{Im}C_0}{|C_0|^2}\right|
\leq C\epsilon^{1/3}\Lambda^{d_*}.
\tag{10}
\]

For example, the exact real-part derivative is $\sqrt\epsilon\kappa(a_L\cdot Y-a_R\cdot X)$, the exterior contribution to $r_\tau$ is bounded by $C\sqrt\epsilon b^{-1/2}(|X|^{-1}+|Y|^{-1})$, and the normal-square corrections are bounded by $C\epsilon(|X|+|Y|)^2$ times a polynomial in the retained momenta. These are the required $\epsilon^{1/3}$ and smaller powers. The angular differential in a parallel frame gives the last term of (10).

The longitudinal margin gives a crossing-time bound $C\Lambda^3L_\epsilon$. Integrating (10), and once more when replacing the varying invariant in the phase shear, adds only a fixed number of factors of $\Lambda$ and at most $L_\epsilon^2$. This proves (3) after increasing $D$ once. It does not apply an ODE Lipschitz estimate over the crossing time. The emitted-spin estimate follows even more directly: $J$ changes by the integral in (9), the incoming $J$ differs from the encountered background spin by the small incoming pair sum, and the outgoing $J$ differs from the emitted spin by the small outgoing pair sum.

This derivation also proves that $D$ is absolute. The rational expressions, differentiation count, and two integrations just listed are fixed. One may first choose an integer majorizing the degrees of their finite polynomial majorants, then increase it for the fixed products used in (3), (8), and (10). No step introduces a power proportional to the window length or transfer count. Logs of the algebraic matching factors are bounded by $G\log\Lambda$, with $G$ fixed by the same finite list; this proves (4). The common temporal phase is transported through (10) and is never reset.

## Power horizon and marker

Choose positive exponents $a,\beta,d_0,f,k$, and set

\[
h_\epsilon=\epsilon^{1-a},\qquad b=\epsilon^k,
\quad M\asymp\epsilon^{-f},
\]

\[
p_-=c\epsilon^\beta,\qquad p_+=C\epsilon^{-\beta},
\qquad h_-=c\epsilon^{\beta+d_0}.
\tag{11}
\]

Constant factors in $b$ may be chosen to obtain regular coarea levels. They do not affect any exponent. A sufficient set of strict conditions is

\[
\begin{gathered}
a+\beta<f<\tfrac16,
\qquad \tfrac12-\beta-f-2k>0,\\
\tfrac13-f-D(k+\beta+d_0)>k,
\qquad G(k+\beta+d_0)<\tfrac1{12},\\
1-a-\tfrac32k>0,
\qquad \tfrac72-a-4\beta-5k>\beta+d_0.
\end{gathered}
\tag{12}
\]

Increasing the fixed $D$ if necessary makes the third condition cover the finitely many local sign and annulus comparisons above. Here $\Lambda\leq C\epsilon^{-(k+\beta+d_0)}$ is a convenient deliberately loose bound.

Start at a collar-good original incoming pulse point and use a fixed physical window of size $M$, leaving a positive fraction of it on each side of the core. Initially every reduced cyclic background gap, the artificial endpoint overlap, and the two physical guard bonds exceed $4b$. Stop at their first ordinary or guard margin loss to $b$.

At all times distinguish the smaller adjacent pair in a crossover. The initial momentum and the source-sensitive root estimate give $|q_*(0)-1|\leq C\epsilon^{1-\beta}$. The pair amplitude in the stopped tube obeys $\eta\leq C\epsilon^{1/2-\beta}$, so the second condition of (12) gives

\[
M\eta/b^2=o(1).
\tag{13}
\]

The simple-zero disk and the relative projector estimates of [the buffered marker theorem](buffered-defect-marker.md) therefore hold uniformly on this power-size window. The source-sensitive local error, divided by $\epsilon$, is bounded by

\[
C\left[\epsilon^{1/3}\Lambda^{D}
+M\epsilon^{1/2}\Lambda^{D}\right]
\leq C\epsilon^{1/3}\Lambda^{D},
\tag{14}
\]

after increasing $D$, since $f<1/6$. This identifies the same marker with both the cylinder momentum and the crossover momentum. At a crossover the bounds on the product of the two pair amplitudes are closed by the source-sensitive estimate; the crude root error proportional to $\eta^2$ is not used.

At least four regular spins remain between the core and either endpoint. The open-window drift bound with four buffer spins, $S=C\epsilon^{1-\beta}$, gives

\[
\sup_{t\leq h_\epsilon}
\left|\frac{2(q_*(t)-q_*(0))}{\epsilon}\right|
\leq C\epsilon^{7/2-a-4\beta-5k}.
\tag{15}
\]

The last condition of (12) makes this $o(h_-)$. The usual extra stop at $|q_*-1|=2S$ cannot occur. Thus the initial momentum annulus and its longitudinal sign persist, with fixed smaller margins. The physical window and its trace polynomial remain the same when the distinguished pair changes; no matching errors are added to the marker at a transfer.

## Iteration and first failure

The cylinder speed is at most $C\epsilon^{-\beta}$ in scaled time. Conditions (4), (12) leave a cell length at least $c\log(1/\epsilon)$. The number of completed transfers up to $h_\epsilon$ is consequently at most

\[
1+C\frac{\epsilon^{-a-\beta}}{\log(1/\epsilon)}
=o(\epsilon^{-f}).
\tag{16}
\]

Hence the core stays inside the fixed window with the required buffer. The original strip has width determined by the original, coarser source cutoff; it is contained in the matching cylinder for the hierarchy below.

The local emitted-spin rule compares the outgoing background spin with the actual incoming background tag. It adds (3), rather than multiplying a previously accumulated error. Ordinary background drift contributes at most $Ch_\epsilon b^{-1/2}$. During outer contact, the adjacent current is at most $C\epsilon^{-1/3}\Lambda^D$; its integrated motion is absorbed by the first term below because $a<f$. Thus every emitted or untouched tag differs from its initial permuted tag by at most

\[
\boxed{
E_{\rm bg}\leq C\left[
\epsilon^{1/3-f}\Lambda^D L_\epsilon^2
+\epsilon^{1-a-k/2}\right]=o(b).
}
\tag{17}
\]

No exponential in the number of transfers appears. In particular newly joined reduced gaps cannot cause the first margin loss. The artificial endpoint overlap is also protected by $Ch_\epsilon b^{-1/2}=o(b)$ while the two actual guards remain regular.

At every stopped time one core normalized gap obeys

\[
\boxed{d_i\leq C\epsilon^{1-2\beta}.}
\tag{18}
\]

In an outer chart its stronger bound is $C\epsilon^{4/3}\Lambda^D$, which is smaller than the right-hand side by the local smallness condition after increasing $D$. In the crossover, the product of the neighboring pair amplitudes is controlled by the original marker; the smaller normalized gap is at most $C\epsilon p_+$. The weaker exponent in (18) is convenient and is independent of the fine margin $k$.

The same local and tag estimates exclude a third small near-core gap, loss of the momentum, reversal, disappearance of the core, and loss through a newly joined reduced gap. Every remaining first failure is therefore a downward crossing of an ordinary background or guard gap $d_j=b$ while (18) holds at a label $i$ with $|i-j|\geq3$. There are at most $CM^2$ ordered output labels.

The original slow-boundary collar and the monotone cylinder coordinate exclude a second original entry before the first failure or $h_\epsilon$. After leaving its strip, the original bond is either in the outgoing crossover or is an emitted ordinary bond. The tracking convention retains the same marker branch and the same directional core. Invertibility then proves that the map from original entries to their labeled first-failure points has multiplicity one, exactly as in [the original-section tracking argument](pulse-entry-tracking-flux.md).

Stationary flow-tube transport and the exact defective-buffer crossing law now give

\[
\boxed{
\nu(\text{first failure before }h_\epsilon)
\leq C\epsilon^{1+k/2-2f-2\beta}.
}
\tag{19}
\]

There is no factor equal to the observation horizon. The bound uses actual section flux and permits arbitrary exterior dynamics, including an incoming distant defect.

## Original entry and a feasible hierarchy

Let the original source cutoff be $b_0=\epsilon^{k_0}$. The source construction in [the power-cutoff pulse note](power-cutoff-pulse.md) supplies a common majorant $b_0^{-64}$ for the original entry density, angular estimate, collar cost, and nonstrip flux. Discard incoming points with relative longitudinal momentum at most $\epsilon^{d_0}$, initial reduced-window irregularity at level $4b$, or an $\epsilon^{1/4}$ slow-boundary collar, and discard nonstrip origins. The actual original flux bound is

\[
\begin{aligned}
\nu(\text{discarded entry})\leq C\epsilon\big[
&\epsilon^{2d_0-64k_0}
+\epsilon^{k-f-64k_0}\\
&+\epsilon^{1/4-64k_0}
+\epsilon^{1-64k_0}\big].
\end{aligned}
\tag{20}
\]

The original domain contains $|P|\in[c b_0^2,C b_0^{-1/2}]$, so $\beta=3k_0$ is a valid relaxed annulus. The absolute longitudinal margin in (11) follows from the retained angular condition. The collar prevents slow-face exit and reentry provided

\[
4k_0<\tfrac14<1-a-64k_0.
\tag{21}
\]

The first inequality makes the collar thinner than the original lower kinetic scale; the second bounds the actual slow-variable motion over the entire power horizon.

Fix the absolute $D,G$ above first. Choose $a>0$ sufficiently small, and then set

\[
\boxed{
k_0=\frac a{4096},\quad \beta=3k_0,\quad
d_0=a,\quad f=2a,\quad k=16a,
\quad \rho=\frac{3a}{2}.
}
\tag{22}
\]

For example, enlarging $D$ once so that $D\geq G+1$, the sufficient choice

\[
0<a<\frac1{12(20+18D)}
\tag{23}
\]

implies (12), (21), and containment of the original strip in the matching cylinder. All four relative exponents in (20), and the relative exponent in (19), are strictly larger than $\rho$. In particular

\[
2d_0-64k_0=(2-1/64)a>\rho,
\]

\[
k/2-2f-2\beta=(4-6/4096)a>\rho.
\tag{24}
\]

A return to the same original pulse domain and bond before $h_\epsilon$ must either start in (20) or meet the first failure counted by (19). Therefore its actual first-return roof satisfies

\[
\boxed{
\nu_n\bigl(\tau_n<\epsilon_n^{1-a}\bigr)
\leq C\epsilon_n^{1+\rho},
\qquad \rho=3a/2>a,
\quad \epsilon_n=2^{-n}.
}
\tag{25}
\]

The source section and domain in (25) are the original ones for the power-cutoff pulse decomposition. They do not impose the later fine margin or longitudinal restriction. Those restrictions are discarded only through their actual entry flux in (20). No renewal law, independence at a stopping time, periodic replacement, or phase reset is used. The conclusion supplies the positive-power rapid-return input; spatial susceptibility and the selected KPZ profile remain separate questions.
