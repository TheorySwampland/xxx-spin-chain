# A positive power lower bound for the spin-current response

Date: 2026-10-29. Status: analytic microscopic variational bound using the scalar and vector transformation gauges, not independently reviewed. No numerical computation was performed. The Hamiltonian, infinite-temperature state, and thermodynamic-first convention are those of the input.

The full-current bounds proved in [the refined scalar-current construction](scalar-tail-cancellation.md) and [the iterated vector-current construction](iterated-current-gauge.md) imply

\[
\boxed{
\widetilde G(z)\geq c_p z^{-p}
\quad\text{for every }0<p<\frac1{11}
\text{ and all sufficiently small }z>0.
}
\tag{1}
\]

Here \(\widetilde G\) is the Laplace transform of the physical spin-current correlation. The positive constant \(c_p\) and the small-frequency threshold may depend on \(p\). This strengthens the earlier logarithmic and weaker positive-power lower bounds. The exponent \(1/11\) is a sufficient threshold from the present trial estimates; no optimality or physical scaling exponent is asserted.

Both conserved densities are gauged by explicit finite averages of boundary transformations. Their density corrections enter the product trial only through derivatives of its separation profile. A flat profile therefore preserves the original current contact while placing the gauge costs in the separated-cluster region. No temporal gauge, mixing assumption, or regular-variation hypothesis is used.

Keeping the logarithms in the same cutoff calculation gives the stronger endpoint estimate

\[
\boxed{
\widetilde G(z)\geq c\,z^{-1/11}
[\log(1/z)]^{-2/11}
}
\tag{1a}
\]

for sufficiently small \(z\). Its derivation is given after the general positive-exponent argument.

## Established scalar input

Let \(Q_a=aX_{a-1/2}(a)\), and let \(q_a\) be its reflection-odd density. Write \(C_{a,-}\) for its susceptibility and \(A_a=(j,MQ_{a,-})_{\rm dens}\) for the uncut magnetization-charge contact. The exact static charge calculation gives

\[
\frac9{128}\leq C_{a,-}\leq\frac14,
\qquad
A_a=\frac{1-1/(4a^2)}{12}\geq\frac1{16}
\qquad(a\geq1).
\tag{2}
\]

The original density has uniformly bounded fiber norm. Its exponential HS locality length is \(O(a^2\log(2a))\), with polynomial range-tail prefactors; see [the quantitative charge-locality estimate](charge-locality-rate.md).

The [scalar gauge](scalar-current-tail.md), with the improved return estimate from [the cancellation calculation](scalar-tail-cancellation.md), uses

\[
N_s\asymp\left[\frac {a^2}{\log(2a)}\right]^{1/4}
\]

iterates of \(\theta_{a,0}\), followed by odd reflection projection. It supplies an exact density/current pair

\[
q_a^g=q_a+\chi_x-\chi_{x-1},
\qquad
\delta q_{a,x}^g=\kappa_{a,x-1}^g-\kappa_{a,x}^g,
\]

such that, for every fixed \(0<\gamma<1/2\),

\[
\boxed{
\sup_k\|\kappa_a^g(k)\|_k^2\leq C_\gamma a^{-\gamma},
\qquad
\sup_k\|q_a^g(k)\|_k^2\leq C,
\qquad \|q_a^g\|_{\rm op}\leq C.
}
\tag{3}
\]

The new current is the full continuity current. Its small norm is not a conserved-current projection.

The [fused-phase gauge primitive and its quantitative locality](scalar-gauge-locality.md), after the finite average, obey

\[
\|\chi\|_{\rm op}\leq C N_s a,
\qquad
H_\chi:=\sup_k\|\chi(k)\|_k^2
\leq C N_s^2a^4\log(2a)
\leq C a^5[\log(2a)]^{1/2}.
\tag{4}
\]

The scalar identity component of \(\chi\) may be subtracted, since it has no effect on the density gauge. Its centered version is used throughout. The scalar density, current, and primitive have exponentially decaying HS range tails with polynomial prefactors and length \(O(N_sa^2)=O(a^{5/2}[\log(2a)]^{-1/4})\). At a polynomially small tolerance their effective ranges are \(O(a^{5/2})\) times fixed logarithmic factors. Reflection and the fixed bond-origin shifts preserve these bounds.

