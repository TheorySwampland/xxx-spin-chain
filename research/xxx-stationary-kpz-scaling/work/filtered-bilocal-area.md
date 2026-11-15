# A filtered bilocal area in the physical generator domain

Date: 2026-11-01. Status: physical graph-domain theorem, quantitative force bound, and positive area-response consequence, not independently reviewed. No numerical computation was performed.

Chiral filtering puts a translation-covariant bilocal area source in the Hilbert-space domain of the actual Ishimori generator. The filter preserves its explicit nonzero static variance. The new absolute-current moment bound, combined with exact three-site orthogonality of the cutoff residual, gives

\[
\boxed{\sup_{0<\eta\leq1}\|A Q_\eta^B\mathcal Y_N(f)\|_2
\leq C_{f,\psi}N^{-1}\sqrt{\log(e+N)}.}
\tag{1}
\]

This is a finite-$N$ graph-norm estimate with the singular residual included. A separate estimate below also records how signed-current decay enters a varying packet coefficient. Neither bound puts the force on the cubic $N^{-3/2}$ scale, preserves its unfiltered weak derivative contact by assertion, or gives a closed spin equation. Qualitative Euler freezing of the area follows already from the corresponding spin theorem; the distinct gain here is the graph domain and its quantitative force norm.

The 2026-11-15 [contact-preservation theorem](filtered-area-contact.md) subsequently proves that weak cubic derivative contact for $\eta=N^{-\epsilon}$, $0<\epsilon<1/2$, using a quantitative chiral source modulus. The force estimate (1) is unchanged.

## Translation-covariant source and exact weak contact

Use unit clocks and $\langle F,G\rangle=\mathbb E[F\cdot G]/3$. Let $f\in C_c^\infty(\mathbb R)$ be real and let $\psi\in C_c^\infty(\mathbb R)$ be real and even, with $\psi(0)=1$. For $i<j$, put

\[
K^f_{ij}=\frac{f(i/N)+f(j/N)}2\psi\!\left(\frac{j-i}{N}\right),
\qquad K^f_{ji}=-K^f_{ij},\qquad K^f_{ii}=0,
\]

\[
\boxed{\mathcal Y_N(f)=-\frac6N\sum_{i<j}K^f_{ij}n_i\times n_j.}
\tag{2}
\]

There is no fixed spatial anchor in this kernel. Translating the spins translates $f$, and the chiral filter commutes with that translation. The [area-contact calculation](area-spin-contact.md) gives the exact identity

\[
\boxed{
N^{3/2}\langle\mathcal Y_N(f),AZ_N(g)\rangle
=2\sqrt3\,\psi(1/N)\frac1N\sum_jf(j/N)D_Ng(j/N),}
\tag{3}
\]

where $Z_N(g)=\sqrt{3/N}\sum_jg(j/N)n_j$ and $D_Ng(x)=N[g(x+N^{-1})-g(x-N^{-1})]/2$. Thus the weak contact tends to $2\sqrt3\int f g'$. This pairing is justified in dual $L^p$ spaces; it does not require $\mathcal Y_N$ or $Z_N$ to belong to the $L^2$ domain of $A$.

For the left bond write $G_k=(n_{k-1}\times n_k)/(1+n_{k-1}\cdot n_k)$. The exact Yangian identity gives

\[
A\mathcal Y_N=S_N+R_N,
\qquad
S_N=2\sqrt3\,\psi(1/N)N^{-3/2}Z_N(D_Nf),
\]

\[
R_N=-\frac6N\sum_kG_k\times W_{N,k},
\qquad
W_{N,k}=\sum_{l\notin\{k-1,k\}}
(K^f_{k-1,l}-K^f_{k,l})n_l.
\tag{4}
\]

All sums are finite for each $N$. This is initially an $L^p$ identity for $p<2$. The remainder in (4) is retained. The [bilocal primitive obstruction](invariant-spin-projection.md) excludes eliminating it by spatial weighting alone, and the new time filter lies outside that obstruction's hypothesis.

## Static norm and preservation by the chiral filter

Distinct unordered cross-spin pairs are orthogonal. Since $\mathbb E|n_i\times n_j|^2=2/3$, one has exactly

\[
\|\mathcal Y_N(f)\|_2^2
=\frac8{N^2}\sum_{i<j}(K^f_{ij})^2
\longrightarrow
v_{f,\psi}:=\iint(f(x)+f(y))^2\psi(y-x)^2\,dx\,dy.
\tag{5}
\]

For nonzero $f$, this limit is strictly positive because $\psi$ is nonzero near zero. The joint static limit with the spin packets is the second Wiener-chaos functional

