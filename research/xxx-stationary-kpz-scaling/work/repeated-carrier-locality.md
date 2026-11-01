# Spatial locality of the radial map and filtered current

Date: 2026-11-01. Status: analytic conditional-block estimate, not independently reviewed. No numerical computation was performed.

Separating repeated radial labels by a small amount gives a quantitative reconstruction of the actual repeated map from a finite block of its original iid spin chain. The separation error is controlled by commutativity and the exact two-carrier law. All reconstruction takes place before applying any transformation, so no independence of truncated output rows is required.

A single-spin time estimate then gives actual continuous chiral locality of order $C_T\sqrt{\log L/L}$. Combined with the new absolute high-amplitude regularization of the current, it gives an algebraic conditional-block approximation of the actual chiral-filtered current, uniformly when the averaging time is at most $L^\alpha$ for any fixed $0<\alpha<1/2$. The algebraic exponent is positive but remains below the threshold needed for a direct susceptibility-tail argument.

## Repeated-map estimate

Write

\[
T=\mathcal T_{1,0},\qquad
n_j=N_{1,0}(T^jW),\qquad
\mathcal T_a=\mathcal T_{a,0},\qquad
N_a=N_{a,0}(W).
\]

The operators are Koopman operators on the stationary probability space. They commute, preserve the probability measure, and restrict to the iid cut-chain factor. Fix

\[
\eta=1+\epsilon,\qquad
0<\epsilon\leq\tfrac12,\qquad
U_\epsilon=\mathcal T_\eta T^{-1}.
\]

For \(a>1\), define

\[
\rho_1(a)=\frac{a^2-1}{2a}
\log\frac{a+1}{a-1},\qquad
q_\epsilon=\rho_1(1+3\epsilon/2),\qquad
\lambda_\epsilon=-\log q_\epsilon.
\tag{1}
\]

Here \(0<q_\epsilon<1\), and

\[
q_\epsilon\asymp\epsilon\log(e/\epsilon),\qquad
\lambda_\epsilon
=\log(1/\epsilon)-\log\log(1/\epsilon)+O(1)
\tag{2}
\]

as \(\epsilon\downarrow0\). There is an absolute constant \(C\) such that, for all integers \(m,L\geq1\),

\[
\boxed{
\left\|\mathcal T_\eta^m n_0-
\mathbb E[\mathcal T_\eta^m n_0\mid n_0,\ldots,n_{L-1}]\right\|_2
\leq
\min\left\{1,\frac{Cm^2}{\epsilon}
\exp\left[-\frac{\lambda_\epsilon L}{4(m+1)}\right]\right\}.
}
\tag{3}
\]

The norm is the ordinary \(L^2\) norm of the Euclidean vector. For the centered map, the same right side bounds

\[
\boxed{
\left\|U_\epsilon^m n_0-
\mathbb E[U_\epsilon^m n_0\mid
n_{-m},\ldots,n_{L-m-1}]\right\|_2.
}
\tag{4}
\]

For \(U_\epsilon^{-m}n_0\), the corresponding block is \([m+1-L,m]\). In particular, \(\mathcal T_\eta^mn_0\) is measurable from the original one-sided chain for every finite \(m\).

## Parameter continuity on the actual probability space

