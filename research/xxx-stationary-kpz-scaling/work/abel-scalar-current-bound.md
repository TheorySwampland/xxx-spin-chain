# An Abel spin gauge with the slow scalar current

Date: 2026-10-29. Status: analytic two-frequency variational estimate and its optimization, not independently reviewed. No numerical calculation was performed.

The established scalar-current gauge alone implies the lower bound

\[
\boxed{
\widetilde G(z)\geq c z^{-1/11}[\log(1/z)]^{-2/11}
}
\tag{1}
\]

for sufficiently small positive $z$. An Abel filter supplies the spin-density gauge, and a spectral case split controls its current. Consequently this proof does not require the separate vector boundary-transformation gauge or its current upper bound.

The resulting two-frequency inequality does not improve the exponent $1/11$ when the existing response lower bound is fed back into it. The available scalar locality and primitive estimates already impose this power restriction. This is a limitation of the estimates used below, not a claim that the physical response has exponent $1/11$. The earlier $1/19$ restriction belonged to the weaker scalar-tail estimate; the improved tail cancellation changes that input and the resulting bound.

## Scalar input and Abel spin gauge

Use the reflection-odd scalar density from [the full scalar-current construction](scalar-current-tail.md), with the improved estimate from [the scalar-tail cancellation](scalar-tail-cancellation.md) and the notation and quantitative locality of [the power lower bound](power-current-lower-bound.md). Its exact density gauge is

\[
q_a^g=q_a+\chi_x-\chi_{x-1},
\qquad
\delta q_{a,x}^g=\kappa_{a,x-1}^g-\kappa_{a,x}^g.
\]

The density has uniformly bounded operator and translation-fiber norms. Its current and centered primitive satisfy

\[
d_a:=\sup_k\|\kappa_a^g(k)\|_k^2
\leq C a^{-1/2}[\log(2a)]^{1/4},
\]

\[
H_a:=\sup_k\|\chi(k)\|_k^2
\leq C a^5[\log(2a)]^{1/2}.
\tag{2}
\]

When $a$ is a fixed power of $z^{-1}$ up to logarithms, all scalar range-tail errors can be made polynomially small using a buffer

\[
R_a\leq C a^{5/2}[\log(2a)]^{-1/4}\log(1/z),
\tag{3}
\]

with a larger fixed constant for any prescribed tolerance. The original charge range and its contact mass are smaller at the cutoffs used below. More generally they can be included explicitly as $O(a^2[\log(1/z)]^2)$ and $O(a^2)$.

For the physical spin density $S_x=S_x^z$ and current $j_x$, introduce the exact [Abel temporal gauge](temporal-gauge-bootstrap.md):

\[
j_{\eta,x}=\eta\int_0^\infty e^{-\eta t}\alpha_t(j_x)\,dt,
\qquad b_{\eta,x}=-\eta^{-1}j_{\eta,x},
\]

\[
S_{\eta,x}=S_x+b_{\eta,x}-b_{\eta,x-1}
=\eta\int_0^\infty e^{-\eta t}\alpha_t(S_x)\,dt.
\]

Thus $\delta b_\eta=j-j_\eta$, and the gauged density has current $j_\eta$. Both its operator norm and every fiber norm are at most $1/2$. Put

\[
D_\eta=\|j_\eta\|_0^2=\eta\widetilde G(\eta).
\tag{4}
\]

The finite-momentum Abel estimate established in the linked temporal note gives, for every separation profile $g$,

\[
\int\frac{dp}{2\pi}|\widehat g(p)|^2\|j_\eta(p)\|_p^2
\leq 2D_\eta\left(\|g\|_2^2+\eta^{-2}\|\Delta g\|_2^2\right).
\tag{5}
\]

The corresponding primitive bound is (5) divided by $\eta^2$. The Abel observables have exponential Lieb–Robinson range tails of length $O(\eta^{-1})$, with polynomial amplitudes. For parameters polynomial in $z^{-1}$, a buffer

