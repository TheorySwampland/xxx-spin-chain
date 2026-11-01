# Actual rapid-return flux and the perpendicular current

Date: 2026-11-01. Status: quantitative theorem for the selected stationary chiral flow, obtained from the accompanying local spectral, tracking, and flux estimates; not independently reviewed. No numerical computation was performed.

The actual first-return process of the stationary current pulses satisfies the rapid-return estimate required by the positive roof bound. The ordinary chiral Abel average of the Ishimori current consequently belongs to $L^2$. Its norm tends to zero faster than every fixed inverse power of the logarithm of the averaging time.

The result concerns a point current under the selected classical chiral flow. It does not bound the translation-summed current susceptibility, prove a microscopic XXX comparison, or select the stationary KPZ profile.

The later [power-cutoff continuation](power-current-decay.md) strengthens this note's inverse-logarithmic rate to a fixed positive power. It also proves an absolute high-amplitude source bound used in subsequent spatial and carrier estimates. The present polynomial-horizon theorem and its proof remain valid.

## Actual first-return estimate

Use the pulse domains $D_n$, incoming flux $\nu_n$, and actual first-return roof $\tau_n$ of [the stationary pulse construction](stationary-current-pulse.md). Take the global domain realization and slow-boundary collar specified in [the original-entry calculation](pulse-entry-tracking-flux.md). The domains themselves do not impose the later fine tracking cutoff or a longitudinal cutoff.

Fix the original slowly varying source cutoff $b_{0,n}\asymp n^{-K_0}$, $K_0>1$. For any fixed $A>0$ and $q>0$, put

\[
\epsilon_n=2^{-n},\qquad h_n=\epsilon_n n^A.
\]

Then there are finite constants $C,n_0$, depending on these fixed choices, such that

\[
\boxed{
\nu_n(\tau_n<h_n)\leq C\epsilon_n n^{-q},
\qquad n\geq n_0.
}
\tag{1}
\]

This is the flux of returns to the same original $D_n$ at the same original bond. Its proof uses the actual selected-chain dynamics throughout.

## Choice of retained entry

Let $B_0,M_0$ be the fixed polynomial exponents supplied by the original-entry calculation. Enlarge $B_0$ by a fixed amount to obtain $B$ and set

\[
F=A+B+3.
\tag{2}
\]

Choose an angular exponent $D_0$ and a fine-gap exponent $K$ in this order, with

\[
2D_0>M_0+q+2,
\]

\[
\boxed{
K>\max\{K_0+1,\ M_0+F+q+2,
\ 2(2B+2+2F+q+2)\}.
}
\tag{3}
\]

Take $b_n\asymp n^{-K}$ at a regular coarea level. Declare an original incoming entry discarded if it is on a nonstrip face, has $|P_x|/|P|\leq n^{-D_0}$, lies in the $\epsilon_n^{1/4}$ collar of a slow face, or fails the initial reduced-window and guard margins $4b_n$. There are $O(n^F)$ initial background tests. Their tested pairs either satisfy stronger original domain bounds or have a fresh iid endpoint conditional on the retained core.

The exact original strip density gives, without a renewal assumption,

\[
\begin{aligned}
\nu_n(\text{discarded entry})
\leq C\epsilon_n\big[
&n^{M_0-2D_0}+n^{M_0+F-K}\\
&+\epsilon_n^{1/4}n^{M_0}+\epsilon_n n^{M_0}
\big]
\leq C\epsilon_n n^{-q}.
\end{aligned}
\tag{4}
\]

The original annulus $n^{-B_0}\leq|P|\leq n^{B_0}$ and the angular condition give an absolute longitudinal lower bound. One can take the tracking sign exponent to be $D=B+D_0+2$. The initial marker differs from this cylinder momentum by an exponentially small times polynomial error, so it inherits the same sign and polynomial annulus.

The horizon and window exponents in (2) are fixed before $K,D$. Those later choices enlarge only fixed polynomial comparison constants. They do not increase the exponent of the number of tracked sites or of the small-gap detection threshold.

## A rapid return forces a remote first failure

Start the [directional tracking construction](uniform-defect-tracking.md) at a retained original entry, in the fixed window of size $O(n^F)$. Its momentum is the simple trace zero of the actual open-window monodromy. The [buffered marker theorem](buffered-defect-marker.md) bounds its drift directly from the open-boundary Lax flux; no periodic solution is substituted for the original one.

Up to the first background or guard-margin failure, the following conclusions hold on $[0,h_n]$:

