# A covariant time law for the transported spin source

Date: 2026-11-01. Status: analytic finite-block source identity and temporal estimate for the selected stationary Ishimori flow, not independently reviewed. No numerical computation was performed.

The deterministic-parameter transported spin sum has an exact covariant continuity equation. Its temporal connection rotates the left frame, while its endpoint current is a spectral rotation of the original singular spin current. This supplies a temporal estimate for an actual vector in the physical spin Hilbert space, without summing overlapping conditional projections over random poles.

For a block of $N$ spins and real spectral parameter $\lambda$, the normalized source $Z=Y/\sqrt N$ below has unit total vector variance and explicit contact with the physical spin. With

\[
h_{\lambda,N}=(1+\lambda^2)^{-1/2}+N^{-1/2},
\qquad x=\kappa |t|h_{\lambda,N},
\]

its stationary temporal modulus obeys

\[
\boxed{
\mathbb E|Z(t)-Z(0)|^2
\leq C\min\{1,x^2\log(e+x^{-1})\}.
}
\tag{1}
\]

The value at $x=0$ is its continuous limit. The corresponding positive temporal spectral tail satisfies the same bound with $x=\kappa h_{\lambda,N}/\Omega$. The bound retains a boundary-current scale $N^{-1/2}$ and does not reach the KPZ time scale.

## Block source and physical contact

Use the selected infinite stationary chain, or a finite iid periodic chain whose block and two neighboring sites are distinct. Its equation is

\[
\dot n_j=\kappa n_j\times\left[
\frac{n_{j+1}}{1+n_j\cdot n_{j+1}}
+\frac{n_{j-1}}{1+n_{j-1}\cdot n_j}\right].
\tag{2}
\]

The product uniform sphere law is invariant; the selected infinite dynamics and its finite-ring approximation are constructed in [the ring-limit note](critical-ring-limit.md). Set

\[
c=1+\lambda^2,
\qquad \theta=\pi-2\arctan\lambda,
\qquad
C_j=\cos(\theta/2)I-i\sin(\theta/2)n_j\cdot\sigma,
\]

\[
U_{j,r}=C_{j+r-1}\cdots C_j,\qquad U_{j,0}=I,
\qquad
X_{j,r}\cdot\sigma=U_{j,r}^\dagger(n_{j+r}\cdot\sigma)U_{j,r},
\]

\[
Y_{j,N}=\sum_{r=0}^{N-1}X_{j,r},\qquad
Z_{j,N}=N^{-1/2}Y_{j,N}.
\tag{3}
\]

At a fixed deterministic $\lambda$, the $X_{j,r}$ are exactly iid uniform sphere variables, by sequential conditioning on the fresh spin. Thus

\[
\mathbb E|Y_{j,N}|^2=N,
\qquad
\mathbb E[Z_{j,N}^\alpha Z_{j,N}^\beta]=\delta_{\alpha\beta}/3.
\tag{4}
\]

The physical-spin contact is also explicit. Let

\[
\rho_\lambda=\frac{1+2\cos\theta}{3}
=1-\frac4{3(1+\lambda^2)}.
\]

Then

\[
\boxed{
\mathbb E[n_{j+r}^\alpha Y_{j,N}^\beta]
=\frac{\delta_{\alpha\beta}}3\rho_\lambda^r,
\qquad 0\leq r<N,
}
\tag{5}
\]

and the contact is zero outside the block. Terms involving a transported axis at a different site vanish by conditioning on the later fresh spin. For the equal-site term, average that spin first, then use $\mathbb E\operatorname{Ad}(C_j)=\rho_\lambda I_3$ for each preceding independent factor.

In particular, if $M_{j,N}=N^{-1/2}\sum_{r<N}n_{j+r}$ is the normalized physical block spin,

\[
\mathbb E[M_{j,N}\cdot Z_{j,N}]
=\frac{1-\rho_\lambda^N}{N(1-\rho_\lambda)},
\]

\[
\boxed{
\|M_{j,N}-Z_{j,N}\|_2^2
=2\left[1-\frac{1-\rho_\lambda^N}{N(1-\rho_\lambda)}\right].
}
\tag{6}
\]

Therefore $N/(1+\lambda^2)\to0$ makes this source approximate the actual block magnetization in $L^2$. Invariance of the time group preserves that approximation error at every time. This source is a physical finite-block observable; no additional direct-sum Hilbert space is introduced.

## Differentiated Lax equation