\[
R_\eta\leq C\eta^{-1}\log(1/z)
\tag{6}
\]

makes all required product, contact, and generator errors polynomially small. In particular the bounded Abel density does not introduce a factor $\eta^{-1}$ into the density norm.

## Two-frequency inequality with the sharp contact estimate

Write

\[
\mathcal B_f[V,Q]=\sum_{x,r}f_r\frac{\{V_{x+r},Q_x\}}2.
\]

Take a smooth real profile equal to one through a plateau of width a sufficiently large fixed multiple of $R_a+R_\eta$, and varying on length $h^{-1}$ outside it. It can be chosen so that

\[
\|f\|_2^2\leq C(R_a+R_\eta+h^{-1}),
\quad \|\Delta_\pm f\|_2^2\leq Ch,
\quad \|\Delta\Delta_\pm f\|_2^2\leq Ch^3.
\tag{7}
\]

The trial is the full quasilocal product $\mathcal B=\mathcal B_f[S_\eta,q_a^g]$. Its exact spatial integration by parts is

\[
\mathcal B
=\mathcal B_f[S,q_a]
+\mathcal B_{\Delta_-f}[S,\chi]
-\mathcal B_{\Delta_+f}[b_\eta,q_a^g].
\tag{8}
\]

The original anchored scalar density has the sharp product bound

\[
\|\mathcal B_f[S,q_a]\|_0^2
\leq C\left(\|f\|_2^2+a^2|f_0|^2\right),
\tag{9}
\]

proved in the linked power-lower-bound note. In particular the added Abel buffer costs its length, and there is no cubic contact-range cost.

Every gradient in (8) is outside the contact region. After controlled localization, product-trace factorization makes the two corrections orthogonal to the local current and factors their norm into their two cluster fibers. The original contact is bounded below uniformly in $a$. The range-tail errors then give

\[
|(j,\mathcal B)_0|\geq c_0>0,
\]

\[
\|\mathcal B\|_0^2
\leq C\left[
h^{-1}+R_a+R_\eta+a^2+H_a h
\frac{D_\eta}{\eta^2}\left(h+\frac{h^3}{\eta^2}\right)
\right].
\tag{10}
\]

The exact continuity equation of the full trial gives

\[
\delta\mathcal B
=\sum_{x,r}\Delta_+f_r
\left[
\frac{\{j_{\eta,x+r},q^g_{a,x}\}}2
-\frac{\{S_{\eta,x+r+1},\kappa^g_{a,x}\}}2
\right].
\]

These products are again separated on the support of the profile gradient. Equations (2), (5), and (7) imply

\[
\|\delta\mathcal B\|_0^2
\leq C\left[d_a h+D_\eta\left(h+\frac{h^3}{\eta^2}\right)\right].
\tag{11}
\]

The truncations estimate this exact full commutator; no truncated density is asserted to be conserved. All tail prefactors are polynomial in the finite parameters, so increasing the constants in (3) and (6) makes their errors smaller than the displayed terms and the fixed contact. The same range estimates put the trial in the susceptibility generator domain.

The positive-resolvent variational principle applied to (10)–(11) now proves

\[
\boxed{
\widetilde G(z)\geq
\frac{c z}{
z^2[h^{-1}+R_a+R_\eta+a^2+H_a h]
d_a h
D_\eta h(1+h^2/\eta^2)(1+z^2/\eta^2)
}.
}
\tag{12}
\]

Numerical constants in the factors have been absorbed into the overall variational constant. This is a finite-parameter inequality. It retains both the Abel buffer and the relative-momentum correction, and uses the full scalar continuity current.

## A spectral case split that needs no vector upper bound

The positive current spectral measure gives, whenever $0<z\leq\eta$,

\[
\boxed{
\widetilde G(z)\geq\frac z\eta\widetilde G(\eta)
=\frac z{\eta^2}D_\eta.
}
\tag{13}
\]

Indeed the corresponding spectral kernels obey
$z/(z^2+\omega^2)\geq(z/\eta)\eta/(\eta^2+\omega^2)$ pointwise.

