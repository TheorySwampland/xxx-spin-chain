# Scalar-charge contact of the difference current

Date: 2026-10-30. Status: exact finite-auxiliary contact and Fourier innovation identities, not independently reviewed. No numerical computation was performed. Symbolic polynomial simplification was used during exploration; the identities retained below have direct derivations.

The complete spin–scalar-charge contact of the normalized charge current has a simple exact expression in the mixed Racah kernel. It cancels the physical-current contact on auxiliary sizes much larger than the target size $a$. Consequently the difference current has finite contact capacity on the entire scalar transfer-charge family at every fixed $a$. This differs from the infinite capacity of the physical current.

The complete capacity is of order $\log a$ as $a$ grows. Its exact innovation tail beyond index $2a$ contributes only a bounded amount. An analytic finite-difference estimate bounds the remaining band by $O(\log a)$. None of these static statements is an upper bound on a current resolvent or an obstruction at a selected iteration scale.

## Complete contact and scalar current reciprocity

Use

\[
c_a=a^2-\frac14,
\qquad \gamma_a=\frac{4c_a}{3a^2},
\qquad K_a=\frac{Q_{a,0}}{2a^3\gamma_a},
\qquad D_a=H-K_a.
\]

The scalar test charge is $Q_{b,v}=bX_{b-1/2}(v)$, with density $q_{b,v}$. Define its complete contact with a spin current $J$ by

\[
A_J(Q_{b,v})
=\sum_{x,y}\tau\!\left(J_0^z\frac{\{S_x^z,q_{b,v;y}\}}2\right).
\tag{1}
\]

All labels are finite before taking the absolutely convergent spatial sums. This is a three-point susceptibility, not a current–carrier two-point overlap.

Let $I_{b|a}$ be the scalar continuity current of $Q_{b,v}$ under $K_a$, with
$\delta_{K_a}q_{b,v;x}=I_{b|a;x-1}-I_{b|a;x}$. In the magnetic product state $\omega_h\propto e^{2hM}$, the stationary first-spatial-moment identity gives

\[
(j_{K_a},q_{b,v})_h=(S^z,I_{b|a})_h
=\frac12\partial_h\omega_h(I_{b|a}).
\]

Differentiating once more at zero field therefore yields

\[
\boxed{A_{j_{K_a}}(Q_{b,v})
=\frac14\left.\partial_h^2\omega_h(I_{b|a})\right|_{h=0}.}
\tag{2}
\]