At the bond immediately to the left of site $j$, write

\[
d_j=1+n_{j-1}\cdot n_j,
\qquad A_j=\frac{n_{j-1}+n_j}{d_j},
\qquad G_j=\frac{n_{j-1}\times n_j}{d_j},
\]

\[
B_j=i b_j\cdot\sigma,
\qquad b_j=\frac\kappa c(A_j-\lambda G_j).
\tag{7}
\]

This is the imaginary-axis temporal connection from [the norming evolution](potapov-spin-ensemble.md), applied to an open block. Direct zero curvature gives

\[
\partial_tU_{j,N}=B_{j+N}U_{j,N}-U_{j,N}B_j.
\tag{8}
\]

The scalar normalization from the polynomial monodromy to $U$ is independent of time, so it does not change (8). The spectral derivative from [the transported-axis construction](thermodynamic-norming-source.md) is

\[
Q_{j,N}:=iU_{j,N}^\dagger\partial_\lambda U_{j,N}
=-\frac{Y_{j,N}\cdot\sigma}{c}.
\tag{9}
\]

Differentiate (9) in time using (8), retaining the derivatives of both endpoint connections:

\[
\partial_tQ_{j,N}
=[B_j,Q_{j,N}]
+iU_{j,N}^\dagger(\partial_\lambda B_{j+N})U_{j,N}
-i\partial_\lambda B_j.
\tag{10}
\]

Define the endpoint current

\[
\mathcal J_j=c\,\partial_\lambda b_j
=\frac\kappa c[(\lambda^2-1)G_j-2\lambda A_j]
=-2\lambda b_j-\kappa G_j.
\tag{11}
\]

Taking the Pauli vector part of (10) gives the exact covariant continuity equation

\[
\boxed{
\partial_tY_{j,N}+2b_j\times Y_{j,N}
=\operatorname{Ad}(U_{j,N}^\dagger)\mathcal J_{j+N}
-\mathcal J_j.
}
\tag{12}
\]

The left rotation cannot be dropped when using a laboratory-frame spin observable. For $N=1$, equation (12) reduces to $\dot n_j=\kappa(G_{j+1}-G_j)$, fixing the signs and clock.

There is a geometric expression for the endpoint current. Since $A_j=n_j+n_j\times G_j=n_{j-1}-n_{j-1}\times G_j$,

\[
\mathcal J_j
=\kappa\operatorname{Ad}(C_j^\dagger)G_j-\kappa\sin\theta\,n_j
=\kappa\operatorname{Ad}(C_{j-1})G_j-\kappa\sin\theta\,n_{j-1}.
\tag{13}
\]

Here $C_{j-1}$ denotes the single-site factor at the neighboring spin. The spectral derivative rotates the singular physical current and adds a bounded spin term; it does not make its endpoint variance finite.

## Uniform weak second-moment bound

The endpoint geometry gives

\[
A_j\cdot G_j=0,
\qquad |A_j|^2=2/d_j,
\qquad |G_j|^2=2/d_j-1.
\]

Consequently

\[
|b_j|^2=\frac{\kappa^2}{c^2}
\left(\frac{2c}{d_j}-\lambda^2\right)
\leq\frac{2\kappa^2}{cd_j},
\]

\[
\boxed{
|\mathcal J_j|^2
=\kappa^2\left[
\frac2{d_j}-\left(\frac{\lambda^2-1}{c}\right)^2\right]
\leq\frac{2\kappa^2}{d_j}.
}
\tag{14}
\]

Conditional on $n_j$, the fresh spin $n_{j-1}$ makes $d_j$ uniform on $[0,2]$. Since $Y_{j,N}$ depends only on the spins in its block, conditioning on the entire block before integrating $n_{j-1}$ proves

\[
\mathbb P(|b_j\times Y_{j,N}|>R)
\leq\frac{\kappa^2}{cR^2}\mathbb E|Y_{j,N}|^2
=\frac{\kappa^2N}{cR^2}.
\tag{15}
\]

This does not treat $b_j$ and $Y_{j,N}$ as independent: they share $n_j$. It uses only the conditional fresh-spin tail. At the right endpoint, $n_{j+N}$ is fresh conditional on the retained block, and $|\operatorname{Ad}(U^\dagger)\mathcal J_{j+N}|=|\mathcal J_{j+N}|$. Each endpoint current therefore satisfies the tail bound $\mathbb P(|\mathcal J|>R)\leq\kappa^2/R^2$.

