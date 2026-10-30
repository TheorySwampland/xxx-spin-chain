# A slow-current product at finite momentum

Date: 2026-10-29. Status: analytic microscopic variational bound using the established scalar and vector transformation gauges, not independently reviewed. No numerical computation was performed.

A local correction of the total-momentum phase extends the [slow-current product construction](power-current-lower-bound.md) to the projected density memory. It gives a stronger finite-momentum result than transferring the zero-momentum power bound through a bounded perturbation of the generator. For sufficiently small $0<|k|<k_0$, put

\[
L_k=\log(1/|k|),\qquad d_k=|k|^{1/4}L_k^{1/4}.
\]

There are absolute positive constants, independent of $k,z$, such that

\[
\boxed{
\mathcal K(k,z)\geq
c\frac{z|k|}{z^2+|k|^2d_k}
\qquad(z>0).
}
\tag{1}
\]

Here $\mathcal K$ is the exact projected current memory in [the finite-momentum reduction](momentum-charge-dressing.md), so

\[
R(k,z)=\frac1{z+4\sin^2(k/2)\mathcal K(k,z)}.
\tag{2}
\]

In particular, for $0<z\leq |k|\sqrt{d_k}$,

\[
\boxed{
1-zR(k,z)\geq c|k|^{3/4}L_k^{-1/4}.
}
\tag{3}
\]

The lower bound still tends to zero. It constrains the requested weak resolvent but neither proves order-one broadening nor selects a stationary profile.

## Momentum convention and scalar sector

For a vector density $V$, scalar density $Q$, and real profile $g$, write

\[
B_g[V,Q](k)=\sum_{x,r}e^{-ikx}g_r
\frac{\{V_{x+r},Q_x\}}2,
\qquad
\Delta_+g_r=g_{r+1}-g_r,
\qquad
\Delta_-g_r=g_r-g_{r-1}.
\tag{4}
\]

The extensive expression denotes its translation-fiber vector. The scalar site $x$ carries the total Fourier phase. All norms below are fiber norms unless an operator or physical Hilbert–Schmidt norm is specified.

Use the canonical signed-rapidity odd density

\[
q_a=\frac{q_{a,a}-q_{a,-a}}2,
\qquad
q_{a,\lambda;x}
=\frac a{a^2+\lambda^2}\boldsymbol\sigma_x\cdot
\boldsymbol B_{a,\lambda;x+1}.
\tag{5}
\]

The exact span-reflection identity in [the bounded-density construction](operator-density-bound.md) identifies (5) with the canonical reflection-odd extensive charge used in the zero-momentum construction. Taking the signed-rapidity projection before averaging the same zero-rapidity transformation is convenient here. Each of its two scalar currents satisfies the established full-current bound, and the triangle inequality preserves that bound for their half-difference.

The scalar and vector gauges have aligned exact identities

\[
\begin{aligned}
q_x^g&=q_x+\chi_x-\chi_{x-1},
&\delta\chi_x&=\kappa_x-\kappa_x^g,\\
S_x^g&=S_x+b_x-b_{x-1},
&\delta b_x&=j_x-j_x^g,
\end{aligned}
\tag{6}
\]

and the corresponding continuity equations. Here $S=S^z$, $j=(\boldsymbol S_0\times\boldsymbol S_1)^z$, and $\delta=i[H,\cdot]$. Identity components of primitives are removed.

Time reversal sends $q_{a,\lambda}$ to $q_{a,-\lambda}$, and the bath transformation at zero rapidity commutes with time reversal. Thus $q_a,q^g,\chi,S,S^g,b$ may all be taken odd under time reversal. Symmetrized products of a vector and scalar from this list have only even Pauli weights. This remains true in every momentum fiber, although its coefficients may be complex. The trial below is therefore exactly orthogonal to the one-spin density vector.

## An exact current contact for every momentum

Put