The reciprocity derivation is the continuous-time counterpart of [the discrete current–charge identity](residual-carrier-spectrum.md#A-discrete-current-charge-reciprocity-identity). Fixed-label exponential tails justify its first spatial moment and the two magnetic derivatives. Equivalently the differentiated identities may be proved at $h=0$ with polynomially weighted range sums; no uniform field window as $a,b$ grow is assumed.

## Fused-phase evaluation

Let

\[
P_{ab}(v)=iR_{ab}(v)^\dagger\partial_vR_{ab}(v)
=2\sum_J\left[\sum_{u=J+1}^{a+b-1}
\frac{u}{v^2+u^2}\right]P_J.
\tag{3}
\]

The [fused-phase density gauge](two-carrier-current-gauge.md#exact-fused-phase-primitive) is

\[
\theta_{a,\lambda}(q_{b,v;x})-q_{b,v;x}
=\chi_x-\chi_{x+1},
\qquad
\chi_x=b\,\iota_{ba,x}(P_{ba}(v-\lambda)).
\]

Differentiate in $\lambda$ at zero, use
$\partial_\lambda\theta_{a,\lambda}=-(1/a)\delta_{Q_{a,\lambda}}\theta_{a,\lambda}$,
and apply $\theta_{a,0}^{-1}$. The scalar current can be chosen as

\[
I_{b|a;x}=-\frac1{2a^2\gamma_a}
\theta_{a,0}^{-1}(\partial_\lambda\chi_{x+1}|_0).
\]

The sequential auxiliary factors have product Gibbs state
$\rho_{a,h}\otimes\rho_{b,h}$, with $\rho_{a,h}\propto e^{2hA^z}$. Their law is independent of the two rapidities. Taking expectation therefore gives

\[
\omega_h(I_{b|a})
=\frac{b}{2a^2\gamma_a}\partial_v
\operatorname{tr}_{a,b}\!\left[
\rho_{a,h}\rho_{b,h}P_{ab}(v)\right].
\tag{4}
\]

State-independent scalar subtractions from $\chi$ disappear from the magnetic second derivative.

Write $\Omega=\boldsymbol A\cdot\boldsymbol B$ and
$\boldsymbol J=\boldsymbol A+\boldsymbol B$. Rotational invariance gives

\[
\left.\partial_h^2\operatorname{tr}(\rho_{a,h}\rho_{b,h}P)\right|_0
=\frac43\left[\operatorname{tr}(J^2P)
-(c_a+c_b)\operatorname{tr}P\right]
=\frac83\operatorname{tr}(\Omega P).
\tag{5}
\]

For $d=|a-b|$, $s=a+b$, and every allowed edge $u=d+1,\ldots,s-1$, the elementary finite sum is

\[
\sum_{J=d}^{u-1}(2J+1)\frac{J(J+1)-c_a-c_b}{2}
=-\frac14(u^2-d^2)(s^2-u^2).
\tag{6}
\]

Insert (6) into (3) and exchange the two finite sums. Comparing with [the exact Racah kernel](mixed-spin-kernel.md) proves

\[
\boxed{\operatorname{tr}_{a,b}(\Omega P_{ab}(v))
=-\frac12\kappa_{ab}(v).}
\tag{7}
\]

Combining (2), (4), (5), and (7),

\[
\boxed{
A_{j_{K_a}}(Q_{b,v})
=-\frac{b\kappa_{ab}'(v)}{6a^2\gamma_a}
=-\frac{b\kappa_{ab}'(v)}{8c_a}.
}
\tag{8}
\]

At $a=1$, $\kappa_{1b}(v)=c_b/(b^2+v^2)$, so (8) reduces exactly to
$A_{j_H}(Q_{b,v})=bc_bv/[3(b^2+v^2)^2]$. This checks the normalization and orientation.

## Exact cancellation and a retained comparable-size contact

Let $\rho$ have the positive first-site spectral distribution of the Racah Jacobi matrix. Then

\[
\kappa_{ab}'(v)=-\frac83c_ac_bv\,
\mathbb E_{ab}(v^2+\rho^2)^{-2}.
\]

Thus

\[
\boxed{
A_{j_{D_a}}(Q_{b,v})
=\frac{bc_bv}{3}\left[
\frac1{(b^2+v^2)^2}
-\mathbb E_{ab}\frac1{(v^2+\rho^2)^2}
\right].
}
\tag{9}
\]

For $b\geq2a$, the exact Racah moments in [the mixed-current cancellation](mixed-current-cancellation.md#A-positive-spectral-expansion-with-a-canceled-first-moment) give

\[
|A_{j_{D_a}}(Q_{b,v})|
\leq C\frac{a^2-1}{b^2+v^2}
\frac{bc_b|v|}{3(b^2+v^2)^2}.
\tag{10}
\]

The large-$b$ contact therefore decays after the corrected normalization.

There is also a uniform nonzero contact on a comparable-size interval. If $1\leq b\leq a/4$ and $v=b$, every Racah node obeys $\rho\geq a-b+1$. Hence

\[
0\leq\frac{A_{j_{K_a}}(Q_{b,b})}{A_{j_H}(Q_{b,b})}
=4b^4\mathbb E_{ab}(b^2+\rho^2)^{-2}
\leq\frac{4b^4}{(a-b)^4}\leq\frac4{81}.
\]

Since $A_{j_H}(Q_{b,b})\geq1/16$,

\[
\boxed{
A_{j_{D_a}}(Q_{b,b})\geq\frac{77}{1296}
\qquad(1\leq b\leq a/4).
}
\tag{11}
\]

In particular $b\in[a/8,a/4]$ retains a fixed positive contact. This can be used with an independently controlled scalar current at that auxiliary scale.

## Fourier contact and the exact innovation tail

Use the rescaled scalar family
$Y_b(v)=(b^2+v^2)X_{b-1/2}(v)$, whose Gram is $\kappa_{bc}(v-w)$. Let $q>0$ be the Fourier variable conjugate to the rapidity $v$, and write
$\widehat\kappa_{ab}(q)=\pi K_{ab}(q)$. It is not physical momentum.

Label the target auxiliary size by $b=(n+1)/2$, set $x=e^{-q}$, and retain the exact innovation coefficients and positive innovation norm from [the static capacity calculation](static-charge-capacity.md#exact-auxiliary-spin-orthogonalization):

\[
D_n=n(n+1)-(n-1)(n-2)x,\qquad E_n=D_n+2(n+1),
\]

\[
p_n=\frac{2n^2\sqrt x[(n+2)-(n-2)x]}{(n+1)D_n},
\qquad r_n=\frac{(n-1)xD_{n+1}}{(n+1)D_n},
\]

\[
\widetilde K_n=\frac{n^2}{(n+1)^2}x\frac{D_{n+1}}{D_n},
\qquad
w_{H,n}=\frac{nE_n}{2(n+1)D_n}x^{(n+1)/2}.
\tag{12}
\]

The first innovation is interpreted as $Z_1=Y_1$. For $n\geq2$, write
$\mathcal I_nf_n=f_n-p_nf_{n-1}+r_nf_{n-2}$, with the absent index zero omitted.

Equation (8) gives the reduced Fourier contact vector

\[
v_{K_a,n}(q)=\frac3{8c_a}
\left(b^2-\partial_q^2\right)[qK_{ab}(q)],
\qquad v_{H,n}=c_b e^{-bq},
\tag{13}
\]

where the actual transforms are $-i\pi v/3$. Put
$w_{D_a,n}=\mathcal I_n(v_H-v_{K_a})$.

Define the finite exponential polynomial

\[
F_a(q)=\sum_{\ell=1}^{2a-1}\ell(2a-\ell)e^{(a-\ell)q}.
\tag{14}
\]

It has the elementary closed form

\[
F_a(q)=\operatorname{csch}^2(q/2)
\left[a\cosh(aq)-\frac12\coth(q/2)\sinh(aq)\right],
\]

and satisfies

\[
F_a''+2\coth(q/2)F_a'-(a^2-1)F_a=0.
\tag{15}
\]

For $b\geq a$, the kernel is exactly

\[
K_{ab}(q)=\frac{e^{-bq}}a
\left[bF_a-F_a'+\frac{F_a''-a^2F_a}{4b}\right].
\tag{16}
\]

Applying (12) to (13), using (15), gives

\[
\boxed{
w_{D_a,n}(q)=[1-R_a(q)]w_{H,n}(q),
\qquad
R_a(q)=\frac{3[F_a(q)+qF_a'(q)]}{4ac_a},
\qquad n\geq2a+1.
}
\tag{17}
\]

The threshold ensures that all three auxiliary sizes entering the innovation satisfy $b,b-1/2,b-1\geq a$.

For completeness, the cancellation in (17) can be checked with only four monomials. Factor $e^{-bq}$ out of the innovation, and let $d_j$ be its action on $b^j$, for $j=-1,0,1,2$. Direct substitution of $p_n,r_n$ gives

\[
d_1=\frac{1-x}{(n+1)D_n},\qquad
d_0=-2\coth(q/2)d_1,\qquad d_{-1}=4d_1,
\]

\[
e^{-bq}(d_2-d_0/4)=w_{H,n}.
\tag{18}
\]

After applying $(b^2-\partial_q^2)$ to $q$ times (16), the coefficient of $b^2$ is $2(F_a+qF_a')/a$. The combination of the other three coefficients multiplying $d_1$ vanishes by (15) and its first two derivatives. This proves (17), without a continuum approximation or a large-spin expansion.

## Finiteness of the complete scalar capacity

Let

\[
\mathcal C_D(a)
=\sup_Q\frac{|A_{j_{D_a}}(Q)|^2}{\|Q\|_0^2},
\tag{19}
\]

where $Q$ ranges over all finite real linear combinations of admissible scalar transfer charges with arbitrary finite auxiliary sizes and real rapidities. Fourier optimization and the innovation factorization give the exact expression

\[
\boxed{
\mathcal C_D(a)=\frac19\int_0^\infty
\sum_{n\geq1}\frac{|w_{D_a,n}(q)|^2}{\widetilde K_n(q)}\,dq.
}
\tag{20}
\]

The identification with the finite-charge supremum uses the compact Fourier cutoff and Riemann-sum approximation already justified in the static capacity note. Real odd rapidity smearings suffice.

The normalized polynomial $F_a(q)/F_a(0)$ is the moment-generating function of a symmetric probability distribution supported on $[-a+1,a-1]$, and
$F_a(0)=4ac_a/3$. Therefore $R_a(0)=1$, $R_a'(0)=0$, and

\[
\boxed{|1-R_a(q)|\leq C a^2q^2e^{(a-1)q}\qquad(q\geq0).}
\tag{21}
\]

The innovation ratio in (12) satisfies

\[
\frac{|w_{H,n}(q)|^2}{\widetilde K_n(q)}
=\frac14e^{-nq}\frac{E_n^2}{D_nD_{n+1}}
\leq Ce^{-nq}
\tag{22}
\]

uniformly in $n,q$. For $n\geq4a$, equations (17), (21), and (22) imply

\[
\frac19\int_0^\infty
\frac{|w_{D_a,n}|^2}{\widetilde K_n}\,dq
\leq\frac{Ca^4}{n^5}.
\]

Consequently

\[
\boxed{
\frac19\int_0^\infty
\sum_{n\geq\lceil4a\rceil}
\frac{|w_{D_a,n}|^2}{\widetilde K_n}\,dq\leq C.
}
\tag{23}
\]

The remaining finitely many innovations have finite integrals at each fixed $a$. At $q=0$, their numerators are finite and $\widetilde K_n(0)>0$. At infinity, the finite Racah expansion in (13) is a sum of terms $(\alpha+\beta q)e^{-uq}$ with $u\geq1$. The innovation coefficients only add decaying phases; meanwhile $\widetilde K_n\geq e^{-q}/4$. This proves integrability. Thus

\[
\boxed{\mathcal C_D(a)<\infty\quad\text{for every fixed finite }a.}
\tag{24}
\]

Conversely choose the dyadic tower $b=1,2,4,\ldots\leq a/4$, at $v=b$, and take its reflection-odd sum $Q$. Equation (11) gives $A_{j_{D_a}}(Q)\geq cN$, while the established Gram estimate gives $\|Q\|_0^2\leq5N/4$. Hence

\[
\boxed{\mathcal C_D(a)\geq c\log a\qquad(a\text{ sufficiently large}).}
\tag{25}
\]

## The complete logarithmic upper bound

First strengthen (23) to the entire tail in (17). The positive sum (14) gives

\[
|R_a(q)|\leq
\frac{C(1+aq)e^{(a-1)q}}{a^2(1-e^{-q})^2}.
\tag{26}
\]

Indeed $F_a\leq2ae^{aq}\sum_{\ell\geq1}\ell e^{-\ell q}$, $|F_a'|\leq aF_a$, and $F_a(0)\asymp a^3$. For $0<q\leq a^{-1}$, use (21). For $a^{-1}\leq q\leq1$, (26) becomes $|R_a|\leq Ce^{(a-1)q}/(aq)$. For $q\geq1$ it is at most $C(q/a)e^{(a-1)q}$. Sum the bound (22) over $n\geq2a+1$ before integrating. The three ranges contribute, respectively, at most constants times

\[
a^4\int_0^{1/a}q^3\,dq,
\qquad
1+\frac1{a^2}\int_{1/a}^1q^{-3}\,dq,
\qquad
\frac1{a^2}\int_1^\infty q^2e^{-3q}\,dq.
\]

The extra $1$ in the middle expression bounds the physical-current term in $|1-R_a|^2\leq2+2|R_a|^2$. Therefore

\[
\boxed{
\frac19\int_0^\infty\sum_{n\geq2a+1}
\frac{|w_{D_a,n}(q)|^2}{\widetilde K_n(q)}\,dq\leq C.
}
\tag{27}
\]

It remains to bound the normalized charge-current contact on $n\leq2a$. Put
$u_a(b,q)=v_{K_a,n}(q)$, $b=(n+1)/2$. The following estimates are sufficient:

\[
\boxed{
\int_0^\infty e^q|\mathcal I_nu_a(b,q)|^2\,dq
\leq
\begin{cases}
C/a,&b\leq a/2,\\
C/(1+a-b),&a/2<b\leq a,\\
C,&b=a+1/2.
\end{cases}}
\tag{28}
\]

The constants are absolute. The derivation below uses the continuous analytic interpolation in $b$ supplied by the closed formula for $F_b$; it does not interpolate a physical auxiliary-spin representation.

For $b\leq a$, symmetry of (16) gives

\[
K_{ab}(q)=\frac{e^{-aq}}{ab}
\left[c_aF_b-(a+\tfrac12\coth(q/2))F_b'\right].
\tag{29}
\]

Let $c=\coth(q/2)$, $d=a-b$, $s=a+b$, and
$P_t(c)=3c^3+6tc^2+4t^2c-2c-2t$. Substituting the closed form for $F_b$ yields the useful exact gap representation

\[
\boxed{
K_{ab}(q)=\frac{c^2-1}{2}
\left\{
e^{-dq}\left[d+\frac c2-\frac{P_d(c)}{8ab}\right]
+e^{-sq}\left[s+\frac c2+\frac{P_s(c)}{8ab}\right]
\right\}.
}
\tag{30}
\]

Here all apparent singularities at $q=0$ are removable in the full expression. The interpolation (29) also agrees with the actual kernel at $b=a+1/2$: extending its finite sum adds only the node $\rho=1/2$, whose factor $\rho^2-(a-b)^2$ vanishes.

Fix a sufficiently small absolute $c_0>0$. For $0<q\leq c_0/a$, the removable Taylor expansion of (29) gives

\[
|\partial_b^r u_a(b,q)|\leq Cb^{2-r},\qquad r=0,1,2,
\qquad1\leq b\leq a+1/2.
\tag{31}
\]

One direct uniform justification is to allow $b$ a complex perturbation of size at most $b/4$. For $|q|\leq4c_0/a$, the formula (14) extended by its hyperbolic expression obeys $|F_b|\leq Cb^3$ and $|F_b'|\leq Cb^5|q|$. Equation (29) then gives $|K_{ab}|\leq Cab^2$. Cauchy estimates in $q$ applied to $qK_{ab}$ show $|u_a|\leq Cb^2$; Cauchy estimates in $b$ give (31). The constants remain uniform because the complex perturbation stays away from $b=0$ and $|bq|$ stays bounded.

For $q\geq c_0/a$ and $b\leq a/2$, differentiating (29), or using Cauchy estimates on a $b$-disk of radius a fixed multiple of $\min(b,q^{-1})$, gives

\[
|\partial_b^r u_a(b,q)|
\leq Cb^{2-r}(1+aq)^M
e^{-(a-b+1)q},\qquad r=0,1,2,
\tag{32}
\]

with one fixed integer $M$. To check the bound without any large-parameter norm conversion, the hyperbolic expression gives $|\partial_q^jF_b|\leq C_jb^{3+j}e^{(b-1)q}$ for the finitely many derivatives needed here. Since $\coth(q/2)\leq C(1+q^{-1})$ and $q^{-1}\leq a/c_0$, (29) gives $|\partial_q^jK_{ab}|\leq C_ja^{j+1}b^2e^{-(a-b+1)q}$. Applying (13) and the stated $b$-disk estimate proves (32); powers of $1+bq$ can be included in $(1+aq)^M$.

For $a/2\leq b\leq a$, $q\geq c_0/a$, use (30). On $q\leq1$, its derivatives satisfy

\[
|\partial_b^r u_a(b,q)|
\leq Cq^{r-2}(1+dq)^M e^{-(d+1)q},
\qquad r=0,1,2.
\tag{33}
\]

The same estimate for $q\geq1$ holds after multiplying its right side by $(1+q)^M$. Here $ab\asymp a^2$, $c^2-1\leq Cq^{-2}$, and each $q$ derivative of the first term in (30) costs at most $C(d+q^{-1})$. The factor $(b^2-\partial_q^2)/c_a$ in (13) is bounded on this scale because $d+q^{-1}\leq C_{c_0}a$. The second term in (30) is bounded by the same envelope: its extra factors of $sq$ are absorbed by $e^{-(s-d)q}$, with $s-d=2b\geq a$. Cauchy estimates on a $b$-disk of radius $\eta/q$, for small fixed $\eta$, give the powers $q^r$; that disk remains comparable with $a$, and changes the exponential envelope only by a fixed factor. For $q\geq1$, use $c^2-1\leq Ce^{-q}$ instead. The argument remains valid on the slightly enlarged interval $a/4\leq b\leq a+1/2$, so it also controls the shifts entering an innovation with $b>a/2$. This proves (33) and its large-$q$ version, with the crossing case's large-$q$ refinement treated below.

To convert these derivative bounds into (28), write $z=e^{-q/2}$ and define $\Delta_zf(b)=f(b)-zf(b-1/2)$. The exact coefficients in (12) have the decomposition

\[
\mathcal I_nu
=\Delta_z^2u+\epsilon_nz\Delta_zu(b-1/2)
-\delta_nz^2u(b-1),
\]

\[
\epsilon_n=\frac{2[n+(n-2)x]}{(n+1)D_n},
\qquad\delta_n=\frac{2(1+x)}{(n+1)D_n}.
\tag{34}
\]

For $n\geq2$,
$|\epsilon_n|\leq C/[n(1+n(1-x))]$ and
$\delta_n\leq C/[n^2(1+n(1-x))]$.
Also $\Delta_z$ is the integral of $\partial_b+q$ over a half-unit interval with a contractive exponential weight; its square has the corresponding double-integral representation. Equation (31) consequently bounds $|\mathcal I_nu|$ by a constant on $q\leq c_0/a$. For $b\leq a/2$, (32) bounds it by $C(1+aq)^{M+2}e^{-(a-b+1)q}$, whose squared $e^q$-weighted integral is $O(a^{-1})$. For $a/2<b\leq a$, equations (33)–(34) bound it by

\[
C(1+q)^{M+2}(1+dq)^{M+2}e^{-(d+1)q},
\]

whose squared $e^q$-weighted integral is $O((1+d)^{-1})$. The first two innovations obey the same estimate directly from (31)–(32), using $Y_0=0$ for the absent term.

At the single crossing index $n=2a$, use the interpolation (29) for $q\leq1$; the preceding bound applies with $d=-1/2$. For $q\geq1$, return to the finite Racah sum. The three contact vectors in this innovation have smallest exponents $3/2,1,3/2$, respectively. Since $p_n=O(e^{-q/2})$ and $r_n=O(e^{-q})$, their combination is bounded by $C(1+q)^M e^{-3q/2}$, uniformly in $a$. This proves the last line of (28). All finitely many $a<8$ can be included by increasing the same absolute constant, using the finite-parameter formulas.

Since $\widetilde K_n\geq e^{-q}/4$, summing (28) gives

\[
\frac19\int_0^\infty\sum_{n\leq2a}
\frac{|w_{K_a,n}|^2}{\widetilde K_n}\,dq
\leq C\log(2a).
\tag{35}
\]

The physical-current head has the same logarithmic upper bound by the exact capacity formula in the static capacity note. Combine $|w_D|^2\leq2|w_H|^2+2|w_K|^2$ on the head with (27) on the tail. Together with (25), this proves

\[
\boxed{
c\log a\leq\mathcal C_D(a)\leq C\log(2a)
\qquad(a\text{ sufficiently large}).
}
\tag{36}
\]

## Scope for the selected iteration scale

The scalar-contact obstruction for the physical current cannot simply be carried to arbitrarily large auxiliary cutoff at fixed $a$: (24) proves that its complete linear transfer-charge contact capacity is finite. The exact tail cancellation (17) identifies the mechanism, while (11) shows that charges with auxiliary sizes comparable with a smaller fixed fraction of $a$ still have a nonzero contact.

The logarithmic upper bound limits the static contact optimization on this complete linear transfer-charge family. It does not prove a Fejér upper bound, and the logarithmic lower size does not prove that a current average fails to be $o(\delta^2)$ at a specified iteration count. An optimized product trial also depends on the actual discrete scalar-current Gram and on the separation-profile cost; replacing those by the general bounded-current map can discard useful small velocities. The selected-scale spectral mass and those optimized current costs remain separate questions.
