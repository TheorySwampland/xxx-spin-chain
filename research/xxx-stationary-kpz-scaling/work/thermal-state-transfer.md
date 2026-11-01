# A controlled thermal regulator for the microscopic spin profile

Date: 2026-11-01. Status: analytic state-comparison theorem, not independently reviewed. No numerical computation was performed.

The infinite-temperature XXX two-point function can be approached through nonzero inverse temperatures without setting the thermal transfer matrix directly at its singular endpoint. A sufficient regulator window is

\[
\boxed{\beta(t)^2t\longrightarrow0.}
\tag{1}
\]

In that window the Gibbs and tracial correlations agree against every Schwartz test on the spatial scale $t^{2/3}$. The result concerns the fixed XXX Hamiltonian, with temperature only in the stationary state. It does not derive a finite-temperature profile or justify a termwise thermal form-factor limit. It specifies a window in which a uniformly controlled finite-temperature calculation would transfer to the question in the input.

The proof uses an elementary local Gibbs-density estimate, tracial packet moments and real-time locality. A standard high-temperature clustering theorem is used only for existence of the thermal limit and a momentum bound needed to pass from packet tests to all Schwartz tests.

## Microscopic state and conclusion

Use $h_{x,x+1}=S_x\cdot S_{x+1}$, $S=\sigma/2$, and the dynamics $\alpha_t$ from the input. Let $\omega_\beta$ be the thermodynamic limit of the zero-field periodic Gibbs state proportional to $e^{-\beta H_L}$, and put

\[
C_\beta(x,t)=\omega_\beta\!\left(\alpha_t(S_x^z)S_0^z\right),
\qquad C_0(x,t)=C(x,t).
\tag{2}
\]

There is an absolute $\beta_0>0$ such that the Gibbs limit and the estimates below hold for $|\beta|\leq\beta_0$. Its spin mean is zero by rotation invariance, so (2) is already connected. At nonzero temperature this unsymmetrized time correlation need not be real; no tracial time-even identity is assumed for it.

For every complex Schwartz function $\varphi$, every fixed $b>0$, and every real regulator satisfying (1),

\[
\boxed{
4\sum_x\big[C_{\beta(t)}(x,t)-C_0(x,t)\big]
\varphi\!\left(\frac{x}{bt^{2/3}}\right)
\longrightarrow0.
}
\tag{3}
\]

The thermodynamic limit in each state is taken first. Neither a microscopic second-moment limit nor pointwise spatial convergence is used.

## Uniform local Gibbs-density bound

Let $\Lambda$ be an interval of $n$ sites inside a larger finite ring, with at least two sites in its complement. Denote normalized traces by $\tau$. Split the ring Hamiltonian as

\[
H=H_\Lambda+H_{\Lambda^c}+V=:H_0+V,
\tag{4}
\]

where $V$ consists of the two crossing bonds. Each bond has norm $J=3/4$. Let $D_{\beta,\Lambda}$ be the reduced Gibbs density with respect to normalized trace on $\Lambda$, and let

\[
D_{\beta,\Lambda}^{\rm op}
=\frac{e^{-\beta H_\Lambda}}{\tau_\Lambda(e^{-\beta H_\Lambda})}
\tag{5}
\]

be the normalized open-interval Gibbs density. Both have normalized trace one.

The boundary perturbation has a uniform imaginary-time bound. For a single crossing bond $v$, every nonzero word in $\operatorname{ad}_{H_0}^r(v)$ has connected support of at most $r+2$ sites. At the next commutator at most $r+3$ bonds can meet that support. Expanding the nested commutator and using $\|[A,B]\|\leq2\|A\|\|B\|$ therefore gives

\[
\|\operatorname{ad}_{H_0}^r(v)\|
\leq J(2J)^r\frac{(r+2)!}{2}.
\]

Consequently, for $2J|u|<1$,

\[
\|e^{-uH_0}v e^{uH_0}\|
\leq\frac{J}{(1-2J|u|)^3}.
\tag{6}
\]

This is uniform in the interval and ring lengths. Summing the two bonds bounds the imaginary-time transform of $V$ by $12$ when $|u|\leq1/3$. Define

\[
E(u)=e^{-uH}e^{uH_0}.
\]

It obeys $E'(u)=-E(u)e^{-uH_0}Ve^{uH_0}$. The same differential equation for its inverse gives

\[
\|E(u)\|,\ \|E(u)^{-1}\|\leq e^{12|u|}.
\tag{7}
\]

For $|\beta|\leq1/8$, take $u=\beta/2$. The exact congruence identity

\[
e^{-\beta H}
=e^{-\beta H_0/2}E(\beta/2)^\dagger E(\beta/2)e^{-\beta H_0/2}
\tag{8}
\]

