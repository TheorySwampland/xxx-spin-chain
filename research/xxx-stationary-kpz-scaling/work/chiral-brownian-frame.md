# The critical chiral frame is a spatial Brownian holonomy

Date: 2026-11-01. Status: analytic same-noise limit for the selected chiral flow and its actual adjoint temporal frame, not independently reviewed. No numerical computation was performed.

On chiral time $Ns$ and critical spectral label $\lambda\asymp\sqrt N$, the actual temporal frame converges to the spatial Brownian parallel transport from the original anchor to the translated anchor $-2s$. The driving Brownian field is the initial spin fluctuation field itself. The result follows from the [continuous chiral Euler theorem](chiral-euler-iteration.md), the [critical spatial gauge limit](critical-spatial-twist.md), and exact lattice reanchoring. The temporal frame is never replaced by an independent random rotation.

The statement identifies the physical $\mathrm{SO}(3)$ frame and its joint finite-dimensional time law. It does not identify a signed $\mathrm{SU}(2)$ temporal lift, prove convergence in a temporal path topology, or evaluate the Ishimori KPZ profile.

## Critical label and the common field

Use unit clocks, the selected commuting groups $G_A,G_B$, and iid uniform spins $n_j\in S^2$. Fix $\gamma\in\mathbb R$ and set

\[
\theta_N=\frac{2\sqrt3\gamma}{\sqrt N},
\qquad \lambda_N=\cot(\theta_N/2),
\qquad C_{N,j}=e^{-i\theta_N n_j\cdot\sigma/2}.
\tag{1}
\]

At $\gamma=0$ use $\lambda_N=\infty$ and the identity frame. Let $U_{N,0}=I$ and $U_{N,j+1}=C_{N,j}U_{N,j}$, with inverse products on the negative half. Write $D_{\theta_N}n_j=\operatorname{Ad}(U_{N,j}^\dagger)n_j$ and $\mathcal T_NF=F\circ D_{\theta_N}$.

The initial normalized spin field $W_N(x)$ is the anchored signed partial sum $\sqrt{3/N}\sum_{0\leq j<Nx}n_j$, with the corresponding negative sum for $x<0$. The static joint limit is

\[
(W_N,U_{N,\lfloor N\cdot\rfloor},W_N\circ D_{\theta_N})
\Longrightarrow (W,U_\gamma,W^\gamma).
\tag{2}
\]

Here $W$ is two-sided standard three-component Brownian motion and

\[
dU_\gamma(x)=-i\gamma\sigma\cdot\circ dW(x)\,U_\gamma(x),
\qquad U_\gamma(0)=I,
\qquad dW^\gamma=\operatorname{Ad}(U_\gamma^\dagger)dW.
\tag{3}
\]

The negative half uses the inverse-product orientation specified in the spatial-gauge note. These are measurable functionals of the same $W$ by the strong solution of the matrix equation. For any finite collection of $\gamma$ values, the same static proof gives (2) jointly: the finite collection of matrix equations is driven by the one common spin martingale, hence by the one common Brownian field.

The actual chiral frame is

\[
\frac{d}{dt}V_{B,\lambda}(t)
=C_{B,0}(\lambda;n_B(t))V_{B,\lambda}(t),
\qquad V_{B,\lambda}(0)=I,
\]

\[
C_{B,0}(\lambda)
=\frac{i(\lambda Q_0+G_0)\cdot\sigma}{1+\lambda^2},
\qquad
Q_0=\frac{n_{-1}+n_0}{1+n_{-1}\cdot n_0},
\quad
G_0=\frac{n_{-1}\times n_0}{1+n_{-1}\cdot n_0}.
\tag{4}
\]

Its adjoint is denoted by $R_{N,\gamma}(s)=\operatorname{Ad}V_{B,\lambda_N}(Ns)$.

## Euler transport extends to measurable critical sources