## Established vector input

Fix the same \(\gamma\), put \(n_v=\lceil a^\gamma\rceil\), and choose an allowed auxiliary size

\[
A_v\asymp n_v^2\sqrt{\log(2n_v)}.
\]

Let \(\Theta_v=\theta_{A_v,0}\). The vector construction gives

\[
j^g=\frac1{n_v}\sum_{r=0}^{n_v-1}\Theta_v^rj,
\qquad
b_x=\frac1{n_v}\sum_{r=0}^{n_v-2}(n_v-1-r)
\Theta_v^rB_{A_v,x+1}^z,
\]

\[
\delta b_x=j_x-j_x^g,
\qquad
\sup_k\|j^g(k)\|_k^2\leq C_\gamma a^{-\gamma}.
\tag{5}
\]

The aligned primitive satisfies

\[
S_x^g=S_x+b_x-b_{x-1}
=\frac1{n_v}\sum_{r=0}^{n_v-1}\Theta_v^rS_x,
\qquad
\delta S_x^g=j_{x-1}^g-j_x^g.
\tag{6}
\]

The second equality is an exact telescoping consequence of
\(\Theta_v S_x-S_x=B_{A_v,x+1}-B_{A_v,x}\). Consequently

\[
\|S^g\|_{\rm op}\leq\frac12,
\qquad
\sup_k\|S^g(k)\|_k^2\leq\frac14.
\tag{7}
\]

The primitive and its locality satisfy

\[
H_b:=\sup_k\|b(k)\|_k^2
\leq\frac{n_v^2A_v^4}{6}
=O\!\left(a^{10\gamma}[\log(2a)]^2\right),
\]

\[
\|b\|_{\rm op}\leq\frac{n_vA_v}{2},
\qquad
\text{HS tail length}=O(A_v^2n_v)
=O\!\left(a^{5\gamma}\log(2a)\right).
\tag{8}
\]

All range-tail prefactors are polynomial in \((A_v,n_v)\). Since \(\gamma<1/2\), the vector degrees in (8) are smaller than the scalar degrees in (4). Thus, allowing fixed logarithmic factors,

\[
H_b+H_\chi\leq C_\gamma a^5[\log(2a)]^c,
\qquad
\text{all new locality lengths}\leq C_\gamma a^{5/2}[\log(2a)]^c
\]

for sufficiently large \(a\), allowing harmless additional logarithms in selected cutoffs.

## Product trial and two spatial integrations by parts

For a vector density \(V\), a scalar density \(Q\), and a real separation profile \(f\), define

\[
\mathcal B_f[V,Q]
=\sum_{x,r}f_r\frac{\{V_{x+r},Q_x\}}2,
\qquad
\Delta_+f_r=f_{r+1}-f_r,
\qquad
\Delta_-f_r=f_r-f_{r-1}.
\]

The actual trial is \(\mathcal B=\mathcal B_f[S^g,q_a^g]\), formed from the full quasilocal densities. Discrete summation by parts in the scalar and vector gauge changes gives exactly

\[
\boxed{
\mathcal B_f[S^g,q_a^g]
=\mathcal B_f[S,q_a]
+\mathcal B_{\Delta_-f}[S,\chi]
-\mathcal B_{\Delta_+f}[b,q_a^g].
}
\tag{9}
\]

For example, the scalar correction has coefficient \(f_r-f_{r-1}\) after reindexing the term containing \(\chi_{x-1}\). Keeping \(q_a^g\) in the final term of (9) uses its uniform fiber bound and avoids estimating an unnecessary separate second-profile-derivative term.

Choose \(f\) equal to one on a plateau containing the effective support of every factor, with a margin of at least eight times the largest support length. Outside this plateau let it decrease smoothly on scale \(h^{-1}\). Such profiles can be chosen with

\[
\sum_rf_r^2\leq C(R+h^{-1}),
\qquad
\sum_r|\Delta_\pm f_r|^2\leq Ch,
\qquad 0\leq f_r\leq1,
\tag{10}
\]

where \(R\) is the largest truncation range. Every nonzero gradient lies outside the contact region.