First suppress logarithmic losses to state the general mechanism. Suppose a scalar gauge has $d_a\leq Ca^{-\gamma}$, $R_a\leq Ca^P$ and $H_a\leq Ca^U$, with fixed logarithmic factors allowed, and retains the bounded density fibers, sharp base product bound, and fixed contact used above. Include the original contact cost in $P$ if necessary. Then (12)–(13) prove every lower power

\[
\boxed{
0<p<\min\left\{
\frac{\gamma}{2P+\gamma},
\frac{\gamma}{U+\gamma},
\frac15
\right\}.
}
\tag{14}
\]

To see this, choose a slightly larger number $p_1>p$ still satisfying the strict bounds in (14), and set

\[
a\asymp z^{-2p_1/\gamma},
\qquad h=z^{1-p_1},
\qquad \eta=z^r,
\qquad
\frac{1+3p_1}{2}<r<1-p_1.
\tag{15}
\]

The interval for $r$ exists precisely when $p_1<1/5$. The strict scalar inequalities make the plateau and primitive costs smaller than $z^{1+p_1}$ up to logarithms. They also make $R_\eta=o(h^{-1})$, $h/\eta\to0$, and $z/\eta\to0$.

If $D_\eta\leq z^{2p_1}$, the denominator of (12) is $O(z^{1+p_1})$ up to fixed logarithms, and hence $\widetilde G(z)\geq c_pz^{-p}$. If $D_\eta>z^{2p_1}$, (13) gives

\[
\widetilde G(z)>z^{1+2p_1-2r},
\]

which is stronger than $z^{-p_1}$ by the lower restriction on $r$. No assumed power law for the actual response, mixing property, or vector current upper bound enters this argument.

For the improved scalar construction, $\gamma$ can approach $1/2$, $P=5/2$, and $U=5$. The scalar restrictions in (14) approach $1/11$, whereas the Abel restriction is $1/5$ and is inactive.

## Endpoint and its logarithm

For the endpoint, retain the explicit scalar logarithms. Put $L=\log(1/z)$ and choose

\[
a\asymp z^{-4/11}L^{-5/22},
\qquad h\asymp z^{10/11}L^{-2/11},
\qquad \eta=z^{3/4}.
\tag{16}
\]

Define the scalar current envelope

\[
\bar d_a=a^{-1/2}[\log(2a)]^{1/4}
\asymp z^{2/11}L^{4/11}.
\]

The scalar bulk, plateau, and current costs obey

\[
z^2h^{-1}+z^2R_a+\bar d_a h
\leq C z^{12/11}L^{2/11}.
\tag{17}
\]

The primitive cost $z^2H_a h$ is smaller by one factor $L$, and the original contact cost is smaller by a positive power of $z$. The Abel buffer also costs less:

\[
z^2R_\eta=O(z^{5/4}L)
=o(z^{12/11}L^{2/11}).
\]

Moreover $h/\eta,z/\eta\to0$. There are two cases at each sufficiently small $z$.

* If $D_\eta\leq\bar d_a$, (12) and (17) prove (1).
* If $D_\eta>\bar d_a$, the spectral comparison gives
    \[
    \widetilde G(z)\geq z\eta^{-2}\bar d_a
    \asymp z^{-7/22}L^{4/11},
    \]
    which is stronger than (1).

This proves the endpoint with the same logarithm as the spatial-gauge argument. The existing upper bound $D_\eta\leq C[\eta\log(1/\eta)]^{2/11}$ no longer places these cutoffs directly in the first case: at $\eta=z^{3/4}$ its bound has power $z^{3/22}$, whereas $\bar d_a$ has the smaller size $z^{2/11}$. The spectral case split supplies the missing control without assuming a stronger upper bound.

## Why this inequality does not recursively improve the power

The direction of the response input matters. A lower bound on $\widetilde G(\eta)$ is a lower bound on the positive denominator term $D_\eta$ in (12), whereas a stronger variational conclusion would require an upper bound on that term. Replacing it by the known lower bound would reverse the useful inequality.