\[
\mathcal Y(f)
=-\int_{x<y}(f(x)+f(y))\psi(y-x)\,dW(x)\times dW(y).
\tag{6}
\]

One can prove this directly by approximating the deterministic two-variable kernel in $L^2$ by rectangular step kernels; the pair orthogonality controls the approximation error. Equation (5) supplies convergence of the norm.

The critical-observable transfer theorem in [the chiral Brownian-frame construction](chiral-brownian-frame.md) therefore extends the proved spin Euler translation to this actual bilocal source:

\[
\sup_{|s|\leq S}
\|G_B(Ns)\mathcal Y_N(f)
-T^{\lfloor-2Ns\rfloor}\mathcal Y_N(f)\|_2\longrightarrow0.
\tag{7}
\]

The translation on the right changes only the profile, up to its lattice rounding. Its difference from the original source has norm at most $C_f(|s|+N^{-1})$. Integrating (7) against the Abel weight, first on $0\leq s\leq1$ and then bounding the tail by contraction, proves

\[
\boxed{\|Q_{\eta_N}^B\mathcal Y_N(f)-\mathcal Y_N(f)\|_2
\longrightarrow0\qquad\text{if }N\eta_N\longrightarrow\infty.}
\tag{8}
\]

In particular (8) holds for $\eta_N=N^{-1/2}$. It uses the actual same-noise Euler approximation, not independent time samples.

## A weighted-time multiplication estimate

The [power-current theorem](power-current-decay.md) supplies fixed constants $\nu>0$ and $\gamma_0>0$ such that, with $G=|G_k|$,

\[
\sup_{0<\eta\leq1}\|Q_\eta^BG\|_{2+\nu}<\infty,
\qquad
\|Q_\eta^BG_k\|_2\leq C\eta^{\gamma_0}.
\tag{9}
\]

For example choose $\nu=\theta$, where $\theta$ is the absolute-current tail exponent in that theorem, and take its explicit $\gamma_0=3\theta/[52(1+4\theta)]$.

Let $r=4+4/\nu$ and let $H_t$ be any measurable random vector. It need not be independent of the current or adapted to a filtration. Positivity gives the following estimate for any bilinear product bounded by the product of the two vector norms:

\[
\boxed{
\left\|\eta\int_0^\infty e^{-\eta t}
(G_B(t)G_k)\times H_t\,dt\right\|_2
\leq C_r\left[
\eta\int_0^\infty e^{-\eta t}\|H_t\|_{3r}^r\,dt
\right]^{1/r}.}
\tag{10}
\]

To prove it, abbreviate $w(t)=\eta e^{-\eta t}$ and $Z=\int w(t)G_B(t)G\,dt$. Pointwise weighted Hölder gives

\[
\int wG_t|H_t|
\leq Z^{1-1/r}\left(\int wG_t|H_t|^r\right)^{1/r}.
\]

Apply probability-space Hölder with exponents $r/(r-2)$ and $r/2$. The required moment of $Z$ is $2(r-1)/(r-2)<2+\nu$, controlled by (9). Finally $G\in L^{3/2}$ and stationarity give $\mathbb E[G_t|H_t|^r]\leq\|G\|_{3/2}\|H_t\|_{3r}^r$. This proves (10). The absolute high-current tail estimate also justifies removing current cutoffs in this calculation.

In particular, if $H$ is a linear spin packet with subgaussian width $\sigma$, then stationarity and (10) imply

\[
\|Q_\eta^B(G_k\times H)\|_2\leq C\sigma.
\tag{11}
\]

The time dependence of the coefficient has not been replaced by a constant in (10) or (11).

## Slow packet multiplication and a positive power

Set $H_{N,k}=\sqrt N\,W_{N,k}$. The smooth compact kernel in (2), with the two excluded entries set to zero, gives uniformly in $k$

\[
\|H_{N,k}\|_q\leq C_q,\qquad
\sum_l|h_{N,k,l+1}-h_{N,k,l}|\leq C N^{-1/2},
\tag{12}
\]

where $H_{N,k}=\sum_lh_{N,k,l}n_l$. Only $O(N)$ values of $k$ occur. The first estimate is the iid subgaussian packet bound. For the second, off-diagonal kernel differences are $O(N^{-1})$, their smooth variation has another factor $N^{-1}$, and the finite jumps across the excluded sites have size $O(N^{-1/2})$ after multiplication by $\sqrt N$.

The chiral integrated-current bound and summation by parts give