\[
\rho=1-\frac1{2a^2},\qquad
d_a^{(3)}=\frac{a^2-\tfrac14}{12a^4},\qquad
A_a=\frac{d_a^{(3)}}{2(1-\rho)}
=\frac{1-1/(4a^2)}{12}.
\tag{7}
\]

The three-Pauli component of the canonical density (5), with occupied sites $x<x+u<x+v$, has coefficient

\[
d_a^{(3)}\rho^{v-2}
\epsilon_{\alpha\beta\gamma}
\sigma_x^\alpha\sigma_{x+u}^\beta\sigma_{x+v}^\gamma.
\tag{8}
\]

This follows by propagating the auxiliary rank-one component through the identity sites in the exact boundary recursion. Each identity site contributes $\rho$; the middle occupied-site antisymmetric insertion contributes the rapidity factor. At general rapidity the latter coefficient is $2a(a^2-1/4)\lambda/[3(a^2+\lambda^2)^3]$, giving (8) at $\lambda=a$. Odd rapidity projection retains this coefficient.

Only (8) contributes to the current contact of $B_f[S,q_a]$. If the physical spin is left of the current bond, it erases the first occupied site of the charge and has relative separation $r=0$. If it is right of the bond, the charge is anchored at the bond's first site. A spin on either current site gives zero. Consequently, when $f_0=1$,

\[
\boxed{
(j,B_f[S,q_a](k))
=\frac{d_a^{(3)}}4
\left[
\frac{e^{ik}}{1-\rho e^{ik}}
+\sum_{r\geq2}f_r\rho^{r-2}
\right].
}
\tag{9}
\]

Suppose $0\leq f\leq1$ and $f_r=1$ for $2\leq r\leq R$. Since

\[
\operatorname{Re}\frac{(1-\rho)e^{ik}}{1-\rho e^{ik}}
\geq-\frac{1-\rho}{1+\rho},
\]

equation (9) gives

\[
\boxed{
\operatorname{Re}(j,B_f[S,q_a](k))
\geq\frac{A_a\rho}{1+\rho}
-\frac{A_a}{2}\rho^{R-1}
\geq\frac{A_a}{3}-\frac{A_a}{2}\rho^{R-1}.
}
\tag{10}
\]

The last inequality uses $a\geq1$. There is no assumption $ka^2\ll1$, and no estimate of the contact by the support diameter is needed.

## A uniform canonical-current product norm

Two anchored-product estimates will be used:

\[
\begin{aligned}
\|B_g[S,q_a](k)\|^2
&\leq C\left(\|g\|_{\ell^2}^2+a^2|g_0|^2\right),\\
\|B_g[S,\kappa_a](k)\|^2
&\leq C\|g\|_{\ell^2}^2.
\end{aligned}
\tag{11}
\]

Both are uniform in $k,a$. The first is the sharp original-density estimate in [the power-bound construction](power-current-lower-bound.md); its proof is unchanged at finite momentum because reanchoring only multiplies each separation coefficient by a phase of modulus one. The boundary-spin contact is bounded using its uniform fiber norm.

For the second, the full canonical current is explicitly

\[
\kappa_{a,\pm a;x}
=\ell_{\pm,x}\pm\frac1{2a}q_{a,\pm a;x+1},
\qquad
\ell_{\pm,x}=\frac1a\boldsymbol j_x\cdot
\boldsymbol B_{a,\pm a;x+2}.
\tag{12}
\]

The current is bounded in operator norm uniformly in $a$. For a spin to the right of the first two sites of $\ell$, the product retains a Pauli marker at the first site. Its translates are orthogonal, and bounded multiplication gives a physical Hilbert–Schmidt norm controlled by $\sum|g_r|^2$. For a spin left of the current, reanchor at the isolated spin and use the canonical current's uniformly bounded fiber norm. The shifted density term is treated in the same way.

At either current-bond contact, the anticommutator removes one Pauli matrix but leaves the other:

