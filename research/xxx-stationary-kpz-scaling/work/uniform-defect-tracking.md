# Polynomial-window tracking of a directional antipodal defect

Date: 2026-11-01. Status: deterministic stopped tracking theorem and first-failure geometry for the actual selected chiral chain, not independently reviewed. No numerical computation was performed.

The local cylinder and adjacent-gap maps can be iterated on a polynomial spatial window over an exponentially short physical time. A buffered trace zero controls the momentum without accumulating a fresh error at each change of the distinguished pair. The emitted background update is a permutation with a small additive error, so the background error also accumulates polynomially. The longitudinal direction is retained until an actual remote buffer gap loses its margin.

This note supplies the geometric obligations for the stationary first-failure flux estimate. The large background cutoff is chosen only after the observation horizon and window exponent have been fixed; it changes polynomial error constants but not the number of tracked labels. The temporal phase is retained throughout. No independent renewal or unrestricted infinite-chain propagation statement is assumed.

## Order of scale choices

Let $\epsilon=2^{-n}$. Fix the exponents $A,B>0$ from the original pulse construction and the initial momentum range. The observation horizon is

\[
h_n=\epsilon n^A,
\qquad n^{-B}\leq |P_*|\leq n^B.
\tag{1}
\]

Choose a tracking half-window of order $n^F$, where

\[
\boxed{F=A+B+3.}
\tag{2}
\]

Only after this choice fix a longitudinal cutoff $D>0$ and a background-margin exponent $K>0$. Require

\[
|\operatorname{Re}P_*|\geq n^{-D},
\qquad b_n\asymp n^{-K}.
\tag{3}
\]

The exponents $K,D$ may be arbitrarily large fixed numbers. They enter the error polynomial and the threshold for sufficiently large $n$, but not $F$. This order avoids a circular union bound in which making the buffer margin smaller would also enlarge its spatial exponent.

At the initial entry, remove the two defect spins and order the remaining spins in the window cyclically. Require every normalized gap $(1+p\cdot q)/2$ in this reduced list, including the skipped-pair bridge and the artificial end-to-end overlap, to exceed $4b_n$. Require the two actual guard bonds just outside the window to exceed $4b_n$ as well. The original source's polynomial exterior and momentum cutoffs remain in force. A strict interior buffer separates the core from both ends by order $n^F$ sites.

The initial defect is an incoming fast-face point of the original source domain $D_n$ in [the stationary pulse construction](stationary-current-pulse.md), whose strip has width $O(\log n)$. Entries on a slow face and points in a thin collar of a slow cutoff are treated separately below.

## Marker input on the actual open window

Use the actual open-window trace zero from [the buffered marker theorem](buffered-defect-marker.md), not a periodic replacement of the selected trajectory. Its normalized displacement is

\[
P_*(t)=\frac{2(1-q_*(t))}{\epsilon}.
\tag{4}
\]

Stop if a required ordinary background or guard gap falls to $b_n$. While the core remains in the tracking tube described below, the marker theorem applies with a buffer of order $n^F$ on each side. Its drift over (1) is smaller than every prescribed power of $n^{-1}$. In particular the annulus and sign in (1), (3), with slightly reduced margins, persist. The marker theorem's own location bootstrap removes any need to assume future smallness of $q_*-1$ separately.

In an isolated-pair chart with $u+v=\epsilon Q$, its source-sensitive expansion and the local rank-one calculation give

\[
P_{\rm cyl}(t)=P_*(t)+O(\epsilon^{1/3}n^M)
\tag{5}
\]

on the outer matching range used below. Here and in the rest of the note, $M$ is a finite exponent depending on the fixed choices $A,B,D,K$ and the original source cutoffs; it does not grow with the number of transfers. The positive power of $\epsilon$ dominates every such polynomial.

At a crossover one distinguishes the smaller of the two neighboring pair sums. Its size is at most $\sqrt\epsilon$ times an initial-momentum polynomial. Removing either pair gives the same trace function and the same simple zero. Changing the distinguished pair therefore changes no marker label. The compact-middle crossover formula in the marker theorem identifies this zero with $h-i\ell$ up to a vanishing polynomial-times-$\sqrt\epsilon$ error. At the wider overlap sections, the local crossover equations, rather than a nonuniform compact-middle expansion, are used.

## Uniform outer-cylinder estimate

For one isolated defect put $p=n_{j-1}$, $u=n_j$, $v=n_{j+1}$, $w=n_{j+2}$ and

\[
A_0=1+p\cdot u,\quad B_0=1-w\cdot u,
\quad d=\min(A_0,B_0),\quad c=\frac2{1+p\cdot w},
\quad H^2=cA_0B_0.
\]

Let $q=Q-(u\cdot Q)u$ be the tangent part and define the oriented cylindrical momentum using

\[
E_1=cA_0B_0\nabla x
=\frac c2\left[P_u(p+w)+(p\times w)\times u\right],
\quad E_2=u\times E_1,
\quad P_i=q\cdot E_i,
\tag{6}
\]

