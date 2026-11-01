# The spatial Gram of an ordered frame corrector

Date: 2026-11-01. Status: exact static covariance and uniform packet estimate, not independently reviewed. No numerical computation was performed.

The ordered matrix corrector in [the frame-mixing construction](frame-corrector-mixing.md) has an explicit covariance between every pair of spatial anchors. In the regime where it is close to the identity, its translation-summed squared norm is of order $m^2/\lambda^2$, whereas its pointwise variance is only of order $m/\lambda^2$. Summing independent-cut estimates would miss that coherence.

For normalized physical spin packets, a different argument removes the apparent $\sqrt N$ supremum-norm loss in frame replacement: their fixed finite moments are uniform in the packet length. This yields a uniform packet localization estimate and a positive angle-averaged derivative bound with an explicit $N^{-1}\sqrt{\log N}$ factor. It does not control the physical singular-current remainder in $L^2$ or prove the cubic-time profile.

## Exact overlap formula

Let $c=1+\lambda^2$, $|\lambda|\geq1$, and write

\[
a=\frac{|\lambda|}{\sqrt c},
\qquad
C_j=\frac{|\lambda|I-i\operatorname{sgn}(\lambda)n_j\cdot\sigma}{\sqrt c},
\qquad \mathbb EC_j=aI.
\tag{1}
\]

For the interval $I_{j,r}=\{j,\ldots,j+r-1\}$, use the ordered product

\[
U_{j,r}=C_{j+r-1}\cdots C_j,
\qquad
F_{m,j}=\frac1m\sum_{r=1}^mU_{j,r}^\dagger.
\tag{2}
\]

The centered matrix is

\[
\mathring F_{m,j}=F_{m,j}-b_mI,
\qquad b_m=\frac1m\sum_{r=1}^m a^r.
\]

If two intervals of lengths $r,s$ overlap in $\ell$ sites, their exact Frobenius covariance is

\[
\boxed{
\mathbb E\operatorname{tr}\left[
(U_{j,r}^\dagger-a^rI)^\dagger
(U_{k,s}^\dagger-a^sI)\right]
=2\left(a^{r+s-2\ell}-a^{r+s}\right).
}
\tag{3}
\]

To prove this, condition on the common interval. Every factor outside it is independent, and each ordered exterior product has scalar mean $a^{\text{length}}I$. After these exterior averages, the common unitary product and its adjoint cancel inside the trace. This gives $2a^{r+s-2\ell}$ before centering, regardless of which interval contains the other. Disjoint intervals have $\ell=0$ and zero centered covariance. No factors were commuted past one another.

Consequently, with $\ell_{r,s}(k)=|I_{0,r}\cap I_{k,s}|$,

\[
\boxed{
K_m(k):=\mathbb E\operatorname{tr}
\left[\mathring F_{m,0}^\dagger\mathring F_{m,k}\right]
=\frac2{m^2}\sum_{r,s=1}^m
\left(a^{r+s-2\ell_{r,s}(k)}-a^{r+s}\right).
}
\tag{4}
\]

This covariance is real, even, nonnegative, and vanishes for $|k|\geq m$. Its Fourier transform is nonnegative by covariance positivity. Equation (4) is the complete spatial Gram in Frobenius norm.

## Point variance and susceptibility

Define the translation-summed squared norm

\[
S_m=\sum_{k\in\mathbb Z}K_m(k).
\tag{5}
\]

It is finite at every fixed $m,\lambda$. There is also a finite closed sum without overlap notation. If $r\geq s$, put

\[
\begin{aligned}
H_{r,s}(a)
={}&(r-s+1)(a^{r-s}-a^{r+s})\\
&+2\sum_{\ell=1}^{s-1}
(a^{r+s-2\ell}-a^{r+s}),
\end{aligned}
\]

and define $H_{r,s}=H_{s,r}$ otherwise. The plateau of full overlap has $r-s+1$ positions, and each smaller positive overlap occurs twice. Thus

\[
\boxed{S_m=\frac2{m^2}\sum_{r,s=1}^mH_{r,s}(a).}
\tag{6}
\]

The relevant small-corrector regime has $m/c\to0$. Uniformly for $r,s\leq m$ and positive overlap,