\[
\begin{aligned}
\frac12\{S_0^z,\ell_{\pm,0}\}
&=\frac1{8a}\epsilon_{\alpha z\gamma}
\sigma_1^\gamma B_{a,\pm a;2}^\alpha,\\
\frac12\{S_1^z,\ell_{\pm,0}\}
&=\frac1{8a}\epsilon_{\alpha\beta z}
\sigma_0^\beta B_{a,\pm a;2}^\alpha.
\end{aligned}
\tag{13}
\]

These remain anchored and have bounded physical Hilbert–Schmidt norm. The only marker-erasing contact from the shifted density in (12) is

\[
\pm\frac{B_{a,\pm a;2}^z}{8a^2}.
\]

Its fiber norm is bounded because $\sup_k\|B_{a,\pm a}(k)\|^2\leq Ca^4$. This proves (11) for each rapidity, and then for the odd combination by the triangle inequality. In particular the canonical-current product has no $a^2$ contact cost.

## Local correction of the Fourier phase

Let $R$ dominate the effective support radius of all four densities and both primitives. Choose $f=1$ on $|r|\leq20R$, decaying outside that interval on scale $h^{-1}$, and choose a real profile $\psi$ equal to one on $|r|\leq8R$ and zero on $|r|\geq12R$. They may satisfy

\[
\begin{aligned}
\|f\|_2^2&\leq C(R+h^{-1}),
&\|\Delta_\pm f\|_2^2&\leq Ch,\\
\|\psi\|_2^2&\leq CR,
&\|\Delta_\pm\psi\|_2^2&\leq C/R.
\end{aligned}
\tag{14}
\]

Put $c_k=1-e^{-ik}$, $f_{-,r}=f_{r-1}$, and define the actual full-quasilocal trial

\[
\boxed{
\mathcal B(k)=B_f[S^g,q^g](k)-c_k B_\psi[S,\chi](k).
}
\tag{15}
\]

The correction cancels the scalar gauge's extra total-momentum phase only in the contact region. Indeed, two exact spatial integrations by parts give

\[
\boxed{
\mathcal B
=B_f[S,q_a]
+B_{\Delta_-f}[S,\chi]
-B_{\Delta_+f}[b,q^g]
+c_k B_{f_- -\psi}[S,\chi].
}
\tag{16}
\]

Every correction on the right is a separated-cluster product after finite-range truncation. Its current overlap is zero, since the local current cannot join both centered clusters. Equations (9)–(10), with the controlled quasilocal tail error, therefore give

\[
|(j,\mathcal B(k))|\geq c_0>0.
\tag{17}
\]

The constant is independent of $k,a,h$ in the eventual parameter choice. The complete trial has even Pauli weight and lies in the complement of the spin density exactly; truncation is not needed for that statement.

## Exact commutator and separated estimate

Using the full continuity equations before any truncation yields

\[
\boxed{
\begin{aligned}
\delta\mathcal B={}&
B_{\Delta_+f}[j^g,q^g]
-B_{\Delta_-f}[S^g,\kappa^g]
-c_kB_{f_--\psi}[S^g,\kappa^g]\\
&+c_kB_{\Delta_+\psi}[b,\kappa^g]
-c_kB_\psi[S,\kappa]
-c_kB_{\Delta_+\psi}[j,\chi].
\end{aligned}
}
\tag{18}
\]

The fifth term is the only contact-region product. It has the uniform bound (11). All other terms are separated products, including both derivatives of the correction profile.

For centered finite-range vector and scalar factors and a profile supported at separations beyond their support buffer, product-trace factorization gives the finite-momentum version of the exact separated Gram:

\[
\|B_g[V,Q](k)\|^2
=\int\frac{dp}{2\pi}|\widehat g(p)|^2
\|V(p)\|^2\|Q(k-p)\|^2,
\tag{19}
\]

up to harmless Fourier-reflection conventions. Crossed vector-scalar contractions vanish by SU(2) covariance. In particular, momentum-uniform fiber bounds apply directly.

Let $d$ bound both squared current fibers and let

\[
H_b=\sup_p\|b(p)\|^2,
\qquad H_\chi=\sup_p\|\chi(p)\|^2.
\]

