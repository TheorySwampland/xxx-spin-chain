# A signed spatial bound for an actual defect segment

Date: 2026-11-01. Status: controlled comparison of a stopped actual directional segment with its evaluated spatial impulse cocycle, and a flux-weighted maximal spatial bound for that segment; not independently reviewed. No numerical computation was performed.

The vector cancellation in [the retained phase cocycle](full-passage-phase-cocycle.md) transfers to the actual selected chain over a sufficiently small power window. The comparison freezes the local incoming momentum, so its ideal future tags remain iid. Phase errors accumulate additively because the physical frame update is an isometry in the incoming phase. The result bounds the signed sum of the impulses carried by one actual directional defect across a growing sequence of bonds, with the original incoming flux bias retained.

This is a spatial bound for one actual train of passages. Summing every train that intersects a stationary time window, including their cross terms, is a further requirement for a translation-summed Abel-current susceptibility bound.

## Passage and source

Let $\epsilon=2^{-n}$ and consider the original incoming section of the power-cutoff pulse domain. Use the retained entries, actual directional tracking, and fixed physical window from [power-window defect tracking](power-window-defect-tracking.md). Write

\[
h=\epsilon^{1-a},\qquad b_0=\epsilon^{k_0},\qquad
b=\epsilon^k,\qquad M\asymp\epsilon^{-f}.
\tag{1}
\]

The retained momentum annulus is $c\epsilon^\beta\leq|P|\leq C\epsilon^{-\beta}$, and its absolute longitudinal component is at least $c\epsilon^{\beta+d_0}$. Set

\[
\Lambda=2+b^{-1}+p_++p_-^{-1}+h_-^{-1},
\qquad L=1+\log(1/\epsilon).
\tag{2}
\]

A complete passage at bond $j$ runs from the preceding balanced crossover to the next balanced crossover. Its full vector impulse is the integral of $g_j$ over this interval. The same notation below permits the radial source

\[
g_j\,\psi(\epsilon|g_j|),\qquad 0\leq\psi\leq1,
\tag{3}
\]

including a fixed smooth bounded mask, or the exact shell mask $\psi=\mathbf1_{[1,2)}$. The mask is the same at each translated bond. A left-going train is obtained by reflection; formulas below are written for the right-going orientation.

The corresponding ideal reward is the complete cylinder integral with the same radial mask. In the notation of [the full impulse calculation](full-passage-current-impulse.md), it is

\[
J_\psi=-\frac1\kappa\int_{-\infty}^{\infty}
u\times(u_x+t u_y)
\,\psi\left(\frac{2H}{|P|}\right)dx,
\qquad t=P_y/P_x.
\tag{4}
\]

The actual crossover contribution tends to zero with a positive power and is retained in the comparison error. For the shell mask it vanishes on sufficiently remote matching collars, since their current is below the shell. Every bounded mask in (4) satisfies

\[
\boxed{|J_\psi|\leq\frac{2\pi}{\kappa}\sqrt{1+t^2}.}
\tag{5}
\]

Indeed its absolute integrand is bounded by the full spherical path length. The uniform Möbius estimate in the phase-cocycle note bounds that length independently of the puncture separation and incoming phase. The mask may alter the conditional mean of the reward, but not the frame transition or its vector contraction.

## The ideal maximal bound with the source bias

Freeze $P$ at the local original cylinder momentum. Absorb the finitely many tags involved in the original source cutoffs into the initial layer. All later initial tags are iid conditional on this local data, under the actual biased incoming density. Do not condition on the exact open-window root: it depends on the future tags.

For the ideal frame chain, let $K$ be the evaluated matrix with transverse multiplier

\[
\lambda=\frac{e^{i\psi_0}}{2-it},\qquad \|K\|\leq\tfrac12.
\]

For the particular reward (4), put $m_\psi=\mathbb EJ_\psi$ and $v_\psi=(I-K)^{-1}m_\psi$. The exact decomposition is

\[
\sum_{j=0}^{r-1}I_j^{\rm id}
=\sum_{j=0}^{r-1}D_j+g_0v_\psi-g_rv_\psi,
\quad \mathbb E(D_j\mid\mathcal F_j)=0.
\tag{6}
\]

