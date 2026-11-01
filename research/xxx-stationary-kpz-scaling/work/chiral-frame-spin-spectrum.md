# An evaluated chiral-frame spin spectrum

Date: 2026-11-01. Status: evaluated critical chiral-frame covariance, positive spectral consequence, and an actual flat-contour transport theorem, not independently reviewed. No numerical computation was performed.

The critical chiral Wilson line has an explicitly evaluable correlation with ordinary physical spin packets. Besides exponential attenuation, its covariance contains a triangular term coupling the two sides of the spatial anchor. That term is obtained from the actual ordered rotation product and cannot be reproduced by averaging an independent frame. When both profiles lie on the same side of the anchor, it vanishes: the positive temporal spectrum is then the velocity-two translation spectrum convolved with a Lorentzian.

Flatness also gives a uniform statement about the Ishimori frame itself. Applying chiral Euler time to its initial configuration is asymptotically the same as moving its spatial cut, uniformly over every Ishimori time. This retains the full Ishimori frame and does not evaluate its unknown critical-time law.

## Actual frame and source

Use the unit-clock selected groups and the rotation-normalized vector inner product

\[
Z_N(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j,
\qquad \langle F,G\rangle=\frac13\mathbb E[F\cdot G].
\]

Fix $\gamma\in\mathbb R$ and take

\[
\theta_N=\frac{2\sqrt3\gamma}{\sqrt N},
\qquad \lambda_N=\cot(\theta_N/2),
\qquad \alpha=8\gamma^2.
\tag{1}
\]

At $\gamma=0$, the temporal frame is the identity. Let $V_{B,\lambda_N}(Ns)$ be the actual ordered spinor Wilson line along the selected chiral flow. Its action on a vector packet defines

\[
\boxed{
C_{N,\gamma}^{B,\mathrm{fr}}(s;f,g)
=\frac13\mathbb E\!\left[
Z_N(f;n(0))\cdot
\operatorname{Ad}(V_{B,\lambda_N}(Ns)^\dagger)
Z_N(g;n_B(Ns))\right].}
\tag{2}
\]

The sources in (2) are ordinary physical spin packets. There is no independently chosen direction or temporal mark.

Write $U_{N,k}$ for the ordered spatial spinor product from the anchor to the integer cut $k$, with inverse products for $k<0$. The [Brownian-frame theorem](chiral-brownian-frame.md) proves, for every finite $S$ and every finite $p$,

\[
\boxed{
\sup_{|s|\leq S}
\|\operatorname{Ad}V_{B,\lambda_N}(Ns)
-\operatorname{Ad}U_{N,\lfloor-2Ns\rfloor}\|_p
\longrightarrow0.}
\tag{3}
\]

The supremum is outside the norm. Its joint finite-time limit is the spatial Brownian holonomy $\operatorname{Ad}U_\gamma(W;-2s)$ driven by the same initial white noise that produces the physical packet limit. The [chiral Euler theorem](chiral-euler-iteration.md) simultaneously replaces the last physical packet in (2) by $Z_N(g(\cdot+2s))$.

These two replacements are valid inside (2). For the frame replacement, Hölder bounds the error by the $L^2$ rotation error times the two packet $L^4$ norms. Those norms are bounded uniformly by product stationarity. Thus evaluating the limit of (2) reduces to one static expectation with its full ordered spatial product retained.

## Exact contacts inside an ordered rotation product

Let $n_1,\ldots,n_m$ be iid uniform spins and set

\[
R_i=\operatorname{Ad}\!\left(
\cos(\theta/2)I-i\sin(\theta/2)n_i\cdot\sigma\right),
\qquad P_m=R_m\cdots R_1,
\]

\[
\rho=\frac{1+2\cos\theta}{3},\qquad \mathbb E R_i=\rho I_3.
\tag{4}
\]

For spins whose labels are in this product, direct iid integration gives

\[
\boxed{
\mathbb E[n_i\cdot P_m n_j]
=\begin{cases}
\rho^{m-1},&i=j,\\
\dfrac23\sin^2\theta\,\rho^{m-2},&i<j,\\
0,&i>j.
\end{cases}}
\tag{5}
\]

The off-diagonal case requires $m\geq2$. If $i=j$ lies outside the product, the contact is $\rho^m$. Every other contact with an outside spin is zero.

Here is the ordered calculation. The diagonal identity uses $R_i n_i=n_i$, after averaging all other factors. For $i>j$, the two endpoint rotations can both be removed and the remaining centered spins give zero. For $i<j$, the only nonzero first spin moment of a rotation is

\[
\mathbb E[n^aR(n)_{bc}]
=\frac{\sin\theta}{3}\epsilon_{bac}.
\tag{6}
\]

All other factors average to scalar matrices. Contracting the two alternating tensors in (6) gives $6\sin^2\theta/9$, proving the middle line of (5). Reversing the product order reverses the inequality in that line. Replacing $\theta$ by $-\theta$ leaves its coefficient unchanged.

## The evaluated covariance

For $s\ne0$ let

\[
I_s=(\min(-2s,0),\max(-2s,0)),
\]

\[
\Xi_s(f,g)=\iint_{I_s\times I_s}
\mathbf1_{\{s(y-x)>0\}}f(x)g(y+2s)\,dx\,dy,
\qquad \Xi_0=0.
\tag{7}
\]

For real Schwartz profiles, uniformly for $s$ in every fixed compact interval,

\[
\boxed{
C_{N,\gamma}^{B,\mathrm{fr}}(s;f,g)
\longrightarrow
C_\gamma^{B,\mathrm{fr}}(s;f,g)
=e^{-\alpha|s|}
\left[\int f(x)g(x+2s)\,dx+\alpha\Xi_s(f,g)\right].}
\tag{8}
\]

To check the orientation and coefficient, take $s>0$ and $k=-m=\lfloor-2Ns\rfloor$. The rotation in (2), after (3), is

\[
\operatorname{Ad}U_{N,k}^\dagger
=R_{-1}\cdots R_{-m}.
\]

Thus (5) selects $-m\leq i<j<0$. With $h_j=g((j+m)/N)$, the static expectation is exactly

\[
\begin{aligned}
&\frac{\rho_N^m}{N}\sum_i f(i/N)h_i\\
&+\frac{\rho_N^{m-1}-\rho_N^m}{N}
\sum_{-m\leq i<0}f(i/N)h_i\\
&+\frac{2\sin^2\theta_N}{3N}\rho_N^{m-2}
\sum_{-m\leq i<j<0}f(i/N)h_j.
\end{aligned}
\tag{9}
\]

Empty off-diagonal sums are omitted when $m<2$. Now

\[
\rho_N=1-\frac{4\gamma^2}{N}+O(N^{-2}),
\qquad
\frac{2N}{3}\sin^2\theta_N\longrightarrow8\gamma^2=\alpha.
\]

The second line of (9) vanishes. The first and third are the one- and two-dimensional Riemann sums in (8). For $s<0$, the inverse product has the reversed spatial order, giving the reversed triangle in (7). Packet moment bounds and smooth profile tails make these passages uniform on compact $s$ intervals, including zero.

The second term of (8) is an explicit same-noise coupling. For example, choose nonnegative $f$ supported strictly in $(-2s,0)$ and nonnegative $g$ supported strictly in $(0,2s)$ with the corresponding triangle nonempty. Its contribution is strictly positive. Averaging the frame independently would retain only the first term and miss this contribution.

## A positive Lorentzian spectral law

If both profiles are supported on the same side of the anchor, then $\Xi_s(f,g)=0$ for every $s$. Hence

\[
\boxed{C_\gamma^{B,\mathrm{fr}}(s;f,g)
=e^{-8\gamma^2|s|}\int f(x)g(x+2s)\,dx.}
\tag{10}
\]

For a real profile $f$ supported on either half-line and $\gamma\ne0$, use the conventions

\[
\widehat f(p)=\int e^{-ipx}f(x)\,dx,
\qquad C(s)=\int e^{i\omega s}\,\mu(d\omega).
\]

The limiting positive temporal spectral measure therefore has the explicit density

\[
\boxed{
\frac{d\mu_{\gamma,f}^{B,\mathrm{fr}}}{d\omega}
=\int_{\mathbb R}\frac{|\widehat f(p)|^2}{2\pi}
\frac{8\gamma^2}{\pi[(8\gamma^2)^2+(\omega-2p)^2]}\,dp.}
\tag{11}
\]

Its total mass is $\|f\|_2^2$. At $\gamma=0$, the Lorentzian becomes the point mass at zero, recovering the velocity-two translation spectrum. At finite $N$, (2) with $f=g$ is the correlation of a vector under the actual unitary covariant chiral group. Thus its rescaled positive temporal spectral measures converge weakly to (11), by (8), continuity at zero, and preservation of their masses.

The simple density in (11) is a consequence of the support geometry in (7). It does not identify the frame as independent Brownian noise: the general covariance (8) retains the nonzero cross-anchor term.

## A flat-contour consequence for the Ishimori frame

Write $R_{A,\lambda}(t;n)=\operatorname{Ad}V_{A,\lambda}(t;n)$ and similarly for $B$. The actual two-time zero-curvature identity is

\[
R_{A,\lambda}(t;G_B(u)n)
=R_{B,\lambda}(u;G_A(t)n)
R_{A,\lambda}(t;n)R_{B,\lambda}(u;n)^{-1}.
\tag{12}
\]

At a spatial cut $k$, spatial flatness gives

\[
R_{A,\lambda,k}(t;n)
=\operatorname{Ad}U_{\lambda,k}(G_A(t)n)
R_{A,\lambda}(t;n)
\operatorname{Ad}U_{\lambda,k}(n)^{-1}.
\tag{13}
\]

Apply (3) to the two $B$ frames in (12), with $u=Ns$ and $k=\lfloor-2Ns\rfloor$. Stationarity of $G_A(t)$ makes its first replacement error exactly the same as the second, uniformly over $t\in\mathbb R$. All multiplying matrices are orthogonal. Consequently

\[
\boxed{
\sup_{t\in\mathbb R}\sup_{|s|\leq S}
\|R_{A,\lambda_N}(t)\circ G_B(Ns)
-R_{A,\lambda_N,\lfloor-2Ns\rfloor}(t)\|_p
\longrightarrow0,
\qquad p<\infty.}
\tag{14}
\]

Both suprema are outside the norm. This theorem is valid in particular on the critical Ishimori horizon $t=\tau N^{3/2}$, with no restriction on $\tau$ needed for the displayed replacement. It is an actual contour relation between the same selected dynamics at two cuts. The two endpoint spatial holonomies remain coupled to the original and evolved spin fields.

The [new perpendicular-current estimate](actual-pulse-return-bound.md) does not by itself simplify those endpoint couplings. For instance its bound $\|Q_\eta^Bg\|_2\leq C_r\log(e/\eta)^{-r}$, at Euler frequencies $\eta\asymp N^{-1}$, only gives an upper bound of order $N(\log N)^{-r}$ for a direct time integral of the $-Q_\eta^Bg/\lambda_N$ connection over $N^{3/2}$. That estimate alone does not tend to zero; cancellation in the ordered physical-time integral still requires additional information. Equation (14) transports the unknown critical $A$ frame without replacing it by an independently averaged frame.

The evaluated result here is the actual critical chiral temporal spectrum and its cross-anchor coupling, together with the uniform flat-contour relation (14). The critical Ishimori area–spin response, a long-time law for its temporal frame, and the stationary KPZ profile remain unresolved.