For a Schwartz profile, put $Z_N(f)=\sqrt{3/N}\sum_jf(j/N)n_j$ and let the index shift satisfy $Tn_j=n_{j+1}$. Set

\[
k_N(s)=\lfloor-2Ns\rfloor.
\tag{5}
\]

The chiral Euler theorem and the $O(N^{-1})$ profile-rounding error give

\[
\sup_{|s|\leq S}\|G_B(Ns)Z_N(f)-T^{k_N(s)}Z_N(f)\|_2\longrightarrow0.
\tag{6}
\]

The following extension does not require continuity of an Itô integral in the uniform topology. Suppose a finite-dimensional observable $F_N$ has joint static convergence with every finite family of spin packets to $F(W)$, where $F(W)$ is measurable with respect to $W$, belongs to $L^2$, and

\[
\mathbb E|F_N|^2\longrightarrow\mathbb E|F(W)|^2.
\tag{7}
\]

Then

\[
\boxed{
\sup_{|s|\leq S}
\|G_B(Ns)F_N-T^{k_N(s)}F_N\|_2\longrightarrow0.
}
\tag{8}
\]

To prove it, approximate $F(W)$ in $L^2$ by a bounded Lipschitz function $p$ of finitely many smooth Brownian packets $W(f_1),\ldots,W(f_m)$. Such cylinder functions are dense because smooth packet coordinates generate the Brownian field. Joint convergence and (7), after expanding the square, imply

\[
\lim_{N\to\infty}
\|F_N-p(Z_N(f_1),\ldots,Z_N(f_m))\|_2
=\|F(W)-p(W(f_1),\ldots,W(f_m))\|_2.
\tag{9}
\]

The cross term converges by boundedness of $p$ and the uniform second-moment bound. Both $G_B$ and $T$ are measure-preserving composition operators, so their two approximation errors in (9) have the same norm. On the cylinder itself, its Lipschitz constant and (6) bound the difference by a finite sum tending to zero, uniformly for $|s|\leq S$. Take $N\to\infty$ first and then improve the cylinder approximation. This proves (8).

The class includes bounded spatial holonomies, critically twisted spin packets, the quadratic area source of [the Ward calculation](critical-frame-ward.md), and finite polynomials of spin packets. Their static joint limits are functions of $W$ and their second moments converge. For twisted packets this also follows from the exact iid law of the transformed spins and its uniform higher moments. Thus the extension retains the nonlinear gauge's same-noise coupling rather than replacing it by a Gaussian source with the same covariance.

The same argument, using the packet increment estimate

\[
\|[G_A(h)-I]Z_N(f)\|_2
\leq C_f\min\left\{1,
\left(\frac{|h|\sqrt{\log(e+N)}}N\right)^{2/3}\right\},
\tag{10}
\]

shows that $[G_A(h_N(s))-I]F_N\to0$ in $L^2$, uniformly on bounded $s$ whenever $\sup_s|h_N(s)|=O(\sqrt N)$. No quantitative rate for the general extension (8) is claimed: the finite-cylinder approximation is taken after the large-$N$ limit.

## Exact reanchoring of the spatial gauge

For every integer $k$ and every configuration, the anchored products satisfy

\[
U_{N,j}(T^kn)=U_{N,j+k}(n)U_{N,k}(n)^\dagger.
\tag{11}
\]

Consequently,

\[
D_{\theta_N}(T^kn)_j
=\operatorname{Ad}(U_{N,k})\,(D_{\theta_N}n)_{j+k}.
\]

For every covariant vector packet this reads

\[
\boxed{
T^k\mathcal T_NZ_N(f)
=\operatorname{Ad}(U_{N,k})\,\mathcal T_NT^kZ_N(f).
}
\tag{12}
\]

This is an exact lattice identity, including negative $k$. Its Brownian counterpart, with $(\tau_aW)(x)=W(x+a)-W(a)$, is

