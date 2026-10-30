# Locality bounds for the slow scalar-current gauge

Date: 2026-10-29. Status: analytic quantitative bounds supporting the scalar-current construction, not independently reviewed. No numerical computation was performed.

The small full-current gauge in [the scalar-current tail calculation](scalar-current-tail.md) has bounded density and current operators, polynomial HS range moments, and a quantitatively controlled gauge primitive. This note records the bounds needed for a transport product trial; it does not evaluate that trial or the KPZ profile.

## Construction and current norm

Take $Q_a=aX_{a-1/2}(a)$, its canonical density $q_a$, and its full canonical current $\kappa_a$. Put $\Theta=\theta_{a,0}$ and

\[
q_{a,N}=\frac1N\sum_{m=0}^{N-1}\Theta^m(q_a),
\qquad
\kappa_{a,N}=\frac1N\sum_{m=0}^{N-1}\Theta^m(\kappa_a).
\tag{1}
\]

They obey the exact continuity equation and represent the same extensive charge. For $2\leq N\leq\sqrt a$, the full-current theorem is

\[
\boxed{
\sup_k\|\kappa_{a,N}(k)\|_k^2
\leq C\left[N^{-1}+\frac{N^3\log(2aN)}a\right].
}
\tag{2}
\]

Choose an integer $N=N(a)$ comparable to $(a/\log(2a))^{1/4}$ for sufficiently large $a$. Then

\[
\sup_k\|\kappa_{a,N}(k)\|_k^2
\leq C\left[\frac{\log(2a)}a\right]^{1/4}
\leq C_\gamma a^{-\gamma}
\qquad(0<\gamma<1/4).
\tag{3}
\]

The inequality is uniform over the whole momentum circle, not only at zero momentum.

## Operator and density-fiber bounds

The [bounded-density identity](operator-density-bound.md) gives $\|q_a\|_{\rm op}\leq3/4$ on the selected ray. The exact current expression is

\[
\kappa_{a,0}
=a^{-1}\boldsymbol j_0\cdot\boldsymbol B_{a,a;2}
+\frac1{2a}q_{a,1}.
\]

Since $\|B^\alpha\|\leq a-1/2$ and the physical bond current is bounded, $\|\kappa_a\|_{\rm op}\leq C$ with an absolute constant. Every $\Theta$ is a $*$-automorphism, so convex averaging proves

\[
\boxed{
\|q_{a,N}\|_{\rm op}\leq\frac34,
\qquad \|\kappa_{a,N}\|_{\rm op}\leq C.
}
\tag{4}
\]

Conditional-expectation finite-range truncations preserve these operator bounds.

The canonical density has a momentum-independent anchored norm $C_a=c_a/(4a^2)\leq1/4$, where $c_a=a^2-1/4$. Translation covariance makes $\Theta$ an isometry in every momentum fiber. Hence

\[
\boxed{\sup_k\|q_{a,N}(k)\|_k\leq\sqrt{C_a}\leq\frac12.}
\tag{5}
\]

At zero momentum the vector is exactly the original charge vector, rather than only bounded by it.

## Explicit primitive

Let $\chi_a$ be the centered fused-phase primitive for the target $(a,a)$ and outer label $(a,0)$ in [the gauge algebra note](two-carrier-gauge-algebra.md). With its one-site origin chosen consistently,

\[
\Theta(q_{a,x})-q_{a,x}=\chi_{a,x}-\chi_{a,x+1},
\qquad \|\chi_a\|_{\rm op}\leq2a.
\]

Define

\[
\overline\chi_{a,N}
=\frac1N\sum_{m=0}^{N-2}(N-1-m)\Theta^m(\chi_a).
\tag{6}
\]

Then $q_{a,N}-q_a$ is its spatial difference, and $\kappa_{a,N}-\kappa_a$ is its time derivative with the corresponding one-site shift. In particular,

\[
\boxed{\|\overline\chi_{a,N}\|_{\rm op}\leq Na.}
\tag{7}
\]

There is also a sharper fiber bound than one obtains by summing all range increments. The cut variable $\chi_a$ is an embedded centered matrix in the two independent auxiliary factors. Its spatial covariance is propagated by their two-row channel, with base rapidities $a$ and zero. The [composite absorption proof](composite-carrier-gap.md) applies with the minimum one-row gap $1/(16a^2)$ and gives

\[
\sum_{r\geq0}\|\mathcal E_{a,a}^r-P\|_{2\to2}
\leq Ca^2\log(2a).
\]

Since $\|\chi_a\|_2\leq2a$, absolute summation of its covariance gives

\[
\sup_k\|\chi_a(k)\|_k^2\leq Ca^4\log(2a).
\]

Isometry of the transformed fibers and the coefficient sum in (6) therefore imply

\[
\boxed{
\sup_k\|\overline\chi_{a,N}(k)\|_k
\leq CN a^2\sqrt{\log(2a)}.
}
\tag{8}
\]

The same bounds apply to finite linear combinations after the triangle inequality. They are norms of actual gauge primitives, not merely formal extensive charges.

## HS tail with a controlled composition length

For the original canonical density and current, the boundary representation gives

\[
\|q_a-\mathbb E_{[0,R]}q_a\|_2
+\|\kappa_a-\mathbb E_{[0,R]}\kappa_a\|_2
\leq Ce^{-R/(Ca^2)}.
\tag{9}
\]