For a random vector $V$, use the equivalent Banach norm on weak $L^2$,

\[
\|V\|_{2,\infty}^{\mathrm B}
=\sup_{0<\mathbb P(E)\leq1}
\mathbb P(E)^{-1/2}\mathbb E[|V|\mathbf1_E].
\tag{16}
\]

If $\mathbb P(|V|>R)\leq K^2/R^2$, tail integration gives $\|V\|_{2,\infty}^{\mathrm B}\leq2K$. Conversely, (16) bounds the usual weak-$L^2$ tail norm. Applying its triangle inequality to (12), divided by $\sqrt N$, yields

\[
\boxed{
\|\partial_t Z_{j,N}|_{t=0}\|_{2,\infty}^{\mathrm B}
\leq C\kappa\bigl(c^{-1/2}+N^{-1/2}\bigr).
}
\tag{17}
\]

In particular the derivative belongs to every $L^q$, $q<2$. The estimate is uniform in $j,N,\lambda$ and in a containing ring size. The selected chain has smooth local paths almost surely; integrating the pathwise derivative gives the same identity in each $L^q$.

## Time integration and positive spectral measure

Stationarity preserves (17) at every time. For every measurable event $E$, integrate $\mathbb E[|\partial_tZ|\mathbf1_E]$ in time and apply (16). Thus

\[
\|Z(t)-Z(0)\|_{2,\infty}^{\mathrm B}
\leq C\kappa |t|h_{\lambda,N},
\]

\[
\mathbb P(|Z(t)-Z(0)|>R)\leq Cx^2/R^2.
\tag{18}
\]

The second input is the exact iid law in (3). Bounded independent sphere summands give $\mathbb P(|Z|>R)\leq C e^{-c_0R^2}$ uniformly in $N$. By stationarity and a union bound, the same type of tail holds for $Z(t)-Z(0)$, without requiring independence between the two times. Therefore

\[
\mathbb P(|Z(t)-Z(0)|^2>u)
\leq\min\{1,Cx^2/u,C e^{-c_1u}\}.
\tag{19}
\]

For $0<x\leq e^{-1}$, integrate (19) separately below $u=x^2$, between $x^2$ and a sufficiently large constant times $\log(e/x)$, and above that threshold. The result is $Cx^2\log(e/x)$. For larger $x$, use stationarity and (4) to bound the second moment by four. This proves (1).

Let $\nu_{\lambda,N}$ be the positive temporal spectral measure of the scalar source $\sqrt3 Z_{j,N}^z$ in the actual stationary spin Hilbert space. It has mass one. Integrating the squared increment against $\Omega e^{-\Omega t}\,dt$ gives the multiplier $2\omega^2/(\Omega^2+\omega^2)$. With $r=\kappa h_{\lambda,N}/\Omega$, equation (1) and an elementary exponential integral imply

\[
\boxed{
\nu_{\lambda,N}(\{|\omega|\geq\Omega\})
\leq C\min\{1,r^2\log(e+r^{-1})\}.
}
\tag{20}
\]

The same estimate bounds the positive resolvent deficit $\int\omega^2/(z^2+\omega^2)\,d\nu_{\lambda,N}$ with $\Omega$ replaced by $z$. It also gives fractional frequency moments of every order $s<2$, bounded by $C_s(\kappa h_{\lambda,N})^s$.

## Remaining time scale

Equations (5), (12), and (20) concern a physical source with controlled norm, explicit spin contact, and an actual temporal spectral measure. They avoid the coherent random-pole Gram divergence described in [the norming-source obstruction](norming-source-coherence.md). They do not by themselves furnish the momentum-resolved source needed for the spin-profile limit.

The large-$\lambda$ connection becomes small, but the current in (14) retains its singular size. If $N\ll1+\lambda^2$, the source approaches the physical block magnetization while $h_{\lambda,N}$ remains of order $N^{-1/2}$. The estimate is therefore far above the desired frequency $N^{-3/2}$. The separate [current-contact calculation](transported-current-drift.md) identifies a smaller drift scale in the projection of this source's generator onto the physical one-spin sector. That projected coefficient does not bound the full temporal spectral measure in (20). Further progress must control temporal cancellation in the two transported endpoint currents, or construct a spatially compensated source whose boundary term is smaller. Treating (12) as an ordinary conservation law after discarding its left-frame rotation would lose a term of the stated order.