and (7) imply two-sided positive-operator bounds with factors $e^{\pm12|\beta|}$. Apply the ordinary trace to obtain the same bounds for the partition functions, normalize, and then take the partial trace. This proves

\[
\boxed{
e^{-24|\beta|}D_{\beta,\Lambda}^{\rm op}
\leq D_{\beta,\Lambda}
\leq e^{24|\beta|}D_{\beta,\Lambda}^{\rm op}.
}
\tag{9}
\]

The argument uses a congruence and an actual imaginary-time expansional. It does not assume that the exponential function is operator monotone.

## A dimension-free boundary cost and an extensive quadratic cost

Split the open Hamiltonian into its even and odd bond sums. Within either family the bonds are disjoint, and their tracial moment-generating functions factor. A single bond has centered spectrum in $[-3/4,1/4]$. Its tilted scalar variance is at most $1/4$, so twice integrating the second derivative of its log moment-generating function gives

\[
\tau(e^{u h})\leq e^{u^2/8}.
\]

Golden–Thompson followed by tracial Cauchy–Schwarz therefore gives, for real $u$,

\[
1\leq\tau_\Lambda(e^{uH_\Lambda})
\leq\left[\tau(e^{2uH_{\rm even}})
\tau(e^{2uH_{\rm odd}})\right]^{1/2}
\leq e^{(n-1)u^2/4}.
\tag{10}
\]

The lower bound is scalar Jensen applied to the spectral distribution of $H_\Lambda$, whose tracial mean is zero. In particular,

\[
\|D_{\beta,\Lambda}^{\rm op}\|_2^2
=\frac{\tau(e^{-2\beta H_\Lambda})}
{\tau(e^{-\beta H_\Lambda})^2}
\leq e^{(n-1)\beta^2},
\]

\[
\|D_{\beta,\Lambda}^{\rm op}-I\|_2^2
\leq e^{(n-1)\beta^2}-1.
\tag{11}
\]

For completeness, (9) also controls the boundary error in the same norm. Write

\[
D_{\beta,\Lambda}
=(D_{\beta,\Lambda}^{\rm op})^{1/2}(I+K)
(D_{\beta,\Lambda}^{\rm op})^{1/2}.
\]

Equation (9) gives $\|K\|\leq e^{24|\beta|}-1$. Schatten Hölder with exponents $4,\infty,4$ now yields

\[
\|D_{\beta,\Lambda}-D_{\beta,\Lambda}^{\rm op}\|_2
\leq(e^{24|\beta|}-1)\|D_{\beta,\Lambda}^{\rm op}\|_2.
\]

Thus the reduced density of the full Gibbs state satisfies the uniform bound

\[
\boxed{
\|D_{\beta,\Lambda}-I\|_2
\leq q(\beta,n)
:=\sqrt{e^{(n-1)\beta^2}-1}
+(e^{24|\beta|}-1)e^{(n-1)\beta^2/2}.
}
\tag{12}
\]

For $n\beta^2\leq1$ this is at most $C|\beta|(1+\sqrt n)$. All constants are independent of the containing ring. For any $O$ supported in $\Lambda$,

\[
\boxed{
|\omega_\beta(O)-\tau(O)|
\leq q(\beta,n)\|O\|_{2,\tau}.
}
\tag{13}
\]

The finite-volume inequality passes to every thermodynamic Gibbs limit. This establishes the local comparison without an extensive operator-norm penalty.

## Thermal limit and a uniform momentum bound