For centered finite-range vector \(V\) and scalar \(Q\), product-trace factorization in that separated region gives

\[
\|\mathcal B_g[V,Q]\|_0^2
=\int\frac{dk}{2\pi}|\widehat g(k)|^2
\|V(k)\|_k^2\|Q(-k)\|_{-k}^2.
\tag{11}
\]

To justify this identity, expand the four-cluster Gram. A connected component cannot span the chosen gap. The direct vector-vector and scalar-scalar pairing remains; crossed vector-scalar pairings vanish by SU(2) orthogonality. The two factors within each separated product commute, so its anticommutator divided by two is the ordinary product. The same estimate with an absolute constant covers harmless shifts of the profile.

This factorization also shows that the two gauge corrections in (9) have zero overlap with the local physical current after truncation: that current cannot join both widely separated clusters, and an isolated centered cluster has zero trace. Thus the original contact (2), rather than a new large-range contact estimate for the gauged densities, controls the numerator.

## A sharp norm for the original charge product

The bounded anchored form of the scalar density avoids the generic cubic contact-range cost. Before reflection projection, at target rapidity \(a\), write

\[
q_{a,0}=\frac aD\boldsymbol\sigma_0\cdot\boldsymbol B_1,
\qquad D=2a^2,
\qquad \|q_{a,0}\|_{\rm op}\leq\frac34.
\]

The boundary algebra lies in \([1,\infty)\). Split the product \(\mathcal B_f[S,q_a]\) into positive separations, negative separations, and the contact at zero. For positive separations the density representative is

\[
V_+=\frac12\left\{\sum_{r>0}f_rS_r,q_{a,0}\right\}.
\]

Every term retains a nonidentity Pauli matrix at site zero. Its translates are therefore orthogonal in the tracial inner product, so its susceptibility norm equals its physical HS norm. Bounded left and right multiplication give

\[
\|V_+\|_0^2=\|V_+\|_2^2
\leq\|q_{a,0}\|_{\rm op}^2
\left\|\sum_{r>0}f_rS_r\right\|_2^2
\leq C\sum_{r>0}|f_r|^2.
\]

For negative separations, reanchor each product at its isolated physical spin. The equivalent zero-momentum density is

\[
V_-=S_0\sum_{d>0}f_{-d}q_{a,d}.
\]

It is again anchored at site zero. Distinct translates \(q_{a,d}\) are orthogonal in physical trace, because their leftmost Pauli factors occur at different sites. The isolated spin then gives

\[
\|V_-\|_0^2=\|V_-\|_2^2
=\frac{C_a}{4}\sum_{d>0}|f_{-d}|^2.
\]

The single contact is exactly

\[
\frac12\{S_0^z,q_{a,0}\}
=\frac a{2D}B_1^z.
\]

Its susceptibility norm squared is

\[
\frac{a^2}{4D^2}\frac{a^2-1/4}{3}(2D-1)
\leq C a^2.
\]

These identities hold for finite sums and extend by HS and susceptibility completion to square-summable profiles. Reflection changes \(f_r\) to \(f_{-r}\) and preserves the norm; taking the odd charge part therefore preserves the same estimate up to an absolute constant. The resulting bound for the original odd density is

\[
\boxed{
\|\mathcal B_f[S,q_a]\|_0^2
\leq C\left[\|f\|_{\ell^2}^2+a^2|f_0|^2\right].
}
\tag{11a}
\]

No localization radius appears in (11a). It uses the explicit bounded density and its first-site Pauli structure, and does not assert that multiplication by a general scalar contact density is bounded.

## Quantitative numerator, mass, and commutator

Let \(L=\log(1/z)\), and suppose \(a\) and \(h^{-1}\) grow at most polynomially in \(z^{-1}\). For a sufficiently large fixed cutoff constant the original charge range and the largest new range can be chosen as

\[
R_0=O(a^2L^2),
\qquad
R=O(a^{5/2}L^c),
\tag{12}
\]

where \(c\) is fixed. All range-tail errors may simultaneously be made smaller than any prescribed power of \(z\).

The original product is controlled by (11a), including the entire extended plateau. Its \(a^2\) contact term is smaller than the new scalar buffer cost \(R\). Equations (3), (4), (7)–(11a) therefore yield