Consequently, for every initial frame and retained invariant,

\[
\boxed{
\mathbb E\max_{r\leq N}
\left|\sum_{j=0}^{r-1}I_j^{\rm id}\right|^2
\leq C(N+1)\kappa^{-2}(1+t^2).
}
\tag{7}
\]

No uniform phase marginal is required. An actual later choice of the number of completed good passages can be bounded by this maximum even when that choice is not a stopping time for the ideal tag filtration.

The source estimates in [the power-cutoff pulse construction](power-cutoff-pulse.md) give a density bounded by $C\epsilon b_0^{-64}(|\cos\psi_P|+\epsilon)$ in the original angular coordinate, together with finite radial and phase ranges absorbed by the same majorant. Here $t=\tan\psi_P$ and retained angles obey $|\cos\psi_P|\geq\epsilon^{d_0}$. Thus

\[
\int_{\rm retained}(1+t^2)|\cos\psi_P|\,d\psi_P
\leq C L,
\]

\[
\epsilon\int_{\rm retained}(1+t^2)d\psi_P
\leq C\epsilon^{1-d_0}.
\tag{8}
\]

For $d_0<1$ the second term is harmless. Applying (7) conditionally before inserting the full-window good event therefore yields

\[
\boxed{
\int\mathbf1_{\rm retained}
\max_{r\leq N}\left|\sum_{j<r}I_j^{\rm id}\right|^2d\nu_n
\leq C\epsilon b_0^{-64}(N+1)L.
}
\tag{9}
\]

The finite source-conditioned initial layer satisfies the same bound by (5). Removing the good-event indicator on the right is a positive estimate; it is not a claim that tags conditioned to be regular are independent.

## Additive comparison of the physical phase

The ideal update has the physical form

\[
g_{j+1}=O(p_j\to p_{j+1})\,g_jR_z(\psi(d_j)),
\quad d_j=\frac{1+p_j\cdot p_{j+1}}2,
\]

\[
\psi(d)=\psi_0-t\log d.
\tag{10}
\]

Here $O(p\to w)$ is the minimal rotation carrying $p$ to $w$. For fixed physical tags, (10) is an isometry in the incoming phase. Away from $d=0$, derivatives of $O$ and $\log d$ are bounded by fixed powers of $b^{-1}$. Derivatives in the retained invariant cost fixed inverse powers of momentum and longitudinal momentum, and one factor of $L$. All these degrees are absolute.

The actual crossover calculation, the outer-cylinder residual, and the source-sensitive marker estimate give one-passage errors bounded by $C\epsilon^{1/3}\Lambda^{D_1}L^2$, for an absolute finite integer $D_1$. The root-to-local-momentum discrepancy has this same form. The background-tag estimate through $N$ passages is bounded by

\[
C\bigl[N\epsilon^{1/3}\Lambda^{D_1}L^2
+h b^{-1/2}\bigr].
\tag{11}
\]

Compare (10) with the corresponding actual update, using the same initial tags and the frozen local momentum. The update does not multiply the incoming phase difference. Inserting (11), summing the local errors, and increasing one absolute degree gives

\[
\boxed{
\sup_{j\leq N}\operatorname{dist}(g_j^{\rm act},g_j^{\rm id})
\leq C N^2(\epsilon^{1/3}+h)\Lambda^{D_2}L^3.
}
\tag{12}
\]

This conservative estimate also includes conversion from the actual local spin frame to its initial-tag frame. It uses $N$ only as a polynomial factor. In particular it does not contain a generic Lipschitz factor exponential in the number of collisions.

On each outer cylinder, use $x$ as the parameter. The retained longitudinal sign makes this legitimate. Dividing the exact $y$ and $x$ equations gives $dy/dx=t$ plus a local error with fixed cutoff degree. The actual background and momentum comparisons then give uniform path, first $x$-derivative, and amplitude discrepancies bounded by the right-hand side of (12), after increasing its absolute degree. The exact identity $g_jdt=-\kappa^{-1}u\times du+u\times a(p,u)dt$ places the regular endpoint term within the same error. A smooth radial mask therefore gives a summed impulse error bounded by