\[
U_\gamma(\tau_aW;x)=U_\gamma(W;x+a)U_\gamma(W;a)^\dagger,
\]

\[
\boxed{
\mathscr D_\gamma(\tau_aW)
=\operatorname{Ad}(U_\gamma(W;a))\,\tau_a(\mathscr D_\gamma W).
}
\tag{13}
\]

The Brownian formula follows either from the Stratonovich product rule or by passing the exact identities (11)–(12) through the joint static limit. It preserves the anchor dependence of the gauge transformation.

## Identification of the actual temporal rotation

The [covariant chiral intertwining](frame-corrector-mixing.md) gives exactly

\[
\operatorname{Ad}(V_{B,\lambda_N}(Ns)^\dagger)
G_B(Ns)\mathcal T_NZ_N(f)
=\mathcal T_NG_A(-Ns\sin\theta_N)
G_B(Ns\cos\theta_N)Z_N(f).
\tag{14}
\]

The $A$ time on the right is $O(\sqrt N)$ and $Ns(\cos\theta_N-1)=O(1)$, uniformly on bounded $s$. Equations (6) and (10), commutation of the physical groups, and unitarity of $\mathcal T_N$ therefore imply

\[
\sup_{|s|\leq S}
\left\|\text{right side of (14)}
-\mathcal T_NT^{k_N(s)}Z_N(f)\right\|_2\longrightarrow0.
\tag{15}
\]

For this ordinary-packet comparison the error is bounded by $C_{f,S,\gamma}[\log(e+N)]^{-1/8}$. On the left of (14), apply (8) to the critically twisted source $F_N=\mathcal T_NZ_N(f)$, whose limit is $W^\gamma(f)$. Multiplication by the actual temporal rotation preserves the pointwise vector norm. Combining the resulting approximation with (12) gives

\[
\sup_{|s|\leq S}
\left\|
\left[\operatorname{Ad}\!\left(V_{B,\lambda_N}(Ns)^\dagger
U_{N,k_N(s)}\right)-I_3\right]
\mathcal T_NT^{k_N(s)}Z_N(f)
\right\|_2\longrightarrow0.
\tag{16}
\]

Three packet detectors identify the whole rotation. Choose real smooth compact profiles $f_1,f_2,f_3$ with pairwise disjoint supports and $\int f_r^2=1$. Let $M_N(s)$ have columns $\mathcal T_NT^{k_N(s)}Z_N(f_r)$. The twisted chain is exactly iid uniform, so the distribution of this matrix is independent of $s$, $k_N(s)$ and $\theta_N$. Its three columns are independent and converge to three independent standard Gaussian vectors. Hence

\[
\lim_{\eta\downarrow0}\limsup_{N\to\infty}
\sup_s\mathbb P\{\sigma_{\min}(M_N(s))<\eta\}=0.
\tag{17}
\]

For any rotation $R$, $\|R-I\|\leq\|(R-I)M\|/\sigma_{\min}(M)$. Use this inequality on the event $\sigma_{\min}\geq\eta$, and (16) for the three columns. Then send $N\to\infty$ and $\eta\downarrow0$. The rotation and the detector matrix need not be independent. Boundedness of the rotation difference upgrades the resulting probability convergence to every finite $L^p$. Thus

\[
\boxed{
\sup_{|s|\leq S}
\left\|R_{N,\gamma}(s)
-\operatorname{Ad}(U_{N,k_N(s)})\right\|_p
\longrightarrow0,
\qquad 1\leq p<\infty.
}
\tag{18}
\]

The supremum in (18) is outside the probability norm. This is not an estimate of the supremum along a time path.

The replacement also holds inside ordinary packet correlations. If $F_N=Z_N(f)$ and $H_N=G_B(Ns)Z_N(g)$, their fourth moments are uniformly bounded by the initial iid law and stationarity. Hence, with $\widetilde R_N=\operatorname{Ad}(U_{N,k_N(s)})$,