\[
\|G_B(t)H_{N,k}-H_{N,k}\|_2
\leq C\min\left\{1,
N^{-1/2}(1+t)^{1/2}\log(e+t)^{1/4}\right\},
\qquad t\geq0.
\tag{13}
\]

Indeed the spin continuity equation expresses this increment through the coefficient differences in (12) multiplied by the actual integrals of the chiral current $a_j$. Their norm is at most $C\sqrt t\log(e+t)^{1/4}$ for $t\geq1$, with a bounded compact-time norm, by [the current primitive theorem](commuting-flow-current-gauge.md). Both the initial and evolved packet have uniformly bounded moments of every fixed order.

Write

\[
Q_\eta^B(G_k\times H_{N,k})
=(Q_\eta^BG_k)\times H_{N,k}
+\eta\int_0^\infty e^{-\eta t}
(G_B(t)G_k)\times[G_B(t)H_{N,k}-H_{N,k}]\,dt.
\tag{14}
\]

Interpolate the two current bounds in (9) to $L^{2+\nu/2}$, and then multiply by the high-moment packet. This bounds the first term in (14) by $C\eta^{\beta_*}$, where

\[
\beta_*:=\frac{2\gamma_0}{4+\nu}>0.
\]

For the second, interpolate the increment in (13) between $L^2$ and $L^{6r}$. Its $L^{3r}$ norm is at most the $1/(3r-1)$ power of the right side of (13), up to a fixed constant. Insert this in (10) and integrate the exponential time weight. With

\[
\chi_*:=\frac1{2(3r-1)}>0,
\]

the result is

\[
\boxed{
\|Q_\eta^B(G_k\times H_{N,k})\|_2
\leq C\left[
\eta^{\beta_*}+(N\eta)^{-\chi_*}
\log(e/\eta)^{\chi_*/2}\right],
\qquad0<\eta\leq1.}
\tag{15}
\]

This estimate uses the actual varying spin coefficient in the time integral. The decay of the signed point current alone would not bound the second term in (14).

## Three-site orthogonality and the absolute tail

The spatial sum admits a sharper estimate than a triangle inequality over $k$. Let $R_{N,\leq R}$ be the remainder in (4) with $G_k$ replaced by $G_k\mathbf1_{\{|G_k|\leq R\}}$. Each term

\[
(G_k\mathbf1_{\{|G_k|\leq R\}})\times n_l,
\qquad l\notin\{k-1,k\},
\]

has zero conditional mean on averaging any one of its three spins. The bond-current cutoff depends only on the bond dot product, so its conditional vector mean vanishes at either endpoint. Terms on different unordered triples are therefore orthogonal. A fixed triple contains at most two adjacent bonds and hence receives at most two terms. Also $\mathbb E[|G_k|^2\mathbf1_{\{|G_k|\leq R\}}]\leq C\log(e+R)$. Consequently

\[
\boxed{\|R_{N,\leq R}\|_2^2
\leq\frac{C\log(e+R)}{N^2}
\sum_{k,l\notin\{k-1,k\}}|K^f_{k-1,l}-K^f_{k,l}|^2
\leq\frac{C\log(e+R)}{N^2}.}
\tag{15a}
\]

The last sum is bounded: there are $O(N^2)$ entries, each of size $O(N^{-1})$ before squaring. This is a static cutoff estimate only; no modified dynamics is used.

For the high-current remainder, let $\theta>0$ be the absolute tail exponent from the power-current theorem. Interpolating its bound $\|Q_\eta^B(G\mathbf1_{G>R})\|_2\leq CR^{-\theta}$ with the uniform $L^{2+\nu}$ bound gives

\[
\left\|Q_\eta^B(G\mathbf1_{G>R})\right\|_{2(r-1)/(r-2)}
\leq C R^{-2\theta/(4+\nu)}.
\]

Here $2(r-1)/(r-2)\leq2+\nu/2$ by the chosen $r$. Apply the weighted-time proof of (10) to this high source, using its bounded $L^{3/2}$ norm and the packet moments in (12). With

\[
\zeta:=\frac{2\theta}{4+\nu}\frac{r-1}{r}>0,
\]

it gives $\|Q_\eta^B[(G_k\mathbf1_{|G_k|>R})\times H_{N,k}]\|_2\leq CR^{-\zeta}$. Summing the $O(N)$ rows yields

\[
\boxed{\sup_{0<\eta\leq1}
\|Q_\eta^BR_{N,>R}\|_2
\leq C N^{-1/2}R^{-\zeta}.}
\tag{15b}
\]

Contraction on the cutoff part and (15a)–(15b) therefore prove