\[
a^{r+s-2\ell}-a^{r+s}
=\frac\ell c\left[1+O(m/c)\right].
\tag{7}
\]

This follows from $\log a=-1/(2c)+O(c^{-2})$. The two elementary overlap identities are

\[
\ell_{r,s}(0)=\min(r,s),
\qquad
\sum_k\ell_{r,s}(k)=rs.
\]

Therefore

\[
\boxed{
K_m(0)=\frac{(m+1)(2m+1)}{3mc}
\left[1+O(m/c)\right],
}
\tag{8}
\]

\[
\boxed{
S_m=\frac{(m+1)^2}{2c}
\left[1+O(m/c)\right].
}
\tag{9}
\]

In particular, for $1\ll m\ll c$, the ratio of the susceptibility to the point variance is asymptotic to $3m/4$. The correctors at nearby anchors cannot be treated as independent. This statement concerns their actual ordered matrix products, not their linearized approximation.

## A positive momentum decomposition

Let $P_1$ denote orthogonal projection onto the span of individual spin coordinates, with matrix coefficients retained. Expanding the actual ordered product by its occupied-site set gives exactly

\[
P_1(U_{j,r}^\dagger-a^rI)
=\frac{i\operatorname{sgn}(\lambda)}{\sqrt c}
a^{r-1}\sum_{l=0}^{r-1}n_{j+l}\cdot\sigma.
\]

Hence, with

\[
h_l=\frac1m\sum_{r=l+1}^m a^{r-1},
\qquad H_m(k)=\sum_{l=0}^{m-1}h_l e^{ikl},
\]

\[
\boxed{
P_1\mathring F_{m,j}
=\frac{i\operatorname{sgn}(\lambda)}{\sqrt c}
\sum_{l=0}^{m-1}h_l n_{j+l}\cdot\sigma,
\qquad
\widehat K_m^{(1)}(k)=\frac2c|H_m(k)|^2.
}
\tag{9a}
\]

Here $\widehat K_m(k)=\sum_xe^{ikx}K_m(x)$ is the momentum covariance; it is distinct from the real-space $K_m$ in (4).

The remaining momentum covariance has a uniform positive bound. Different occupied-site sets in the product expansion are orthogonal, since some fresh centered spin occurs in only one of the two sets. The total Frobenius squared norm in grades at least two of a length-$r$ product is therefore

\[
2\left[1-a^{2r}-\frac r c a^{2r-2}\right]
\leq\frac{r(r-1)}{c^2}.
\]

The inequality is the elementary binomial bound for at least two selected sites, with selection probability $1/c$. Averaging in $r$ by the Hilbert-space triangle inequality gives

\[
\|\mathring F_{m,0}-P_1\mathring F_{m,0}\|_2^2
\leq C m^2/c^2.
\]

This residual depends on an interval of length $m$, so its covariance vanishes beyond that range and every covariance has modulus bounded by its variance. The first-spin projection commutes with translations and is orthogonal to the residual at every displacement. Consequently

\[
\boxed{
0\leq\widehat K_m(k)-\frac2c|H_m(k)|^2
\leq C\frac{m^3}{c^2}
\qquad\text{for every }k.
}
\tag{9b}
\]

The lower inequality is positivity of the residual's Fourier covariance. It remains valid where the leading symbol is small or vanishes; the residual has not been dropped there.

The coefficients $h_l$ are positive and decreasing, and their total variation is at most one. A discrete summation by parts therefore gives

\[
|H_m(k)|\leq C\min\{m,|1-e^{ik}|^{-1}\}.
\]

Thus the exact decomposition supplies the useful full upper bound

\[
\boxed{
\widehat K_m(k)
\leq\frac Cc\min\{m^2,|1-e^{ik}|^{-2}\}
+C\frac{m^3}{c^2}.
}
\tag{9c}
\]

This is a spatial momentum estimate for the actual ordered corrector. It is not a temporal decorrelation assertion.

## Consequence for an additive matrix packet

For a Schwartz profile $f$, define the centered additive matrix packet

\[
\mathcal F_{N,m}(f)=\frac1{\sqrt N}
\sum_j f(j/N)\mathring F_{m,j}.
\tag{10}
\]