\[
\left|\mathbb E\bigl[F_N\cdot(R_{N,\gamma}^{\mathsf T}
-\widetilde R_N^{\mathsf T})H_N\bigr]\right|
\leq\|R_{N,\gamma}-\widetilde R_N\|_2
\|F_N\|_4\|H_N\|_4\longrightarrow0.
\tag{18a}
\]

The convergence is uniform on bounded $s$. No independence between the rotation and either unbounded packet is used.

## The same-noise temporal limit

Equations (2) and (18) identify, jointly for every finite collection of macroscopic times and critical labels,

\[
\boxed{
R_{N,\gamma}(s)\Longrightarrow
R_\gamma(s):=\operatorname{Ad}(U_\gamma(W;-2s)).
}
\tag{19}
\]

This convergence is joint with the initial spatial Brownian field and every retained critical spatial-gauge observable. The chiral spin field at time $Ns$ converges to

\[
\boxed{
W_s(x)=W(x-2s)-W(-2s)=\tau_{-2s}W(x).
}
\tag{20}
\]

To include spatial paths, first extend (6) to compactly supported step profiles by their $L^2$ approximation with smooth profiles. The exact stationary iid one-time law supplies spatial tightness at each of the finitely many times. This identifies the joint spatial path limit from its finite-dimensional coordinates. The same argument and (8) apply to the bounded spatial holonomy at the evolved configuration, giving

\[
\boxed{
U_\gamma(W_s;x)
=U_\gamma(W;x-2s)U_\gamma(W;-2s)^\dagger,
\qquad
\mathscr D_\gamma W_s
=R_\gamma(s)\,\tau_{-2s}W^\gamma.
}
\tag{21}
\]

Equations (19)–(21) use one initial two-sided $W$. In particular $R_\gamma(s)$ is a functional of the spin noise between the original and translated anchors. The result supplies no independence between the temporal frame and the limiting spin field.

For each fixed $\gamma$, the limiting process $s\mapsto R_\gamma(s)$ has the finite-dimensional law of two-sided Brownian motion on $\mathrm{SO}(3)$, with independent positive and negative halves. Its marginal character coefficient, for the integer-spin representation $j=0,1,2,\ldots$, is

\[
\boxed{
\frac{\mathbb E\chi_j(R_\gamma(s))}{2j+1}
=e^{-4\gamma^2j(j+1)|s|},
\qquad
\mathbb E R_\gamma(s)=e^{-8\gamma^2|s|}I_3.
}
\tag{22}
\]

Indeed the spatial equation (3) has coefficient $e^{-2\gamma^2j(j+1)|x|}$, and the translated anchor has $|x|=2|s|$. Different labels retain their common Brownian driver; their frame processes are not independently sampled Brownian motions.

The quadratic source also inherits a concrete chiral limit. With $a=-2s$, $f_a(y)=f(y-a)$ and the area convention of the Ward note,

\[
\mathcal A(\tau_aW;f)
=\mathcal A(W;f_a)+2W(a)\times W(f_a),
\qquad
\mathcal A(W;f)=-2\int f(x)W(x)\times dW(x).
\tag{23}
\]

This follows from exact lattice reanchoring of the quadratic source: the oriented prefix at the shifted configuration is the original prefix minus the prefix at the shifted anchor. Passing that polynomial identity to the joint Brownian-area limit gives (23), with the same oriented integral convention throughout. Equation (8) proves the corresponding finite-dimensional chiral transport for the actual quadratic lattice source. The anchor term cannot be omitted by translating the scalar profile alone.

The temporal frame theorem uses the Euler translation of complete critical observables and the exact covariant identity. The point-current Abel estimates in [the rapid-return theorem](actual-pulse-return-bound.md) remain compatible with it, but are not needed to replace an ordered exponential by an ordinary current integral. No such replacement occurs here. Control of a temporal path topology, the signed spinor lift, and the corresponding critical Ishimori frame remain separate questions.