where $x=\tfrac12\log(A_0/B_0)$. The cancellation in the second expression in (6) is essential: derivatives of $E_i$ have only polynomial background-margin bounds even near a puncture. Also

\[
|E_i|^2=H^2,
\qquad d/2\leq H^2\leq4d/b_n,
\qquad |P|^2=H^2|q|^2.
\tag{7}
\]

On the actual stopped evolution, with $t=\epsilon\tau$, direct comparison with the solved cylinder gives

\[
\boxed{
|P_\tau|+
\left|\zeta_\tau+\frac{2\kappa(P_x+iP_y)}{|P|^2}\right|
\leq \kappa\,\mathcal P(b_n^{-1},P_{\max},P_{\min}^{-1})\frac\epsilon d.
}
\tag{8}
\]

Here $0<P_{\min}\leq|P|\leq P_{\max}$, and $\mathcal P$ is one fixed finite polynomial bound for the rational coordinate estimates on that annulus. No estimate uniform as $P_{\min}\downarrow0$ is asserted. It is enough that another fixed polynomial in the same three arguments times $\epsilon/d$ is small. Only the finite polynomial character of these bounds is used below; their coefficients and degrees are not optimized. The phase of $\zeta$ can be continuously transported; it is not reset at a chart change.

Here are the bounds behind (8). The exact right-endpoint change is

\[
a(v,w)-a(-u,w)
=\frac\epsilon{1+v\cdot w}
\left[Q-a(-u,w)(Q\cdot w)\right].
\]

Its contraction with either $E_i$ is at most $C\epsilon |P|/B_0$; bounding the full vector first would lose an unnecessary inverse square root. The tangent normal correction and the identity $u\cdot D_uE_i\xi=-E_i\cdot\xi$ have the same weighted order. The moving endpoints satisfy $|p_\tau|+|w_\tau|\leq C\epsilon(b_n^{-1/2}+A_0^{-1/2}+B_0^{-1/2})$. Multiplying these by the parameter derivatives in (6) gives another polynomial times $\epsilon/d$. Finally, horizontal endpoint-spinor gauges bound the parameter contribution to $\zeta_\tau$ by $|p_\tau|/\sqrt{2A_0}+|w_\tau|/\sqrt{2B_0}$. These estimates prove (8) while retaining the accumulated phase.

Take outer matching levels $|x|=\tfrac13\log(1/\epsilon)$, allowing $O(\log n)$ shifts from the endpoint geometry. Then $d\geq\epsilon^{2/3}n^{-M}$, so (8) is $O(\epsilon^{1/3}n^M)$. Together with (5), it fixes the sign of $x_\tau$ throughout each outer passage. For a right-going defect $\operatorname{Re}P_*<0$, and $x$ increases. The left-going case is symmetric.

## Crossover, restart, and background tags

At the right outer matching level, the old gap is of order $\epsilon^{4/3}$ times polynomial factors and the next gap is of order $\epsilon^{2/3}$ times polynomial factors. The [adjacent-gap transfer](adjacent-gap-transfer.md), with $\gamma=1/6$, covers the overlap between this section and the next isolated-pair chart. Its constants remain polynomial when $|C|^{\pm1}$ and $|h|^{-1}$ have polynomial bounds. On the observation horizon, the local invariant and phase errors are therefore $O(\epsilon^{1/3}n^M)$.

The ratio of the two neighboring gap amplitudes is monotone in the crossover, with sign determined by the same longitudinal marker. A third small gap cannot be generated there while the exterior background margins hold: both outer core spins remain within $O(\epsilon^{1/3}n^M)$ of the encountered background spin. The two exterior gaps therefore remain close to the corresponding reduced-background gaps.

On exit, the new smaller pair is unambiguous, and the next cylinder starts near its left puncture. The marker is the same open-window zero. Its new canonical momentum has the same sign; neither its imaginary component nor the common phase is resampled.

Label the initial reduced-background spins in their spatial order. A right-going crossover emits the next actual background spin into the vacated site, with error $O(\epsilon^{1/3}n^M)$. Every new neighboring pair of emitted tags was a neighboring pair in the initial reduced list. The only initial skipped pair is already included in that list's margin assumption. Between contacts with the core, an ordinary background spin has velocity at most $C\kappa b_n^{-1/2}$.

During an outer-core contact its instantaneous velocity need not have only polynomial size: an adjacent matching gap can have size $\epsilon^{2/3}n^{-M}$. Its current is then at most $\epsilon^{-1/3}n^M$, so integration over any portion of the horizon $\epsilon n^A$ gives endpoint motion $O(\epsilon^{2/3}n^M)$, absorbed by the stated $\epsilon^{1/3}$ error. During the crossover the endpoint motion is included in the adjacent-gap estimate. Each new emission compares to the actual incoming background tag and adds that error; it does not multiply the error inherited from an earlier tag.

This gives an additive tag estimate. Over polynomially many transfers and the time (1), every emitted or untouched background tag differs from its initial value by

\[
\boxed{O(\epsilon^{1/3}n^M).}
\tag{9}
\]