The established density fibers are uniformly bounded. Equations (11), (14), and (16) then imply

\[
\|\mathcal B\|^2
\leq C\left[
h^{-1}+R+a^2
+(H_b+H_\chi)h
+k^2H_\chi(h^{-1}+R)
\right].
\tag{20}
\]

Likewise (18) gives

\[
\boxed{
\|\delta\mathcal B\|^2
\leq C\left[
dh+k^2d(h^{-1}+R)
+k^2R+\frac{k^2}{R}(dH_b+H_\chi)
\right].
}
\tag{21}
\]

Only the canonical core current costs $k^2R$. The gauge correction has not been treated as small merely because $kR$ is small; its mass and its full commutator are included explicitly in (20)–(21).

## Quantitative cutoff and parameter choice

Use $N\asymp a$ scalar iterations, the same order $n\asymp a$ of vector iterations, and vector auxiliary size $A_v\asymp a$. The full scalar-current estimate and locality bounds in [the scalar source Dirichlet construction](scalar-dirichlet-current.md), together with the [vector source Dirichlet estimate](current-source-dirichlet.md), give

\[
\begin{aligned}
d&\leq Ca^{-1},\\
H_\chi&\leq Ca^6\log(2a),\\
H_b&\leq Ca^6.
\end{aligned}
\tag{22}
\]

The vector estimate uses $d_v\leq C(n^{-1}+n/A_v^2)$ and $H_b\leq Cn^2A_v^4\leq Ca^6$. Both the scalar and vector Hilbert–Schmidt tails have length $O(a^3)$ with polynomial amplitudes. To make all errors smaller than a prescribed power of $|k|$, it suffices to take

\[
R\asymp a^3L_k
\quad\text{when }\log a\asymp L_k.
\tag{23}
\]

The original charge's $O(a^2L_k^2)$ cutoff is smaller asymptotically. A sufficiently large constant in (23) controls all finite-range factorization, multiplication, fiber, and graph-norm errors. The profile lengths and operator norms have only polynomial growth, so no frequency-dependent cutoff is needed. The exact identities (16), (18) concern the untruncated vectors; no truncated density is asserted to remain conserved.

Choose allowed rounded parameters with

\[
\boxed{
a\asymp |k|^{-1/4}L_k^{-1/4},
\qquad h=|k|.
}
\tag{24}
\]

Then

\[
\begin{aligned}
d&\leq C|k|^{1/4}L_k^{1/4}=Cd_k,\\
R&\asymp |k|^{-3/4}L_k^{1/4},\\
H_\chi&\leq C|k|^{-3/2}L_k^{-1/2},\\
H_b&\leq C|k|^{-3/2}L_k^{-3/2}.
\end{aligned}
\tag{25}
\]

Thus $|k|R\asymp d_k\to0$, while $H_\chi/R^2=O(L_k^{-1})$. Substitution into (20)–(21) proves

\[
\boxed{
\|\mathcal B(k)\|^2\leq C|k|^{-1},
\qquad
\|\delta\mathcal B(k)\|^2
\leq C|k|^{5/4}L_k^{1/4}.
}
\tag{26}
\]

The original contact tail in (10) also vanishes: $R/a^2\to\infty$. The construction lies in the common generator domain for each finite $k,a$, by the same exponentially weighted range estimates.

## Projected variational conclusion

Let $P$ project onto the normalized spin density and $Q=1-P$, and write $A_k=Q\mathcal L(k)Q$. Since $Q\mathcal B=\mathcal B$,

\[
\|A_k\mathcal B\|\leq\|\delta\mathcal B\|.
\]

The positive projected-resolvent variational inequality gives

\[
\mathcal K(k,z)
\geq\frac{4z|(j,\mathcal B)|^2}
{z^2\|\mathcal B\|^2+\|A_k\mathcal B\|^2}.
\tag{27}
\]

Equations (17) and (26) prove (1). Inserting (1) into the increasing function $x/(1+x)$, with $x=4\sin^2(k/2)\mathcal K(k,z)/z$, yields (3). The trial is genuinely in the projected space, and the full continuity currents were retained throughout.