Direct spectral comparison also does not increase a known response exponent. If $\widetilde G(\eta)\geq c\eta^{-p}$ with $0<p<1$, then for $\eta\geq z$ it gives

\[
\widetilde G(z)\geq c z\eta^{-1-p}.
\]

Its largest guaranteed value is obtained at $\eta=z$ and retains $z^{-p}$. For $\eta\leq z$, the companion comparison is
$\widetilde G(z)\geq(\eta/z)\widetilde G(\eta)\geq c\eta^{1-p}/z$, with the same conclusion.

There is a separate scalar obstruction within the displayed cost estimate, even if the Abel-current term and buffer are removed entirely. Ignoring favorable constants and logarithms, the remaining positive estimated denominator includes

\[
E_{\rm sc}=z^2h^{-1}+a^{-1/2}h+z^2a^{5/2}
+z^2a^5h.
\tag{18}
\]

The first two terms give $2za^{-1/4}$, which balanced against the plateau term $z^2a^{5/2}$ has minimum order $z^{12/11}$. Independently, minimizing in $h$ without the plateau term gives

\[
z^2h^{-1}+(a^{-1/2}+z^2a^5)h
\geq2z\sqrt{a^{-1/2}+z^2a^5}
\geq c z^{12/11}.
\tag{19}
\]

Thus the best lower bound furnished by these scalar envelopes is at most order $z^{-1/11}$ in power. The plateau and primitive each impose the same restriction. Removing only one of them leaves the other restriction in place. These are lower bounds on the **estimated cost function**, not on the actual trial norm or actual scalar-current norm.

Keeping the scalar iteration number $N$ free does not change this power conclusion. Before optimizing $N$, write its estimated envelopes, with constants and logarithms suppressed, as

\[
\widehat d=N^{-1}+N^3/a^2,
\qquad \widehat R=Na^2,
\qquad \widehat H=N^2a^4=\widehat R^2.
\]

The omitted positive $a^{-1}$ current term can only increase the estimated cost. The two retained terms in $\widehat d$ imply $N\geq\widehat d^{-1}$ and $a^2\geq N^3/\widehat d$, and hence $a\geq\widehat d^{-2}$, $\widehat R\geq\widehat d^{-5}$, and $\widehat H\geq\widehat d^{-10}$. Without any power-law ansatz for the cutoffs, the estimated cost therefore obeys

\[
\frac{\widehat E}{z}\geq2\sqrt{\widehat d}+z\widehat R
\geq2\sqrt{\widehat d}+z\widehat d^{-5}.
\]

The optimized reciprocal is $O(z^{-1/11})$. Thus choosing the current-optimal $N\asymp a^{1/2}$, up to logarithms, did not create the power bottleneck artificially.

At the level of the response inequality and spectral positivity, this failure to force a larger exponent is concrete. A symmetric positive spectral measure with density proportional to $|\omega|^{-1/11}$ on a sufficiently small interval around zero has $\widetilde G(z)\asymp z^{-1/11}$ by the substitution $\omega=zu$. Its coefficient can be chosen large enough to dominate the optimized right side allowed by (18)–(19), while its total mass remains $1/8$ by taking that interval small and placing the remaining mass away from zero. It also satisfies the existing current upper bound for sufficiently small $z$. This is only an abstract spectral example, not a proposed XXX spectral measure; it shows that these scalar cost estimates, spectral comparisons, and response upper bound cannot by themselves force a power greater than $1/11$.

## Scope

The Abel construction removes the vector spatial-gauge hypothesis from the positive-power lower bound and gives the explicit two-frequency inequality (12). It does not close the KPZ exponent or profile problem. A better power from this route requires stronger scalar-current decay relative to the scalar gauge costs, or a new product estimate that reduces the scalar plateau and primitive losses. Reusing an already proved response lower bound in the present denominator is not such an improvement.