\[
\boxed{
|(j,\mathcal B)_0|\geq c_0,
\qquad
\|\mathcal B\|_0^2
\leq C_\gamma\left[h^{-1}+a^{5/2}L^c+a^5L^ch\right].
}
\tag{13}
\]

Here \(c_0>0\) is independent of \(a,z,h\) in the selected regime. The first inequality follows from \(A_a\geq1/16\), (9), and the controlled tail error.

The exact full continuity equations give a profile-gradient commutator,

\[
\delta\mathcal B
=\sum_{x,r}\Delta_+f_r
\left[
\frac{\{j^g_{x+r},q^g_{a,x}\}}2
-\frac{\{S^g_{x+r+1},\kappa^g_{a,x}\}}2
\right].
\tag{14}
\]

Both terms are separated-cluster products. Their squared norms are bounded using (11), the momentum-uniform full-current estimates (3), (5), and the bounded density fibers (3), (7). A triangle inequality handles their cross term. Thus

\[
\boxed{\|\delta\mathcal B\|_0^2\leq C_\gamma a^{-\gamma}h.}
\tag{15}
\]

Truncation is used only to estimate the full trial and the exact full commutator (14). No truncated density is asserted to remain conserved. For clarity, the tail control is uniform: multiplying a range shell by a local factor costs its HS norm times the other factor's operator norm and at most a square root of their combined support length. Summing the profile or its gradients costs only powers of \(h^{-1},R\). The operator norms and range moments in (3)–(8) have polynomial growth, so these errors are polynomial prefactors times the exponential tail. Increasing the constant in (12) suppresses them below the right sides of (13), (15), and below the fixed contact. The same estimates show that the full product is in the susceptibility generator domain at each finite parameter choice.

## General positive-current-exponent criterion

The mechanism is not specific to \(\gamma<1/2\). Suppose two exact density gauges preserve a nonzero contact, have uniformly bounded density fibers, and have full-current squared fiber norms \(O(a^{-\gamma})\). Suppose their localized product estimates take the form

\[
\|\mathcal B\|_0^2
\leq C\left[h^{-1}+a^P L^c+a^U L^c h\right],
\qquad
\|\delta\mathcal B\|_0^2\leq Ca^{-\gamma}h,
\qquad |(j,\mathcal B)_0|\geq c_0>0.
\tag{16}
\]

The variational inequality for the positive resolvent is

\[
\widetilde G(z)
\geq\frac{z|(j,\mathcal B)_0|^2}
{z^2\|\mathcal B\|_0^2+\|\delta\mathcal B\|_0^2}.
\tag{17}
\]

Choose \(a\asymp z^{-\alpha}\) and \(h=za^{\gamma/2}\). The bulk mass and gradient terms are both of order \(za^{-\gamma/2}\). The remaining denominator ratios are bounded by

\[
z a^{P+\gamma/2}L^c,
\qquad
z^2a^{U+\gamma}L^c.
\]

Consequently every exponent

\[
\boxed{
0<p<\min\left\{
\frac{\gamma}{2P+\gamma},
\frac{\gamma}{U+\gamma}
\right\}
}
\tag{18}
\]

is obtained by taking \(\alpha=2p/\gamma\). Strict inequalities absorb all logarithmic losses and give
\(\widetilde G(z)\geq c_p a^{\gamma/2}\asymp z^{-p}\). In particular every positive full-current decay power gives some positive response lower power when the contact and gauge costs have finite polynomial degrees.

## Applying the criterion to XXX

Equations (12)–(15) give \(P=5/2\), \(U=5\), with logarithmic factors. For any fixed \(\gamma<1/2\), the two restrictions in (18) coincide and give

\[
0<p<\frac{\gamma}{5+\gamma}.
\]

Given any \(p<1/11\), choose \(\gamma<1/2\) close enough to \(1/2\) that this strict inequality holds. Then set

\[
a\asymp z^{-2p/\gamma},
\qquad h=za^{\gamma/2}\asymp z^{1-p},
\]

rounding \(a\), \(n_v\), \(A_v\), and \(N_s\) to their allowed finite values. The buffer-cost ratio obeys
\(z a^{5/2+\gamma/2}L^c\to0\), and the primitive-cost ratio
\(z^2a^{5+\gamma}L^c\) vanishes under the same strict exponent condition. Substitution in (17) proves (1).