The estimate is obtained from the actual incoming tag at each emission and its integrated ordinary drift. It does not iterate a generic Lipschitz constant for a nonlinear scattering map. Consequently no factor exponential in the number of transfers occurs. For large $n$, (9) is much smaller than $b_n$; reduced joining gaps cannot be the first loss of regularity.

The artificial end-to-end overlap is protected in the same way. Until an actual endpoint guard bond fails, each end spin has polynomially bounded velocity. Its total motion is $O(\epsilon n^M)$, so an initial artificial overlap above $4b_n$ stays above $2b_n$.

## Number of transfers and core detection

The maximum longitudinal cylinder speed is at most $2\kappa/|P_*|+o(1)\leq Cn^B$. Every completed cell passage has cylindrical length at least $c\log(1/\epsilon)\geq cn$ for large $n$; geometry changes this length by only $O(K\log n)$ for fixed $K$. Thus the number of completed transfers before $h_n$ is at most

\[
\boxed{1+Cn^{A+B-1}.}
\tag{10}
\]

This bound is independent of the later cutoff exponents $K,D$. Very small retained longitudinal velocity slows a passage; it cannot increase this count. The window (2) consequently leaves polynomially many regular spins on both sides of the core throughout the tracking horizon.

At every time before failure, one of the tracked core bonds has normalized gap

\[
\boxed{d_i\leq a_n:=C\epsilon n^{2B+2}.}
\tag{11}
\]

In an outer chart the stronger bound is $\epsilon^{4/3}n^M$, which is eventually smaller than (11) for any fixed choices of $K,D$. At a crossover, the product of the two gaps is $O(\epsilon^2|C|^2)$ and $|C|$ is bounded by the original marker polynomial, so their minimum obeys (11). The exponent in (11), like the window exponent, can therefore be fixed before choosing $K,D$.

## First-failure alternatives

Define failure as the first loss of an ordinary background or actual guard margin to $b_n$, before $h_n$. Up to that time the open marker, outer monotonicity, crossover restart, tag estimate, and guard estimate above form a closed first-exit bootstrap. They exclude loss through a zero momentum, disappearance of the core, a reversed transfer, a new third near-core gap, a reduced joining gap, or the artificial closure.

An ordinary failed bond that is close to the moving core is protected by the explicit core and tag estimates. Any remaining first-failure crossing can therefore be labeled by a failed ordinary bond $j$ and a still-detectable core bond $i$ with $|i-j|\geq3$, satisfying (11). Include the two guard bonds among the possible failed labels. There are at most $Cn^{2F}$ such ordered pairs.

This stopping construction allows arbitrary exterior dynamics. It does not claim that initially regular collars alone shield the core. An invading singularity must first produce one of the labeled ordinary/guard crossings, whose stationary flux is controlled separately.

## Original pulse section and injectivity

For an origin on a fast strip face of the original $D_n$, discard a thin initial collar of its slow boundaries. A width $\epsilon^{1/4}$ is sufficient: on the original $O(\log n)$ strip, its slow variables have polynomial velocities, so their change during (1) is much smaller than that collar. Nonstrip incoming origins and this collar are handled by their actual coarea flux; they are not silently declared absent.

For a collar-good origin, the original strip coordinate has one sign until its outgoing strip face is crossed. Thereafter the original bond is either in the crossover, where its strip coordinate is far outside the original $O(\log n)$ strip, or is an emitted background bond with polynomially bounded current. It cannot reenter $D_n$ on the good directional path. Thus

\[
\boxed{\text{There is no second originating entry before first failure or }h_n.}
\tag{12}
\]

The rule is restart-consistent: the same unique marker and the same monotone tracked core label are used along the entire path. If two originating entries had the same labeled first bad endpoint, invertibility would place them on the same orbit, both before that endpoint. The later one would be a forbidden second origin for the earlier good path. Hence the first-failure hitting map has multiplicity one.

Applying [the exact defective-buffer flux theorem](defect-buffer-flux.md) now gives

\[
\boxed{
\nu_{\Sigma_n}(E_n^{\rm dynamic\ failure})
\leq C\kappa\epsilon
n^{2B+2+2F-K/2}.
}
\tag{13}
\]

Every origin returning before $h_n$ is therefore either initially discarded or belongs to this first-failure set. The initial reduced-window irregularity, grazing, and slow-face costs for the original $D_n$ section are controlled by [the pulse-entry tracking flux estimate](pulse-entry-tracking-flux.md). The separate [crossover incoming-window estimate](initial-crossover-flux.md) concerns a different section and is not substituted for that source input. Formula (13) concerns actual selected-chain flux, not a periodic surrogate or a renewed equilibrium law at failure.

For any prescribed power $q$, one may first fix $A,B,F$ and then choose $K>2(2B+2+2F+q)$ to obtain $C\epsilon n^{-q}$ in (13). The longitudinal cutoff $D$ can separately make the initial grazing flux sufficiently small. Neither choice enlarges the label count or the detection exponent. This is the quantitative direction-preserving mechanism needed by the positive return criterion; it does not identify a KPZ profile or replace the remaining source-response analysis by a drift calculation.