Its exact squared norm is

\[
\mathbb E\|\mathcal F_{N,m}(f)\|_{\rm HS}^2
=\sum_kK_m(k)\frac1N
\sum_j\overline{f(j/N)}f((j+k)/N).
\tag{11}
\]

If $m/N\to0$, positivity and the support of $K_m$ make the ordinary packet approximation uniform in the covariance sum:

\[
\mathbb E\|\mathcal F_{N,m}(f)\|_{\rm HS}^2
=S_m\left[\|f\|_2^2+O_f(m/N+N^{-1})\right].
\tag{12}
\]

Combined with (9), this gives the sharp long-wave cost

\[
\boxed{
\mathbb E\|\mathcal F_{N,m}(f)\|_{\rm HS}^2
\sim\frac{m^2}{2(1+\lambda^2)}\|f\|_2^2,
\qquad 1\ll m\ll\min(N,1+\lambda^2).
}
\tag{13}
\]

For $m\leq c$, elementary bounds on (4) also give

\[
\mathbb E\|\mathcal F_{N,m}(f)\|_{\rm HS}^2
\leq C_f\frac{m\min(m,N)}c.
\tag{14}
\]

One bound uses the covariance sum $S_m\leq Cm^2/c$ and the sampled $\ell^2$ norm of $f$; the other uses $K_m(k)\leq K_m(0)\leq Cm/c$ and its sampled $\ell^1$ norm. The minimum gives (14).

Centering matters. An uncentered sum of $F_{m,j}-I$ has in addition the deterministic matrix $(b_m-1)N^{-1/2}\sum_jf(j/N)I$. In the small-corrector regime, $1-b_m=(m+1)/(4c)+O(m^2/c^2)$. This deterministic term should not be mistaken for a stationary susceptibility fluctuation.

## Packet multiplication avoids a supremum-norm loss

The additive matrix packet above is not the same object as multiplication of a physical spin packet by one temporal frame. For

\[
Z_N(f)=\sqrt{\frac3N}\sum_jf(j/N)n_j^z,
\]

the product iid law gives uniform finite moments:

\[
\sup_{N\geq1}\|Z_N(f)\|_q\leq C_{q,f},
\qquad q<\infty.
\tag{15}
\]

The same bounds hold after any stationary time group, spatial twist, or Abel average. They follow from the sub-Gaussian bound for a normalized sum of independent bounded centered coordinates. No independence from the temporal frame is needed below.

Let $V(T)$ be either ordered temporal frame at a fixed cut. The point-frame estimate in [the corrector note](frame-corrector-mixing.md) gives, with $p=3/2$ and $T\geq2$,

\[
\|V(T)-I\|_{3/2}\leq C\Delta_{T,\lambda},
\qquad
\Delta_{T,\lambda}=
\frac{\sqrt T\log(e+T)^{1/4}}{\sqrt{1+\lambda^2}}
+\frac{T}{1+\lambda^2}.
\]

Since a unitary matrix difference is bounded, interpolation gives $\|V-I\|_3\leq C\Delta_{T,\lambda}^{1/2}$. Hölder with (15) therefore proves

\[
\boxed{
\|[\operatorname{Ad}(V(T))-I]Z_N(f)\|_2
\leq C_f\min\{1,\Delta_{T,\lambda}^{1/2}\},
}
\tag{16}
\]

with a constant independent of $N$. Here one may use the full vector packet; the scalar-component formulation is its fixed coordinate. This avoids using the packet's operator supremum bound of order $\sqrt N$.

The anchored static twist has a different, explicit length cost. Let $\rho_\theta=(1+2\cos\theta)/3$ and put $d_j=j$ for $j\geq0$, $d_j=-j-1$ for $j<0$. Fresh-spin conditioning gives

\[
\mathbb E[n_i^z(D_\theta n)_j^z]
=\frac{\delta_{ij}}3\rho_\theta^{d_j}.
\]

Consequently

\[
\boxed{
\|Z_N(f)\circ D_\theta-Z_N(f)\|_2^2
=\frac2N\sum_j|f(j/N)|^2(1-\rho_\theta^{d_j})
\leq C_fN\theta^2.
}
\tag{17}
\]