## Endpoint with the explicit logarithmic loss

The locality estimates used above have one exponential tail with polynomial amplitude. Thus making every error polynomially small in \(z\) costs one factor \(L=\log(1/z)\) in the support buffer, when \(a\) is itself polynomial in \(z^{-1}\). No untracked sequence of logarithmic cutoffs is needed.

Use the optimized scalar iteration count and choose the vector count to match it:

\[
N_s\asymp n_v\asymp\left[\frac {a^2}{\log(2a)}\right]^{1/4},
\qquad
A_v^2\asymp n_v^4\log(2n_v)\asymp a^2.
\]

Equations (3)–(8), before replacing logarithms by arbitrarily small powers, give

\[
d_a:=\max\left\{
\sup_k\|j^g(k)\|_k^2,
\sup_k\|\kappa_a^g(k)\|_k^2\right\}
\leq C a^{-1/2}[\log(2a)]^{1/4},
\]

\[
H_b+H_\chi\leq C a^5[\log(2a)]^{1/2}.
\tag{18a}
\]

The vector primitive's squared fiber norm is only
\(O(a^5[\log(2a)]^{-1/2})\), so the scalar primitive controls the second line. The scalar and vector buffers have the same order and asymptotically dominate the original charge buffer. For \(\log a\asymp L\), they may be chosen with

\[
R\leq C a^{5/2}L^{3/4}.
\tag{18b}
\]

Indeed the scalar tail length is \(N_sa^2\), and its cutoff logarithm is \(O(L)\). The original charge requires \(O(a^2L^2)\), which is smaller than (18b) for the parameter choice below. Polynomially weighted tail norms change only the constant multiplying \(L\).

Set, up to allowed rounding,

\[
a\asymp z^{-4/11}L^{-5/22},
\qquad
h\asymp z\,a^{1/4}L^{-1/8}
\asymp z^{10/11}L^{-2/11}.
\tag{18c}
\]

Then the bulk mass \(z^2h^{-1}\), the gradient \(d_ah\), and the plateau mass \(z^2R\) are all bounded by a constant times

\[
z^{12/11}L^{2/11}.
\]

The primitive mass obeys the smaller bound

\[
z^2(H_b+H_\chi)h
\leq C z^{12/11}L^{-9/11}.
\]

The sharp original contact mass \(z^2a^2\) is smaller as well. Equations (13)–(17), with \(a^{-\gamma}\) replaced by the explicit \(d_a\), therefore prove (1a). The support plateau can be a fixed multiple of \(h^{-1}\); its finite constant contributes only to the variational constant.

## Consequence and limitation

The exact second-moment identity gives

\[
\int_0^\infty e^{-zt}M_2(t)\,dt
=\frac8{z^2}\widetilde G(z).
\]

Therefore the new result implies the Abel-weighted lower bound

\[
\boxed{
\int_0^\infty e^{-zt}M_2(t)\,dt
\geq8c_p z^{-2-p}
\qquad(0<p<1/11).
}
\tag{19}
\]

Equivalently, on the time scale \(T=z^{-1}\), its exponentially weighted average is at least a constant times \(T^{1+p}\). No pointwise-in-time lower bound is inferred from (19).

There is also a bound on every sufficiently late dyadic time window. The exact positive-kernel comparison in [the finite-window transport note](time-average-transport.md) gives

\[
\frac1T\int_T^{2T}M_2(t)\,dt
\geq c\,T\widetilde G(1/T).
\]

Combining it with (1a) yields

\[
\boxed{
\frac1T\int_T^{2T}M_2(t)\,dt
\geq c\,T^{12/11}(\log T)^{-2/11}
}
\tag{20}
\]

for all sufficiently large \(T\). This conclusion uses positivity of the current spectral measure, not positivity of the spatial correlation, and retains the time average.

The result is compatible with the independently obtained subballistic upper bounds and with the conjectured KPZ growth. It proves a genuine positive-power enhancement over finite diffusion in this Abel sense, while leaving a substantial gap to the proposed exponent and leaving the stationary profile unidentified.