The same-input angle law in [the refactorization construction](orientation-refactorization.md#coupled-angle-law-from-independent-cut-carrier) has density

\[
\frac{(a^2-b^2)^2}
{2(a^2+b^2-2abz)^2},\qquad -1<z<1,
\]

for \(z=N_a\cdot N_b\) and distinct positive radii \(a,b\). Integrating \(2(1-z)\) gives the exact identity

\[
\boxed{
\mathbb E|N_a-N_b|^2
=\frac{(a-b)^2(a+b)^2}{4a^2b^2}
\log\frac{(a+b)^2}{(a-b)^2}
-\frac{(a-b)^2}{ab}.
}
\tag{5}
\]

Thus, uniformly for \(a,b\in[1,2]\) and \(0<d=|a-b|\leq1/4\),

\[
\|N_a-N_b\|_2
\leq Cd\sqrt{\log(e/d)}.
\tag{6}
\]

The exact vector exchange is

\[
\mathcal T_a n_0=n_0+a(TN_a-N_a).
\]

Since \(T\) is an isometry and \(|N_b|=1\), subtracting this identity at \(a,b\) proves

\[
\boxed{
\|(\mathcal T_a-\mathcal T_b)n_0\|_2
\leq Cd\sqrt{\log(e/d)}.
}
\tag{7}
\]

These are estimates for the coupled carriers and transformations on the common stationary probability space, rather than estimates between their separate marginal laws.

## Separate the repeated label

Choose

\[
0<\delta\leq\frac{\epsilon}{2m},\qquad
a_r=\eta+r\delta\quad(1\leq r\leq m),\qquad
V_m=\prod_{r=1}^m\mathcal T_{a_r}.
\tag{8}
\]

All these labels belong to \([1+\epsilon,1+3\epsilon/2]\subset[1,2]\), and \(|a_r-\eta|\leq\epsilon/2\leq1/4\). Commutativity moves every other transformation in a telescoping term to the isometric side of its difference. Equation (7) therefore gives

\[
\begin{aligned}
\|V_mn_0-\mathcal T_\eta^mn_0\|_2
&\leq\sum_{r=1}^m
\|(\mathcal T_{a_r}-\mathcal T_\eta)n_0\|_2\\
&\leq C\sum_{r=1}^m
r\delta\sqrt{\log(e/(r\delta))}\\
&\leq Cm^2\delta\sqrt{\log(e/\delta)}.
\end{aligned}
\tag{9}
\]

No assertion about the distribution of an approximate transformed chain enters this estimate.

## Lipschitz constant of a distinct-label word

The [same-input companion formula](orientation-refactorization.md#transformed-carrier-from-the-original-pair), specialized to zero rapidity, is

\[
\mathcal T_bN_a=\Phi_{a,b}(N_a,N_b),\qquad
\Phi_{a,b}(x,y)=O_{ax-by}x,\qquad
O_v=2\frac{vv^{\mathsf T}}{|v|^2}-I.
\tag{10}
\]

For unit vectors \(x,y\),

\[
|ax-by|\geq|a-b|,
\qquad
\|dO_v\|\leq C|v|^{-1}.
\]

Consequently, for \(a,b\in[1,2]\) and \(|a-b|\geq\delta\), the two coordinate Lipschitz constants of \(\Phi_{a,b}\) are at most \(C/\delta\). Derivative bounds on the sphere imply the corresponding global chordal-distance bounds after an absolute change of constant.

For completeness, keep coordinatewise coefficients for a function of old carrier directions:

\[
|F(x_0,\ldots,x_{r-1})-F(y_0,\ldots,y_{r-1})|
\leq\sum_{i<r}d_i|x_i-y_i|,
\qquad D=\sum_{i<r}d_i.
\tag{11}
\]

Applying a new radius \(b\) substitutes
\(\Phi_{a_i,b}(x_i,z)\) for each old direction \(x_i\). Each old coordinate then has coefficient at most \((C/\delta)d_i\). The new coordinate \(z\) has coefficient at most \((C/\delta)\sum_i d_i\). Therefore the sum of all new coefficients is at most

\[
\frac{C_0}{\delta}D
\tag{12}
\]

for an absolute \(C_0\geq1\). In particular, (12) has no extra factor equal to the number of old labels.

Start with the identity function \(N_1=n_0\), whose coefficient sum is one, and apply the radii in increasing order. Every pair of distinct labels in \(\{1,a_1,\ldots,a_m\}\) is separated by at least \(\delta\); the distance from 1 is at least \(\epsilon\). It follows by induction that

\[
V_mn_0=F_m(N_1,N_{a_1},\ldots,N_{a_m})
\]

for a sphere-valued function with a coordinatewise Lipschitz bound whose coefficient sum satisfies

\[
\boxed{D_m\leq(C_0/\delta)^m.}
\tag{13}
\]

Only distinct-label companion formulas have been used. There is no same-label substitution at its singular denominator.

## Reconstruct the original carrier

The [sequential reconstruction theorem](sequential-carrier-reconstruction.md#finite-chain-reconstruction) supplies, for every original radius \(a_r\), a sphere-valued approximation \(N_{a_r}^{(L)}\) measurable from \(n_0,\ldots,n_{L-1}\), with

\[
\|N_{a_r}-N_{a_r}^{(L)}\|_2
\leq2\rho_1(a_r)^{L/2}
\leq2q_\epsilon^{L/2}.
\tag{14}
\]

The last inequality uses that \(\rho_1(a)\) increases for \(a>1\): write it as \(h/\sinh h\), where \(h=\log[(a+1)/(a-1)]\) decreases with \(a\). The base carrier \(N_1=n_0\) is exact. Different reconstructed carriers may be dependent; the coordinatewise Lipschitz estimate and Minkowski's inequality require no independence between them. They give

\[
\left\|V_mn_0-
F_m(n_0,N_{a_1}^{(L)},\ldots,N_{a_m}^{(L)})\right\|_2
\leq2(C_0/\delta)^m e^{-\lambda_\epsilon L/2}.
\tag{15}
\]

Conditional expectation is the best \(L^2\) approximation from the block. Combining (9) and (15), and writing the left side of (3) as \(E_{m,L}\), proves the useful unoptimized bound

\[
\boxed{
E_{m,L}\leq
Cm^2\delta\sqrt{\log(e/\delta)}
+2(C_0/\delta)^m e^{-\lambda_\epsilon L/2},
\qquad 0<\delta\leq\epsilon/(2m).
}
\tag{16}
\]

This is the only invocation of iid reconstruction: it is applied to the original carriers in (14), before evaluating their distinct-label word.

## Optimization and centering

Set

\[
x=\frac{\lambda_\epsilon L}{2(m+1)}.
\]

If \(x\geq\log(2C_0m/\epsilon)\), take \(\delta=C_0e^{-x}\). This is admissible in (16), its second term equals \(2e^{-x}\), and its first term is bounded by

\[
Cm^2\sqrt{1+x}\,e^{-x}\leq Cm^2e^{-x/2}.
\tag{17}
\]

If \(x<\log(2C_0m/\epsilon)\), the trivial orthogonal-projection estimate \(E_{m,L}\leq\|\mathcal T_\eta^mn_0\|_2=1\) applies. After increasing an absolute constant,

\[
1\leq\frac{Cm^2}{\epsilon}e^{-x/2}
\]

throughout this second regime: its right side is bounded below by a constant times \(m^{3/2}\epsilon^{-1/2}\). These two regimes prove (3).

Since \(U_\epsilon^m=T^{-m}\mathcal T_\eta^m\), shifting both the approximated function and its conditioning sigma-field proves (4). For negative powers use the spatial reversal \(R\), for which

\[
Rn_j=n_{-j-1},\qquad
R\mathcal T_aR=\mathcal T_a^{-1},\qquad
RTR=T^{-1}.
\]

Thus \(U_\epsilon^{-m}n_0=RU_\epsilon^mn_{-1}\). Reflecting the positive-power block \([-m-1,L-m-2]\) for \(n_{-1}\) gives \([m+1-L,m]\), as claimed.

## Scope of the discrete estimate

The estimate is exponential in block length with rate \(\lambda_\epsilon/[4(m+1)]\). It keeps its explicit dependence on both the number of repeated steps and the distance from the base radius. For \(m\epsilon\) fixed, this rate is not uniform as \(\epsilon\downarrow0\), and the centered block has left endpoint \(-m\). The estimate alone therefore does not assert an exponential locality bound for the continuous chiral flow. A continuous-flow consequence must also control the approximation of that flow by the repeated radial map.

## A sharper single-spin time estimate

Let $G_B(t)$ be the selected unit-clock chiral group and put $\mathcal D_\epsilon=(U_\epsilon-I)/\epsilon$. The actual tangent estimate in [the radial-step calculation](radial-step-discretization.md) gives

\[
\|(-B-\mathcal D_\epsilon)n_j\|_1
\leq C\epsilon\log(e/\epsilon).
\tag{18}
\]

The exact step-current Gram in [the continuous Euler proof](chiral-euler-iteration.md#exact-index-current-and-its-spatial-gram) separately gives

\[
\|\mathcal D_\epsilon n_j\|_2
\leq C\sqrt{\log(e/\epsilon)}.
\tag{19}
\]

Indeed $\mathcal D_\epsilon n_j$ is the difference of two translates of the step current $H_\epsilon=(2+\epsilon)n+h_\epsilon$, and $\|h_\epsilon\|_2^2\leq C\log(e/\epsilon)$. The estimate is uniform in the site.

For $t\geq0$, write $P_{t/\epsilon}$ for a Poisson variable and $m=\lfloor t/\epsilon\rfloor$. Commutation and the $L^1$ Duhamel identity give

\[
\|G_B(-t)n_j-e^{t\mathcal D_\epsilon}n_j\|_1
\leq Ct\epsilon\log(e/\epsilon).
\]

Both vector observables have pointwise norm at most one: the second is a convex average of unit-spin observables. Their difference therefore has squared $L^2$ norm at most twice its $L^1$ norm. For the remaining Poisson error use (19) directly in $L^2$:

\[
\begin{aligned}
\|e^{t\mathcal D_\epsilon}n_j-U_\epsilon^mn_j\|_2
&\leq\mathbb E|P_{t/\epsilon}-m|
\|(U_\epsilon-I)n_j\|_2\\
&\leq C(\sqrt{t\epsilon}+\epsilon)
\sqrt{\log(e/\epsilon)}.
\end{aligned}
\]

Consequently

\[
\boxed{
\|G_B(-t)n_j-U_\epsilon^{\lfloor t/\epsilon\rfloor}n_j\|_2
\leq C(\sqrt{t\epsilon}+\epsilon)
\sqrt{\log(e/\epsilon)},\qquad t\geq0.
}
\tag{20}
\]

This improves the result of interpolating the whole $L^1$ Poisson error: that interpolation would unnecessarily lose another square root. Negative time is handled by inverse powers and the reflection used above. No instantaneous $L^2$ domain for $Bn_j$ is asserted; only the bounded-step derivative belongs to $L^2$.

## Conditional locality of the selected continuous spin

Let $\mathcal C_L=\sigma(n_{-L},\ldots,n_{L+1})$ and $\Pi_L=\mathbb E[\,\cdot\mid\mathcal C_L]$. There are absolute $C,L_0$ such that, for $T\geq0$ and $L\geq C(1+T)$,

\[
\boxed{
\begin{aligned}
\max_{j\in\{0,1\}}\sup_{|t|\leq T}
\|G_B(t)n_j-\Pi_LG_B(t)n_j\|_2
\leq C\bigg[
&(1+T)\sqrt{\frac{\log(e+L)}L}\\
&+\frac{(1+T)^{16}[\log(e+L)]^{16}}{L^{13}}
\bigg].
\end{aligned}
}
\tag{21}
\]

The trivial bound one may be used whenever its right side is larger. In particular the error is $O_T(\sqrt{\log L/L})$ at each fixed time horizon.

To prove (21), choose an absolute $K=128$ and put $\epsilon=K(1+T)/L$; increase the lower threshold on $L$ so that $\epsilon\leq1/2$. For $m=\lfloor|t|/\epsilon\rfloor$ one has $m+1\leq2L/K$. The positive and negative blocks in (4), and their shifts for $j=1$, are contained in $\mathcal C_L$. The case $m=0$ needs no discrete locality error. For $m\geq1$, equation (3) bounds that error by

\[
\frac{Cm^2}{\epsilon}q_\epsilon^{L/[4(m+1)]}
\leq CL^3 q_\epsilon^{16}
\leq C\frac{(1+T)^{16}[\log(e+L)]^{16}}{L^{13}},
\]

where the absolute constant absorbs $K$ and the estimate $q_\epsilon\leq C\epsilon\log(e/\epsilon)$. The time error in (20) is at most the first term in (21). The inequality $\|(I-\Pi_L)X\|_2\leq2\|X-Y\|_2+\|(I-\Pi_L)Y\|_2$ completes the proof. Every carrier approximation is still taken in the original input block.

## Locality of the actual filtered current

Write

\[
g_0=\frac{n_0\times n_1}{1+n_0\cdot n_1},
\qquad F_\eta=Q_\eta^Bg_0
=\eta\int_0^\infty e^{-\eta t}G_B(t)g_0\,dt,
\qquad0<\eta\leq1.
\tag{22}
\]

The [actual return theorem](actual-pulse-return-bound.md#quantitative-high-amplitude-tail) gives, for every $s>0$,

\[
\sup_{0<\eta\leq1}
\|Q_\eta^B(g_0\mathbf1_{\{|g_0|>R\}})\|_2
\leq C_s[\log(e+R)]^{-s},\qquad R\geq2.
\tag{23}
\]

The same pulse estimates give this version for all $R$: retain whole shells above the adjacent dyadic threshold and the required part of the one boundary shell. Its absolute pulse impulse and the bad-geometry/late-age source norms are bounded by those of the full shell. No operator monotonicity for a signed cutoff, or bound on an unaveraged high-current $L^2$ norm, is used.

Choose a nonincreasing smooth $\chi:[0,\infty)\to[0,1]$ equal to one on $[0,1]$ and zero on $[2,\infty)$, and define $g_R=\chi(|g_0|/R)g_0$. The map $(u,v)\mapsto g_R(u,v)$ is globally Lipschitz on $S^2\times S^2$, with constant $CR^2$. Its differential in either tangent direction has this bound because a tangent derivative of $u\cdot v$ is at most $\sqrt{1-(u\cdot v)^2}$; the denominator of the uncut current is at least $cR^{-2}$ on the retained region. The cutoff derivative has the same order. Also $\|g_R\|_2\leq C\sqrt{\log(e+R)}$ by the exact current tail.

The difference $g_0-g_R$ is a positive Stieltjes average of the hard high-amplitude sources in (23). Minkowski therefore gives the same bound for its Abel average. To approximate $G_B(t)g_R$ from $\mathcal C_L$, normalize each conditional mean $\Pi_LG_B(t)n_j$ to a unit vector, using a fixed unit vector if that mean is zero. For any unit $n$ and vector $v$ in the unit ball, this normalization has error at most $2|n-v|$. Applying the cutoff-current Lipschitz estimate and (21) thus gives a block approximation of $G_B(t)g_R$ with error at most $CR^2$ times the right side of (21), with $T=|t|$.

Integrate this estimate for $0\leq t\leq cL$, where the lower threshold of (21) holds, and use $\|G_B(t)g_R\|_2=\|g_R\|_2$ for the remaining exponential tail. Conditional expectation commutes with this Bochner integral. Since

\[
\eta\int_0^\infty e^{-\eta t}(1+t)^r\,dt
\leq C_r\eta^{-r},\qquad0<\eta\leq1,
\]

we obtain the explicit estimate

\[
\boxed{
\begin{aligned}
\|F_\eta-\Pi_LF_\eta\|_2
\leq{}& C_s[\log(e+R)]^{-s}\\
&+CR^2\left[
\frac1\eta\sqrt{\frac{\log(e+L)}L}
+\frac{[\log(e+L)]^{16}}{\eta^{16}L^{13}}
\right]\\
&+C\sqrt{\log(e+R)}e^{-c\eta L},
\qquad R\geq2.
\end{aligned}
}
\tag{24}
\]

All terms concern the actual untruncated resolvent in (22). The cutoff is only an approximation within its proof.

For every fixed $\alpha<1/2$, choose $R=L^{(1-2\alpha)/8}$. The last two lines of (24) then decay as a positive power of $L$, up to logarithms, uniformly over $\eta\geq L^{-\alpha}$. Since the first line allows every $s$, the consequence is

\[
\boxed{
\sup_{L^{-\alpha}\leq\eta\leq1}
\|Q_\eta^Bg_0-\Pi_LQ_\eta^Bg_0\|_2
\leq C_{s,\alpha}[\log(e+L)]^{-s}
\quad\text{for every }s>0,\ 0<\alpha<\tfrac12.
}
\tag{25}
\]

Translation gives the corresponding centered block at any bond. In particular every fixed positive Abel width has a quantitative local approximation by the original iid spin configuration.

## Algebraic approximation from the absolute power tail

The stronger [power-current theorem](power-current-decay.md#absolute-high-amplitude-source) now gives a fixed $\theta>0$ with

\[
\boxed{
\sup_{0<\eta\leq1}
\|Q_\eta^B(|g_0|\mathbf1_{\{|g_0|>R\}})\|_2
\leq CR^{-\theta}.
}
\tag{26}
\]

Positivity makes it applicable to the smooth source remainder above, with no extra cancellation assumption. Replace the first line of (24) by $CR^{-\theta}$ and write

\[
A_{L,\eta}=\frac1\eta\sqrt{\frac{\log(e+L)}L}
+\frac{[\log(e+L)]^{16}}{\eta^{16}L^{13}},
\qquad r=\frac{\theta}{\theta+2}.
\tag{27}
\]

When $A_{L,\eta}$ is small, choose $R=A_{L,\eta}^{-1/(\theta+2)}$. Its logarithm is at most $C\log(e+L)$ because $\eta\leq1$. When this choice is below the fixed lower cutoff in (26), the uniform $L^2$ bound on $F_\eta$ supplies the same estimate after increasing the constant. Thus

\[
\boxed{
\|F_\eta-\Pi_LF_\eta\|_2
\leq C\min\{1,A_{L,\eta}^{\,r}\}
+C\sqrt{\log(e+L)}e^{-c\eta L}.
}
\tag{28}
\]

In particular, for every fixed $0<\alpha<1/2$,

\[
\boxed{
\sup_{L^{-\alpha}\leq\eta\leq1}
\|Q_\eta^Bg_0-\Pi_LQ_\eta^Bg_0\|_2
\leq C_\alpha
L^{-(1/2-\alpha)\theta/(\theta+2)}
[\log(e+L)]^{\theta/[2(\theta+2)]}.
}
\tag{29}
\]

The second term of $A_{L,\eta}$ and the exponential remainder are smaller than the displayed bound in this range. At every fixed $\eta>0$ the resulting algebraic block exponent, apart from the displayed logarithm, is $\theta/[2(\theta+2)]$. This is an estimate of the actual selected-flow current from its original spin block, not a truncation of an independent-row surrogate.

## Remaining spatial-response issue

Equations (21) and (28) close the specific repeated-truncation gap: an entire actual iterate and its continuous limit have been localized without assuming the inputs of truncated rows remain iid. The separated-label construction supplies that missing dependence control.

These rates do not imply finite susceptibility. The current's block exponent $\theta/[2(\theta+2)]$ is smaller than $1/2$, so the dyadic errors remain nonsummable after multiplication by the square-root block-size factor in the spatial-fiber tail estimate. Even the spin locality rate $L^{-1/2}\sqrt{\log L}$ is at that borderline. Removing the Fejér logarithm still requires a sharper source-specific spatial estimate, cancellation among translates, or another bound on the complete averaged covariance. No bounded Fejér constant or KPZ profile is claimed here.