The fixed anchor leaves sites $-1$ and $0$ unchanged, explaining the two distance conventions. The field $D_\theta n$ itself remains iid; only its cross-covariance with the original field enters (17).

## Positive angular energy for a growing spin packet

There is a useful uniform spectral input. The two packet generators satisfy

\[
\boxed{
\|AZ_N(f)\|_{3/2}+\|BZ_N(f)\|_{3/2}
\leq C_f\frac{\sqrt{\log(e+N)}}N.
}
\tag{18}
\]

To prove this, write either generator as the discrete gradient of its bond current. Split the bonds into their two independent parities and truncate the current magnitude at $\sqrt N$. The current tail is bounded by $CR^{-2}$, so its truncated variance is $O(\log(e+N))$, and the remaining $3/2$ moment is $O(N^{-1/4})$. The coefficient identities

\[
\sum_j|f(j/N)-f((j-1)/N)|^2=O_f(N^{-1}),
\quad
\sum_j|f(j/N)-f((j-1)/N)|^{3/2}=O_f(N^{-1/2})
\]

together with the packet factor $N^{-1/2}$ give (18), using the ordinary independent centered-sum inequality separately on each parity. Both current components are centered by rotation symmetry, including after a radial magnitude truncation.

Let $\mu_N$ be the actual joint spectral measure of $Z_N(f)$ for the commuting physical $A,B$ groups. Interpolation of the $L^{3/2}$ increment bound with the uniform $L^6$ norm in (15) gives

\[
\|G_A(t)Z_N-Z_N\|_2^2
\leq C_f\min\{1,(|t|D_N)^{4/3}\},
\qquad D_N=\frac{\sqrt{\log(e+N)}}N,
\]

and likewise for $B$. Integrating this inequality against $t^{-2}dt$ gives the first absolute spectral moment. Hence

\[
\boxed{
M_N:=\int\sqrt{\omega_A^2+\omega_B^2}\,d\mu_N
\leq C_f\frac{\sqrt{\log(e+N)}}N.
}
\tag{19}
\]

The radial moment is the actual physical joint moment; no spectral isotropy of that physical source is assumed.

For the source transported by the twist, the exact covariant angular identity from the frame-corrector note now implies

\[
\boxed{
\int_0^{2\pi}
\left\|\mathsf A_\lambda\,z(z-\mathsf B_\lambda)^{-1}
(Z_N\circ D_\theta)\right\|_2^2\frac{d\theta}{2\pi}
\leq C_f z\frac{\sqrt{\log(e+N)}}N,
\quad \lambda=\cot(\theta/2).
}
\tag{20}
\]

This is a positive Hilbert-space estimate for the covariant derivative of a packet source. Localizing to an angle window of width $\epsilon$ multiplies its right side by at most $C/\epsilon$.

Equations (16)–(17) also make the source replacement uniform in packet length. With the notation for the physical and covariant Abel sources in [the corrector note](frame-corrector-mixing.md),

\[
\boxed{
\sup_{|\theta|\leq\epsilon}
\|X_{z,\theta}^{(N)}-X_z^{(N)}\|_2
\leq C_f\left[
\epsilon\sqrt N+
\left(\epsilon z^{-1/2}\log(e+z^{-1})^{1/4}
+\epsilon^2/z\right)^{1/2}\right].
}
\tag{21}
\]

All constants are independent of $N,z,\epsilon$ in the indicated small-parameter regime. The estimate follows by the Abel integral, (16), (17), and the same stationary $L^6$ bounds for the averaged sources.

## Scope of the improvement

The exact Gram (4) shows that spatially summing matrix correctors carries a real coherence cost; it cannot inherit the single-cut estimate unchanged. Equations (16) and (21) address a different issue and remove the artificial $\sqrt N$ supremum-norm cost for multiplication by one common temporal frame.

These estimates permit growing-packet use of the covariant angular response with all length factors visible. They still do not prove that the physical $B$-filtered singular spin current lies in $L^2$, nor bound its positive response on the KPZ scale. In particular the connection remainder multiplying an unbounded current cannot use (15), which applies to normalized spin packets. That remaining positive-current estimate needs its own spatial or temporal cancellation.