\[
C_\psi N^3(\epsilon^{1/3}+h)\Lambda^{D_3}L^5.
\tag{13}
\]

The local estimates also cover the finite matching tails and crossover intervals. This proves a controlled impulse comparison for the full source and smooth radial masks directly from the actual stopped dynamics.

## The sharp shell boundary

A sharp amplitude shell requires more than a Lipschitz-mask argument. The necessary boundary estimate follows from a finite-type identity for the actual limiting cylinder shape.

In the normalized Möbius frame write

\[
H(x,t x+\chi)=\frac{s}{D(x)},\qquad
D(x)=\cosh x-q\cos(t x+\chi),\qquad s^2+q^2=1.
\tag{14}
\]

The gap margin gives $s\geq\sqrt b$. An amplitude boundary $2H/|P|=c$, $c\in\{1,2\}$, is therefore a level of $D$. Direct differentiation gives

\[
\boxed{D''''+t^2D''=(1+t^2)\cosh x,}
\tag{15}
\]

so $\max(|D''|,|D''''|)\geq1$ everywhere. On an interval $|x|\leq CL$, split at the levels $D''=\pm1/2$. There are at most $C(1+|t|L)$ resulting intervals: reflect the negative half-line, and count zeros of $D'''=\sinh x-q t^3\sin(t x+\chi)$ on the sine half-periods. On $x\geq0$ the relevant positive sine is concave and $\sinh x$ is convex; their difference has at most two zeros per half-period. On components with $|D''|<1/2$, (15) gives $D''''\geq1$; the remaining components have $|D''|\geq1/2$.

If a function has $|f^{(r)}|\geq c>0$ on an interval, its level collar $|f-z|\leq\delta$ has measure at most $C_r(\delta/c)^{1/r}$. One proof selects $r+1$ separated points from that collar and applies the divided-difference form of the mean-value theorem. Applying this with $r=2,4$ to the preceding split gives

\[
\boxed{
\left|\{x\in[-CL,CL]:|D(x)-z|\leq\delta\}\right|
\leq C(1+|t|L)\delta^{1/4},\qquad0<\delta\leq1.
}
\tag{16}
\]

Converting a current-amplitude collar to a $D$ collar costs only a fixed polynomial in the retained cutoffs. The current and the inverse longitudinal speed on that collar have the same type of bound. Hence an amplitude discrepancy of size $\delta$ changes the sharp-shell impulse by at most $C\Lambda^{D_4}L^2\delta^{1/4}$. This handles tangencies and the quartic degeneracy as well as transverse shell crossings.

Using (12) in this estimate, summing at most $N$ passages, and absorbing smaller smooth and matching errors yields one absolute integer $D$ for which the actual hard-shell comparison is

\[
\boxed{
\sum_{j<N}|I_j^{\rm act}-I_j^{\rm id}|
\leq E_{\epsilon,N}
:=C N^3(\epsilon^{1/12}+h^{1/4})\Lambda^D L^6.
}
\tag{17}
\]

The sum runs over the available complete good passages, at most $N$. The bound is deliberately conservative; in particular it controls every partial signed sum of the errors. The same right-hand side also covers the full source and every fixed smooth mask. It is used only on the actual good directional path; no condition is imposed on the ideal tags outside that event.

For $N\leq C\epsilon^{-f}$, a sufficient extra power condition is

\[
\boxed{\tfrac1{12}-3f-D(k+\beta+d_0)>0.}
\tag{18}
\]

When $a<2/3$, the $h^{1/4}$ term is smaller than $\epsilon^{1/12}$. The previously available hierarchies remain feasible after choosing $a$ smaller and fixing the absolute degree first. For example $f=2a$, $k=24a$, $d_0=3a$, $\beta=3a/4096$ satisfy (18) for sufficiently small $a>0$. These stronger margins are also compatible with an actual rapid-return gain greater than $a+f$ when a later spatial estimate needs that gain.

## Actual flux-weighted spatial estimate

Let $N_{\rm good}$ be any number of complete actual passages before first failure or $h$, with $N_{\rm good}\leq N$. Combining the pathwise comparison (17), the actual source-mass bound $\nu_n(1)\leq C\epsilon b_0^{-64}$, and (9) proves

\[
\boxed{
\int\mathbf1_{\rm retained}
\max_{r\leq N_{\rm good}}
\left|\sum_{j<r}I_j^{\rm act}\right|^2d\nu_n
\leq C\epsilon b_0^{-64}
\left[(N+1)L+E_{\epsilon,N}^2\right].
}
\tag{19}
\]

This is a positive signed spatial-current bound for the actual selected trajectory, including the exact radial shell source. Its leading term is linear in the number of passages, instead of the quadratic coherent bound. It retains the incoming angle bias, the complex momentum, and the actual phase. The good-path restriction is inserted only after the ideal maximal estimate, and the comparison invariant is local.

Equation (19) concerns one originating defect and its ordered passages. It does not assert orthogonality between distinct originating defects or between their later returns. Obtaining a stationary spatial susceptibility from it requires an additional counting or Gram estimate for all trains intersecting the same time window, including incomplete initial and terminal pieces and any extra finite-neighbor source cutoffs. Those contributions are not silently included in (19).

## Deterministic spatial weight

The evaluated frame kernel also bounds arbitrary deterministic weights. For one-step ideal rewards, its exact off-diagonal Gram identity gives

\[
|\mathbb E[I_i^{\rm id}\cdot I_j^{\rm id}]|
\leq C\kappa^{-2}(1+t^2)2^{-(|j-i|-1)},\qquad i\ne j.
\]

The finite-memory version of [the phase-cocycle theorem](full-passage-phase-cocycle.md) gives the same summable majorant after a fixed lag when the reward involves finitely many neighboring tags. Hence every finite deterministic coefficient sequence satisfies the ideal Bessel estimate

\[
\mathbb E\left|\sum_{j<N}a_jI_j^{\rm id}\right|^2
\leq C\kappa^{-2}(1+t^2)\sum_{j<N}|a_j|^2.
\tag{20}
\]

The constant may depend on a fixed tag-memory length. It does not depend on $N$, the initial frame, or the retained invariant. The stronger weighted maximal theorem in the same note uses a finite-block martingale projection and the exact expansion $g_j=g_0K^j+\sum_{s<j}g_s(R_s-K)K^{j-s-1}$. Applying the martingale maximal inequality at each fixed lag and summing the geometric factors gives

\[
\mathbb E\max_{r\leq N}\left|\sum_{j<r}a_jI_j^{\rm id}\right|^2
\leq C\kappa^{-2}(1+t^2)
\sum_{j<N}|a_j|^2.
\tag{21}
\]

This maximum controls arbitrary actual choices of the completed-passage index. The absolute error bound (17) contributes at most $E_{\epsilon,N}\sup_j|a_j|$, which is at most $E_{\epsilon,N}(\sum|a_j|^2)^{1/2}$. Integrating against the original incoming density as in (8)–(9) consequently gives

\[
\boxed{
\int\mathbf1_{\rm retained}
\max_{r\leq N_{\rm good}}
\left|\sum_{j<r}a_jI_j^{\rm act}\right|^2d\nu_n
\leq C\epsilon b_0^{-64}
\left[L+E_{\epsilon,N}^2\right]
\sum_{j<N}|a_j|^2.
}
\tag{22}
\]

The maximum in (22) carries no logarithmic cost in the number of passages. Formula (22) first follows for the actual full and radial-mask sources covered by (17). The original local exterior-geometry cutoff is included by the following additional comparison.

## Original geometry mask

The source $G_n$ of [the stationary pulse construction](stationary-current-pulse.md) consists of the two moving cylinder conditions $A>2b_0$, $B>2b_0$, and three tag-only conditions: the skipped gap and the two outer physical gaps. In the ideal passage each tag-only condition involves a fixed number of neighboring initial tags. Thus the masked ideal integral is a finite-memory reward, and (20)–(21) apply with a fixed enlarged constant. The mask is inside the current integral; it need not be constant during a passage.

For the moving conditions, write $d=(1+p\cdot w)/2$ and use (14). Then

\[
A=\frac{d e^x}{D(x)},\qquad B=\frac{d e^{-x}}{D(x)}.
\tag{23}
\]

On the radial shell support $H\geq p_-/2$, the conformal-factor bound gives $|x|\leq C\log\Lambda$. The condition $A=c$, $c=2b_0$, is the zero of

\[
F(x)=(d-c/2)e^x-(c/2)e^{-x}
+c q\cos(t x+\chi).
\]

Its $e^{-x}$ coefficient is $-b_0$, which is retained and nonzero. The exact differential identity

\[
\boxed{
(\partial_x^3-\partial_x^2+t^2\partial_x-t^2)F
=2(1+t^2)b_0e^{-x}
}
\tag{24}
\]

implies that at least one of $F,F',F'',F'''$ has magnitude at least a fixed inverse power of $\Lambda$ on this shell support. On a sufficiently thin level collar the first term is small, so one of the derivatives of order one through three has this lower bound. The $B$ condition follows by reflecting $x$.

The number of intervals needed to keep a chosen derivative above a fixed threshold is polynomially bounded as well. A derivative threshold is an exponential-trigonometric function $Ue^x+Ve^{-x}+W\cos(tx+\chi)+Z\sin(tx+\chi)-z$. Applying $\partial_x(\partial_x-1)(\partial_x+1)$ leaves a sine-cosine function with at most $C(1+|t|\log\Lambda)$ zeros. Each real first-order factor loses at most one zero, by Rolle's theorem after multiplication by its exponential integrating factor. If the trigonometric part vanishes, the original threshold function has at most two zeros directly. Partitioning at these thresholds and applying the divided-difference collar estimate proves a positive collar power, with only a fixed polynomial cutoff cost. In particular the weaker quarter-power used in (17) remains valid for the two sharp moving geometry conditions. Increasing $D$ includes them in the same error bound.

The three tag-only conditions require a measure estimate instead of a deterministic transversality claim. Put

\[
\Delta_{\rm tag}=C N(\epsilon^{1/3}+h)\Lambda^D L^3.
\tag{25}
\]

Equation (11) ensures that a tag-only cutoff can differ between the ideal and actual passage only if its ideal normalized gap lies within $C\Delta_{\rm tag}$ of the corresponding threshold. Outside the finite source-conditioned initial layer, each such gap has a uniform conditional distribution when its fresh endpoint is exposed. Therefore its collar probability is at most $C\Delta_{\rm tag}$. No event requiring every tag to be good is inserted into that probability.

The absolute impulse bound (5), and its actual comparison, give for deterministic weights

\[
\mathbb E\max_{r\leq N}
\left|\sum_{j<r}a_j
\bigl(I_j^{\rm act}-I_j^{\rm id}\bigr)_{\rm tag\ collar}\right|^2
\leq C(1+t^2)N\Delta_{\rm tag}
\sum_{j<N}|a_j|^2.
\tag{26}
\]

Indeed Cauchy–Schwarz bounds the weighted square by $\sum|a_j|^2$ times the sum of squared affected marks, and the expected number of these marks is at most $CN\Delta_{\rm tag}$. The finite source-conditioned initial layer is bounded directly by (5), contributing to the leading term in (22); it need not satisfy an unconditioned gap law.

Integrating (26) against the actual source density adds at most $C\epsilon b_0^{-64}L N\Delta_{\rm tag}\sum|a_j|^2$. After one fixed increase of $D$, this term is absorbed by the deliberately larger $C\epsilon b_0^{-64}E_{\epsilon,N}^2\sum|a_j|^2$ in (22). Consequently (22) also holds for the exact original source $g_j\mathbf1_{\{\epsilon^{-1}\leq|g_j|<2\epsilon^{-1}\}}G_n$ along the actual good train. This extension uses the specific finite local structure of $G_n$; it does not cover an arbitrary history-dependent source mask.