* The same isolated trace zero controls the cylinder momentum and the two-gap crossover momentum. Choosing the smaller adjacent pair keeps its defect amplitude within the required scale. Changing that pair adds no spectral matching error.
* The outer cylinder coordinate and the crossover gap ratio retain their longitudinal sign. The defect completes at most $1+Cn^{A+B-1}$ transfers and remains well inside the fixed window.
* Emitted background spins are the encountered incoming background tags plus an additive $\epsilon_n^{1/3}\operatorname{poly}(n)$ error. All newly joined reduced-background gaps and the artificial endpoint overlap retain their margins.
* A core bond has normalized gap $d_i\leq a_n=C\epsilon_n n^{2B+2}$ at every time. The exponent in $a_n$ depends on the original momentum annulus, independently of $K,D$.

The initial slow-boundary collar excludes exit and reentry through a slow face while the defect is still in the original strip. Its strip coordinate crosses that strip in one direction. After the strip exit, the same original bond is either in the crossover outside the strip or is an ordinary emitted background bond. Consequently there is no second entry into the original $D_n$ before first failure or $h_n$.

The first-failure theorem also identifies every remaining failure with a downward crossing of an ordinary background or guard gap $d_j=b_n$, while a core gap $d_i\leq a_n$ is still present and $|i-j|\geq3$. Near-core margin losses are excluded by the local crossover and tag estimates. The available ordered output labels number at most $Cn^{2F}$.

The labeled first-failure map from originating entries to these crossing sections has multiplicity one. Indeed two origins with the same endpoint would, by invertibility, lie on the same orbit before that endpoint. The later one would be a second original entry during the earlier origin's good directional path, which was just excluded. The tracking convention uses the same marker branch along this path, so relabeling does not create additional origins.

## Stationary flux of the first failure

At deterministic time the stationary spins are iid uniform. For $|i-j|\geq3$, the actual downward crossing density of $d_j=b$ depends on four spins disjoint from the pair defining $d_i$. The [exact joint crossing law](defect-buffer-flux.md) is

\[
\nu_{j,b}^{\downarrow}(d_i\leq a)
=a\frac{\kappa\pi}{4}\sqrt{b(1-b)}.
\tag{5}
\]

Stationary flow-tube transport and multiplicity one therefore give

\[
\boxed{
\nu_n(\text{first failure before }h_n)
\leq C\kappa\epsilon_n
n^{2B+2+2F-K/2}
\leq C\epsilon_n n^{-q}.
}
\tag{6}
\]

The fine cutoff is chosen in the common full-measure set of regular levels where the coarea identities hold. Tangential crossings carry no originating flux in this choice. No deterministic-time product law is asserted at the random first-failure time; the section flux in (5) is transported back along actual trajectories instead.

Every origin with $\tau_n<h_n$ either was discarded initially or reaches this first failure before its return. Equations (4) and (6) prove (1). The flux calculation has no extra factor equal to the observation horizon, and it allows arbitrary exterior dynamics, including an invading defect beyond the initial window.

## Square-integrable Abel current

For unit clocks write

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}},
\qquad Q_\eta^B g_j
=\eta\int_0^\infty e^{-\eta t}G_B(t)g_j\,dt.
\tag{7}
\]

The integral is initially defined in $L^p$, $1<p<2$. Spatial stationarity makes the following bounds uniform in $j$. A fixed nonunit clock only rescales $\eta$.

Use the polynomial-horizon stationary decomposition $g=r+\sum_n p_n$ from [the positive roof bound](pulse-return-roof.md). Its fixed polynomial constant exponent is denoted by $M$. Choose $A>M+2$ and apply (1) with $q>A+2$.

If $A_n$ is the absolute pulse impulse and $\ell_n$ its support duration, then

\[
A_n\leq\frac2{\epsilon_n}\min(\ell_n,h_n),\qquad
\ell_n\leq\tau_n.
\]

On the long-roof event use the diagonal pulse-energy estimate; on the short-roof event use this deterministic amplitude-duration bound and (1). This gives the now unconditional estimate

\[
\boxed{
\int\frac{A_n^2}{\tau_n}\,d\nu_n
\leq C\left[n^{M-A}\log(e+n)+n^{A-q}\right].
}
\tag{8}
\]

It handles arbitrarily short roofs without assuming an inverse-roof moment. The positive return inequality, together with the diagonal pulse term and the initial-overhang bound, yields for some finite $M'$