For the remaining topology step, use [Kliesch–Gogolin–Kastoryano–Riera–Eisert, Theorem 2 and Corollary 2](https://arxiv.org/pdf/1309.0816). Their high-temperature correlation and boundary-stability estimates apply uniformly to this bounded nearest-neighbor chain. Its bond-animal growth constant may be bounded by $2$, and $J=3/4$, so one admissible choice is

\[
\beta_* =\frac23\log\frac{1+\sqrt3}{2},
\qquad
\beta_0=\min\{1/8,\beta_*/2\}.
\]

Boundary stability gives the local Gibbs limit; the ordinary covariance case gives constants $C,c>0$, uniform for $|\beta|\leq\beta_0$, such that

\[
|\omega_\beta(\sigma_x^z\sigma_0^z)|\leq Ce^{-c|x|}.
\tag{14}
\]

At bounded separations enlarge $C$. Rotation invariance removes the disconnected term. This is the only external thermal estimate needed beyond the elementary density argument above.

The static one-spin covariance matrix consequently has operator norm bounded by one absolute constant $K$. Stationarity makes the time evolution unitary in the Gibbs GNS space. Compressing that unitary between the one-spin embeddings proves

\[
\boxed{
|F_\beta(k,t)|\leq K,
\qquad
F_\beta(k,t)=4\sum_x C_\beta(x,t)e^{-ikx},
}
\tag{15}
\]

uniformly in time and small $\beta$. The Fourier statement first holds almost everywhere. Real-time locality and (14) give summable spatial tails at each fixed time, hence a continuous version in momentum. In particular,

\[
\left|4\sum_x C_\beta(x,t)\varphi(x/\ell)\right|
\leq\frac K{2\pi}\|\widehat\varphi\|_1
\tag{16}
\]

for every Schwartz test and $\ell>0$, by Fourier inversion and periodization. No positivity of $C_\beta(x,t)$ is required.

## Packet comparison on the growing time scale

Let $\ell=bt^{2/3}$ and

\[
X_\ell(f)=\ell^{-1/2}\sum_x f(x/\ell)\sigma_x^z.
\tag{17}
\]

For every fixed Schwartz $f$, independent commuting site spins under $\tau$ give a fourth-moment bound $\sup_{\ell\geq1}\|X_\ell(f)\|_{4,\tau}<\infty$. The same bound holds after tracial time evolution. For compactly supported profiles, localize the evolved packet to an interval $\Lambda_t$ containing both packet supports and their Lieb–Robinson cone, with an additional $O(\log t)$ buffer. Its length is $n_t=O(t)$.

Let $E_{\Lambda_t}$ be the trace-preserving conditional expectation onto this interval. The local product

\[
O_t=\big[E_{\Lambda_t}\alpha_t(X_\ell(g))\big]X_\ell(f)^*
\]

has uniformly bounded tracial $L^2$ norm: use Schatten Hölder, the fourth-moment bound, time isometry, and conditional-expectation contraction in $L^4$. The locality error in replacing the true product by $O_t$ tends to zero in operator norm after choosing the logarithmic buffer large enough. Equation (13) therefore gives

\[
\boxed{
\left|
\omega_{\beta(t)}\!\left(\alpha_t(X_\ell(g))X_\ell(f)^*\right)
-\tau\!\left(\alpha_t(X_\ell(g))X_\ell(f)^*\right)
\right|
\leq C_{f,g}q(\beta(t),Ct)+o(1).
}
\tag{18}
\]

For noncompact Schwartz profiles, truncate the physical sums at $|x|\leq t^{5/6}$. Their discarded operator norms decay faster than any fixed inverse power of $t$, by Schwartz decay, while the enlarged light-cone interval still has length $O(t)$. The tracial fourth-moment bound of the retained packets remains uniform. Thus the same conclusion holds for all Schwartz packets. Under (1), the right side of (18) tends to zero.

For convolution tests $\varphi(u)=\int\overline{f(v)}g(v+u)\,dv$, translation invariance expresses the packet covariance as the corresponding correlation test with the discrete convolution kernel. Poisson summation gives a rapidly decaying error in $\ell$, uniformly in time and small $\beta$; the elementary bound $|4C_\beta(x,t)|\leq1$ suffices to sum it. Therefore (18) proves (3) for these tests. Compactly supported smooth momentum tests factor into two Schwartz packet transforms. Approximation in Fourier $L^1$, together with (16), then proves (3) for every Schwartz test.

## Averaged resolvent and the thermal transfer route

Let $R_\beta(k,z)=\int_0^\infty e^{-zt}F_\beta(k,t)\,dt$. In the notation $k=\varepsilon p$, $z_{\rm micro}=\varepsilon^{3/2}z$, the sufficient regulator window is

\[
\boxed{\beta_\varepsilon=o(\varepsilon^{3/4}).}
\tag{19}
\]

For every Schwartz $\psi$ and $z>0$,

\[
\boxed{
\int\psi(p)\varepsilon^{3/2}
\big[R_{\beta_\varepsilon}(\varepsilon p,\varepsilon^{3/2}z)
-R_0(\varepsilon p,\varepsilon^{3/2}z)\big]\,dp
\longrightarrow0.
}
\tag{20}
\]

To prove it, put $t=\varepsilon^{-3/2}T$, apply the packet or spatial-test result at every fixed $T>0$, and use (15) for dominated convergence in the Laplace integral. The same estimates handle complex tests and complex thermal correlations.

The [thermal form-factor construction, equations (28), (31) and (33)](https://arxiv.org/html/1708.04062v3) keeps the time inhomogeneities and the local source regulator before taking the Trotter limit. The [existing endpoint note](thermal-transfer-endpoint.md) explains why substituting the static rank-one endpoint into those factors is invalid. Equations (19)–(20) permit a different order: establish the source-weighted thermal asymptotic uniformly on a nonzero-temperature path satisfying (19), then remove the thermal state with the theorem above.

Such a uniform thermal asymptotic has not been obtained. Fixed positive-temperature results do not automatically remain valid on this shrinking window, and the explicitly evaluated massive zero-temperature form-factor series concern a different regime. The result here is a controlled regulator transfer for the actual microscopic covariance, not a resolution of the stationary KPZ conjecture or of the singular source resummation.