\[
\|Q_\eta^BR_N\|_2
\leq C\left[N^{-1}\sqrt{\log(e+R)}
+N^{-1/2}R^{-\zeta}\right].
\tag{15c}
\]

Choose $R=N^{1/(2\zeta)}$. The resulting bound is $CN^{-1}\sqrt{\log(e+N)}$, uniformly in $\eta\leq1$. The cutoff has disappeared from the observable on the left.

## The graph domain and positive response

For every finite $N$ and $0<\eta\leq1$, (4) and (11) show $Q_\eta^BA\mathcal Y_N\in L^2$. Commutation of the selected groups gives, initially in $L^p$,

\[
(G_A(t)-I)Q_\eta^B\mathcal Y_N
=\int_0^tG_A(s)Q_\eta^BA\mathcal Y_N\,ds.
\]

The right side is now a Bochner $L^2$ integral. Strong continuity identifies its derivative in $L^2$. Hence

\[
\boxed{F_{N,\eta}:=Q_\eta^B\mathcal Y_N
\in D_{L^2}(A)\cap D_{L^2}(B),
\qquad AF_{N,\eta}=Q_\eta^B(S_N+R_N).}
\tag{16}
\]

The $B$-domain assertion is the usual resolvent identity. No instantaneous current has been placed in $L^2$.

There are $O(N)$ residual rows in (4), each multiplied by $N^{-3/2}$ after using $H_{N,k}$. The linear term has norm $O(N^{-3/2})$. Equation (15) therefore gives the positive graph-norm bound

\[
\boxed{
\|AF_{N,\eta}\|_2
\leq C\left\{
N^{-3/2}+N^{-1/2}
\left[\eta^{\beta_*}+(N\eta)^{-\chi_*}
\log(e/\eta)^{\chi_*/2}\right]\right\}.}
\tag{17}
\]

Take $\eta=N^{-1/2}$ and fix

\[
\boxed{\varepsilon_*:=\tfrac14\min(\beta_*,\chi_*)>0.}
\tag{18}
\]

The strict power margin absorbs the logarithm in (17), giving the separate bound $\|AF_{N,N^{-1/2}}\|_2\leq CN^{-1/2-\varepsilon_*}$. The spatial estimate (15c) is stronger: together with the $O(N^{-3/2})$ linear term, it proves (1) uniformly over all $\eta\leq1$. Meanwhile (5) and (8) show $\|F_{N,N^{-1/2}}\|_2^2\to v_{f,\psi}>0$.

Let $\mu_N$ be the actual positive $A$-spectral measure of this filtered source. Then

\[
\int\omega^2\,d\mu_N(\omega)
=\|AF_{N,N^{-1/2}}\|_2^2\leq C\frac{\log(e+N)}{N^2}.
\tag{19}
\]

In particular, at $z_N=\log(e+N)/N$, positive spectral calculus gives

\[
\boxed{
z_N\operatorname{Re}\langle F_{N,N^{-1/2}},
(z_N-A)^{-1}F_{N,N^{-1/2}}\rangle
\longrightarrow v_{f,\psi}.}
\tag{20}
\]

Indeed the difference from the source norm is at most $z_N^{-2}\int\omega^2d\mu_N\leq C/\log(e+N)$. This is a positive finite-$N$ response bound for the specified graph-domain trial.

This near-Euler response is not a claim of progress to the cubic time scale. In fact the newer [Ishimori Euler-freezing theorem](ishimori-euler-freeze.md) gives a stronger qualitative conclusion at $z=\alpha/N$ for every fixed $\alpha>0$: approximate (6) by finitely many quadratic spin-packet cylinders, apply spin freezing, and remove the approximation using the stationary $L^2$ error. This proves $\sup_{|t|\leq T}\|(G_A(Nt)-I)\mathcal Y_N\|_2\to0$. Commutation and contraction pass it to $F_{N,N^{-1/2}}$, and the Abel integral gives the limiting mass $v_{f,\psi}$ at $\alpha/N$. That qualitative inference does not supply the second-frequency-moment bound (19) or the physical graph-domain statement (16).

The bilocal source is even under simultaneous spin inversion, and $B$ commutes with that inversion. Its filtered version therefore remains orthogonal to every physical linear spin packet. Its unfiltered weak derivative contact (3) is nonzero, but (8) alone does not justify passing that derivative contact through the filter. The force bound (1) is still much larger than $N^{-3/2}$. Thus neither a positive physical-spin KPZ bound nor a closed area–spin evolution follows from (3) and (20). The retained progress is an anchor-free source with an exact cubic weak contact, a proved physical graph domain after actual chiral filtering, and the quantitative positive spectral estimate (19) with its singular residual included.