At the precise proposed scaling, let

\[
\mathscr R_\varepsilon(p,z)
=\varepsilon^{3/2}R(\varepsilon p,\varepsilon^{3/2}z).
\]

For every fixed $z>0$, every $p\ne0$ eventually satisfies the low-frequency condition in (3). Hence, for every nonnegative Schwartz $\phi$, Fatou's lemma gives

\[
\boxed{
\liminf_{\varepsilon\downarrow0}
\frac{\displaystyle\int\phi(p)
[z^{-1}-\mathscr R_\varepsilon(p,z)]\,dp}
{\varepsilon^{3/4}[\log(1/\varepsilon)]^{-1/4}}
\geq\frac c z\int|p|^{3/4}\phi(p)\,dp.
}
\tag{28}
\]

The integrand is nonnegative by the exact density Schur complement, so no uniform momentum remainder is required in this passage. Equation (28) improves the consequence of transferring the zero-momentum current lower bound through the bounded-anchor comparison: the direct trial retains the small full-current scale in its finite-momentum cost. It still permits a frozen limiting pole and leaves the microscopic long-time profile unresolved.

## Time-window form

The [positive temporal spectral representation](exact-structure.md) also converts (3) into a late-window statement for the exact Fourier correlation $F(k,t)=4\sum_xC(x,t)e^{-ikx}$. If $\nu_k$ is its probability spectral measure, then

\[
\frac1T\int_T^{2T}[1-F(k,t)]\,dt
=\int h(\omega T)\,d\nu_k(\omega),
\qquad
h(u)=1-\frac{\sin(2u)-\sin u}{u}.
\]

The value at zero is understood by continuity. The kernel is positive away from zero, behaves as $7u^2/6$ at zero, and is bounded above and below by positive constants for large $|u|$. Compactness on the remaining annulus therefore gives

\[
c\,\frac{u^2}{1+u^2}\leq h(u)
\leq C\,\frac{u^2}{1+u^2}.
\]

Thus the window average is comparable, with absolute constants, to $1-T^{-1}R(k,T^{-1})$. In particular,

\[
\boxed{
\frac1T\int_T^{2T}[1-F(k,t)]\,dt
\geq c|k|^{3/4}L_k^{-1/4}
\quad\text{if }T\geq |k|^{-9/8}L_k^{-1/8}.
}
\]

This retains the time average and does not imply a pointwise-in-time deficit. Like (28), it remains a vanishing lower bound as momentum tends to zero.

## Scale balance of this construction

Ignoring logarithmic factors, suppose the same estimates give $d\lesssim a^{-\gamma}$, support buffer $R\lesssim a^P$, primitive fibers $H_b+H_\chi\lesssim a^{2P}$, and $a^2\lesssim R$. With $h=|k|$, equations (20)–(21) balance at

\[
|k|R\asymp d,\qquad
a\asymp |k|^{-1/(P+\gamma)}.
\]

They then give a low-frequency deficit of order at least

\[
|k|^{P/(P+\gamma)}
\]

up to logarithmic losses. The current inputs have $\gamma=1$ and $P=3$.

If a future scalar estimate improved $\gamma$ using an iteration count of order $a^\gamma$, the present vector source Dirichlet bound would permit $n\asymp A_v\asymp a^\gamma$. The scalar range degree would be $2+\gamma$, the vector range degree would be $3\gamma$, and the vector primitive degree would be $6\gamma$. Thus the relevant range degree would be $P=\max(2+\gamma,3\gamma)$. The resulting deficit power improves from $5/6$ at $\gamma=1/2$ to $3/4$ at $\gamma=1$; for $\gamma\geq1$ the vector range dominates and the ratio remains $3/4$. This is a limitation of these cost estimates, not a bound on the actual transport exponent or on other trial constructions. The earlier vector-tail estimate would have imposed a $5/6$ ceiling, but the exact source Dirichlet identity removes that restriction.