\[
\|Q_\eta^Bp_n\|_2
\leq C\left[
n^{(M-A)/2}\sqrt{\log(e+n)}
+n^{(A-q)/2}+\epsilon_n^{1/2}n^{M'}
\right],\qquad0<\eta\leq1.
\tag{9}
\]

The right side is summable. The remainder $r$ is in $L^2$ and $Q_\eta^B$ is an $L^2$ contraction on it. The pulse sum in (9) agrees with the original $L^p$ resolvent by the stationary pulse construction and uniqueness of the $L^p$ limit. Consequently

\[
\boxed{
Q_\eta^Bg_j\in L^2\quad(\eta>0),\qquad
\sup_{0<\eta\leq1}\|Q_\eta^Bg_j\|_2<\infty.
}
\tag{10}
\]

For an arbitrary fixed $\eta>1$ the same roof inequality applies, with finite $\eta$-dependent diagonal and overhang factors. Uniformity as $\eta\to\infty$ is not claimed.

## Quantitative high-amplitude tail

The choice of polynomial cutoffs gives more than uniform integrability. For every fixed $s>0$, choose the original bad-geometry exponent $K_0>2s+3$. After its pulse constant exponent $M$ is fixed, take

\[
A>M+2s+4,\qquad q>A+2s+4.
\tag{11}
\]

These choices are compatible with (1), whose later fine tracking cutoff does not alter the pulse decomposition. Summing the high-shell bad-geometry and late-age remainders gives the bounds $CN^{(1-K_0)/2}$ and $CN^{(M-A+1)/2}$, respectively, plus exponentially small terms. Summing (9) for $n\geq N$ gives $CN^{-s}$ after the strict margins in (11) absorb its logarithm.

Since the original shell source is supported on $2^n\leq|g_j|<2^{n+1}$, these estimates concern the actual amplitude truncation:

\[
\boxed{
\sup_{0<\eta\leq1}
\left\|Q_\eta^B\left(g_j\mathbf1_{\{|g_j|\geq2^N\}}\right)\right\|_2
\leq C_sN^{-s}.
}
\tag{12}
\]

The constants may depend on $s$ and the corresponding proof cutoffs. The observable and its resolvent in (12) are the same for every choice; no source is changed in the conclusion.

## Inverse-logarithmic decay

Put $F_\eta=Q_\eta^Bg_j$ and split it into the Abel average of the source below amplitude $2^N$ and the high-source average $H_{\eta,N}$ in (12). The low-source average has pointwise norm at most $2^N$. On $|F_\eta|>2^{N+1}$ one consequently has $|F_\eta|\leq2|H_{\eta,N}|$. For $1<p<2$,

\[
\|F_\eta\|_2^2
\leq 2^{(N+1)(2-p)}\|F_\eta\|_p^p
+4\|H_{\eta,N}\|_2^2.
\tag{13}
\]

The [ordinary-current estimate](quantitative-cross-current.md), at $p=3/2$, gives

\[
\|F_\eta\|_{3/2}
\leq C\eta^{1/26}\log(e/\eta)^{1/4}.
\]

Choose $N=\lfloor\tfrac1{26}\log_2(1/\eta)\rfloor$ for sufficiently small $\eta$. Equations (12)–(13) yield

\[
\|F_\eta\|_2^2
\leq C\eta^{1/26}\log(e/\eta)^{3/8}
+C_s\log(e/\eta)^{-2s}.
\]

Thus, for every fixed $s>0$,

\[
\boxed{
\|Q_\eta^Bg_j\|_2
\leq C_s[\log(e/\eta)]^{-s},\qquad0<\eta\leq1.
}
\tag{14}
\]

The same conclusion holds for ordinary Cesàro current averages:

\[
\boxed{
\left\|\frac1T\int_0^T G_B(t)g_j\,dt\right\|_2
\leq C_s[\log(e+T)]^{-s},\qquad T\geq1.
}
\tag{15}
\]

Indeed, with $Y=Q_{1/T}^Bg_j$, the $L^p$ resolvent equation integrates to an expression whose $L^2$ norm is at most $3\|Y\|_2$. All terms on that expression are in $L^2$ by (10), so it also identifies the actual time integral there.

The new dynamical input behind (10)–(15) is the no-return geometry combined with the actual stationary first-failure flux. Finite diagonal pulse energy or one-point $L^p$ decay alone would not imply these conclusions. A power rate in the Abel frequency, a bound on spatially summed covariance, and the requested KPZ scaling remain separate questions.