The complete one-row absorption estimate in the composite-channel note says that applying $\Theta$ to a physical input supported before a cut, then allowing an additional buffer of $L$ sites, has error at most
$Ca^2e^{-L/(Ca^2)}$ times its $L^2$ norm. The constant is independent of the size of the spectator interval to the left of the cut.

Divide a total buffer $R$ into $m+1$ pieces. First truncate the original observable; then apply each of the $m$ transformations, truncating after one further piece. All intermediate maps are $L^2$ contractions, so the errors add. Average the resulting estimate over $m<N$. With enlarged absolute constants,

\[
\boxed{
\|q_{a,N}-\mathbb E_{[0,R]}q_{a,N}\|_2
+\|\kappa_{a,N}-\mathbb E_{[0,R]}\kappa_{a,N}\|_2
\leq CNa^2\exp\!\left[-\frac{R}{CNa^2}\right].
}
\tag{10}
\]

Small $R$ is covered by the uniform operator bounds. A fixed one-site enlargement accounts for the current origin.

The two-carrier primitive initially has the coarse bound
$Ca^7e^{-R/(Ca^2)}$ from the group-Fourier auxiliary estimate. The same buffered composition, together with (6), gives

\[
\boxed{
\|\overline\chi_{a,N}
-\mathbb E_{[0,R]}\overline\chi_{a,N}\|_2
\leq CNa^7\exp\!\left[-\frac{R}{CNa^2}\right],
\qquad N\leq\sqrt a.
}
\tag{11}
\]

The exponent seven is deliberately coarse. Its only role is to provide a polynomial prefactor and a common decay length.

## Range moments and convenient powers

Decompose each observable into increments of its finite-interval conditional expectations. For a bounded observable with tail bounded by $K e^{-R/L}$ and norm at most $A_0$, its range-$R$ increment is bounded in $L^2$ by a constant times
$\min(A_0,K e^{-R/L})$. Summing before and after the effective cutoff $L[1+\log(K/A_0)]$ gives, for each fixed integer $p\geq0$,

\[
\sum_R(R+1)^p\|X_R\|_2
\leq C_p A_0
\left[L\left(1+\log\frac{K}{A_0}\right)\right]^{p+1}.
\tag{12}
\]

The harmless cases $K<A_0$ are covered by replacing the logarithm with its positive part.

Put

\[
L_{a,N}^{\rm eff}=CNa^2\log(2a).
\]

Equations (4), (7), and (10)–(12) imply

\[
\boxed{
\sum_R(R+1)^p\bigl(\|q_{a,N;R}\|_2+
\|\kappa_{a,N;R}\|_2\bigr)
\leq C_p(L_{a,N}^{\rm eff})^{p+1},
}
\]

\[
\boxed{
\sum_R(R+1)^p\|\overline\chi_{a,N;R}\|_2
\leq C_pNa(L_{a,N}^{\rm eff})^{p+1}.
}
\tag{13}
\]

For the optimized $N$ in (3),

\[
L_{a,N}^{\rm eff}
\leq Ca^{9/4}[\log(2a)]^{3/4}
\leq Ca^{5/2}.
\]

Useful conservative pure-power consequences are therefore

\[
\boxed{
\|\overline\chi_{a,N}\|_{\rm op}\leq Ca^{5/4},
\qquad
\sup_k\|\overline\chi_{a,N}(k)\|_k\leq Ca^{5/2},
}
\tag{14}
\]

\[
\sum_R(R+1)^p
\bigl(\|q_{a,N;R}\|_2+\|\kappa_{a,N;R}\|_2\bigr)
\leq C_p a^{\frac52(p+1)},
\]

\[
\sum_R(R+1)^p\|\overline\chi_{a,N;R}\|_2
\leq C_p a^{\frac54+\frac52(p+1)}.
\tag{15}
\]

These are physical $L^2$ range bounds. Passing to susceptibility norm costs the usual additional square root of the support size; taking a microscopic commutator costs one further range factor. Both are already accommodated by choosing the corresponding moment in (13) or (15).

## Odd charge and contact normalization

Reflect the completed density gauge, rather than assuming the unprojected orbit cross Gram equals the odd-sector Gram. With site reflection $\mathsf R(S_x)=S_{-x}$, define

\[
q_{a,N,-}=\frac12(q_{a,N}-\mathsf Rq_{a,N}),
\qquad
\kappa_{a,N,-}
=\frac12(\kappa_{a,N}+\tau_1\mathsf R\kappa_{a,N}).
\tag{16}
\]

The one-site shift fixes the bond-current origin. These expressions obey the same continuity convention. Reflection exchanges $k$ and $-k$, and the shift contributes only a unit-modulus phase; therefore (2)–(5) and the norm bounds for the primitive remain valid with enlarged harmless constants. The physical support becomes two sided, with the same range scale.

The extensive charge is exactly $Q_{a,-}=(Q_{a,a}-Q_{a,-a})/2$. Its susceptibility satisfies $C_{a,-}\geq9/128$, while the original extensive current–magnetization contact overlap is unchanged by a density gauge. Thus the small full-current ratio in (3) is accompanied by a nonvanishing contact and charge norm.

The operator bounds in (4) control ordinary physical $L^2$ contact multiplication, including finite-range truncations. As elsewhere in this unit, translating and summing overlapping clusters can introduce additional multiplicities in the susceptibility quotient. Those must be retained in a product-trial estimate; they are not silently removed by the uniform operator norm. Equations (7)–(15) provide explicit primitive and locality bounds for that estimate.
