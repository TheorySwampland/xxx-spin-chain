# Rational source first jet

Date: 2026-11-15. Status: an exact finite-jet calculation for the compact-contour rational series, not independently reviewed. No dynamical simulation or numerical quadrature was performed.

The [contour theorem](rational-source-contour.md) fixes circles $|w|=c<1/2$, $|a|=\epsilon$, $|b|=\epsilon/2$, with $0<\epsilon<c$. All residues below use those circles and the coefficientwise rational master equation from [the determinant route](high-temperature-determinant-route.md). The [series convergence analysis](rational-series-convergence.md) supplies the corresponding all-order setting. The calculation does not presume identification of the summed endpoint series with the physical finite-Trotter source.

## Result

For the zero-separation generating series, its exact quadratic-time coefficient is

\[
\boxed{
[t^2]\mathscr Q_\kappa^{\rm rat}(0,t)
=\frac{\kappa+\kappa^{-1}-2}{16}.
}
\tag{1}
\]

In particular,

\[
\boxed{
[t^2]\left.\partial_\kappa^2\mathscr Q_\kappa^{\rm rat}(0,t)\right|_{\kappa=1}
=\frac18.
}
\tag{2}
\]

Equation (2) agrees with the microscopic current norm $\tau(j_0^2)=1/8$. No identification of generating functions or agreement of a separated spin-correlation jet follows from this single zero-separation source coefficient.

## Finite order cutoff

After factoring the two source determinants, the source-dependent algebraic part contains

\[
\frac{\Delta(a)^2\Delta(b)^2}{\prod_{i,j}(a_i-b_j)}
\]

times a holomorphic function in the source polydisk. For $L$ unshifted and $K$ shifted sources, including their contour differentials gives total small-radius degree

\[
D=L^2+K^2-LK.
\tag{3}
\]

At separation zero, the coefficient of $t^k$ can lower that degree by at most $k$, because the one-source energy has a simple pole. A coefficient with $D>k$ therefore vanishes: shrink all source radii by a common factor, retaining their ratio, and apply the contour-independence theorem.

At $k=2$, only $n=1$ and the $n=2$ sector $L=K=1$ can contribute. For $n\geq3$, the integer minimum of (3) is at least three; the pure $n=2$ sectors have $D=4$. The $n=0$ term has no time dependence. Thus the computation below retains every contributing order.

## One-variable contribution

Write

\[
E(w)=\frac1{2w(w-1)}.
\]

For $n=1$, the product of the rational product and both determinants is

\[
-\frac{\kappa-1}{(w-a)^2(w-a+1)}
\]

in the unshifted sector, and

\[
-\frac{\kappa(\kappa-1)}{(w-b-1)^2(w-b+1)}
\]

in the shifted sector. Their common explicit prefactor at $m=0$ is $\kappa^{-1}/2$. Expanding the phase to order two therefore gives

\[
[t^2]\mathscr Q^{(1)}_\kappa(0,t)
=\frac{\kappa-1}{4\kappa}I_0+\frac{\kappa-1}{4}I_1,
\tag{4}
\]

where

\[
I_0=\oint\frac{dw\,da}{(2\pi i)^2}
\frac{(E(a)-E(w))^2}{(w-a)^2(w-a+1)},
\]

\[
I_1=\oint\frac{dw\,db}{(2\pi i)^2}
\frac{(E(1+b)-E(w))^2}{(w-b-1)^2(w-b+1)}.
\tag{5}
\]

The source expansions are

\[
E(a)=-\frac1{2a}-\frac12+O(a),
\qquad
E(1+b)=\frac1{2b}-\frac12+O(b).
\]

The terms differentiating a kernel in the inner residue become total $w$ derivatives and integrate to zero. The remaining residues give

\[
I_0=\operatorname*{Res}_{w=0}
\frac{1/2+E(w)}{w^2(w+1)}=-1,
\]

\[
I_1=-\operatorname*{Res}_{w=0}
\frac{1/2+E(w)}{(w-1)^2(w+1)}=\frac12.
\tag{6}
\]

Hence

\[
\boxed{
[t^2]\mathscr Q^{(1)}_\kappa(0,t)
=\frac{\kappa^{-1}-1}{4}+\frac{\kappa-1}{8}.
}
\tag{7}
\]

Its second twist derivative alone is $1/2$, so the two-variable contribution is necessary even for this first nontrivial source coefficient.

## Two-variable contribution

Both mixed sector assignments give the same integral. Put $u=w_1$, $v=w_2$, $d=u-v$, and $P=(u-1)(v-1)$. With sources $(a,1+b)$, define

\[
\mathcal W(u,v)=g'(u)g(v)-g(u)g'(v),
\qquad
g(u)=\frac1{u(u^2-1)}.
\tag{8}
\]

The source factorization is

\[
P(w,z)\det R_\kappa
=-\kappa\frac{\mathcal N(a,b)}{b-a}\,
\frac{\det[g(w_j-q_k)]}{b-a},
\qquad
\mathcal N(a,b)=\prod_{j=1}^2(w_j-a-1)(w_j-b).
\tag{9}
\]

The second quotient in (9) is holomorphic and symmetric in $a,b$. At $a=b=0$ it equals $\mathcal W(u,v)$.

For any holomorphic factor $A(a,b)$, the two inner source residues at quadratic time reduce to

\[
\oint\frac{da\,db}{(2\pi i)^2}
\frac{A(a,b)}{b-a}
\big[E(a)+E(1+b)-E(u)-E(v)\big]^2
=\frac{A_a(0,0)-A_b(0,0)}4
+[1+E(u)+E(v)]A(0,0).
\tag{10}
\]

This follows by expanding $1/(b-a)$ in $|b|<|a|$. Only the source powers $a^{-2}$, $b^{-2}$, $(ab)^{-1}$, $a^{-1}$, and $b^{-1}$ can contribute.

Write $D_0$ and $D_2$ for the coefficients of $\kappa^0$ and $\kappa^2$ in $\det M_\kappa$. Its untwisted zero implies

\[
\det M_\kappa=(1-\kappa)(D_0-\kappa D_2).
\tag{11}
\]

At sources $(0,1)$,

\[
D_0=\frac{2d}{uv(1-d^2)},
\qquad
D_2=\frac{2d}{P(1-d^2)}.
\tag{12}
\]

Direct differentiation of the two-by-two determinant gives

\[
\frac{(\partial_{z_1}-\partial_{z_2})D_0}{D_0}
=\frac1u+\frac1v-1+\frac{2-uv}{P},
\]

\[
\frac{(\partial_{z_1}-\partial_{z_2})D_2}{D_2}
=\frac{u+v+1-uv}{uv}+\frac{1-uv}{P}.
\tag{13}
\]

Also $\mathcal N(0,0)=uvP$, and

\[
(\partial_a-\partial_b)\log\mathcal N\big|_{0,0}
=-2[E(u)+E(v)].
\]

The symmetric holomorphic quotient in (9) has zero derivative in the $\partial_a-\partial_b$ direction at the diagonal. Applying (10), with the two sector multiplicities and the prefactor $1/[2^2(2!)^2]$ retained, now gives

\[
[t^2]\mathscr Q^{(2)}_\kappa(0,t)
=\frac1{16}\big[(\kappa^{-1}-1)J_0+(\kappa-1)J_2\big],
\tag{14}
\]

\[
J_0=\frac12\oint\frac{du\,dv}{(2\pi i)^2}
\frac{d(2P+1)}{1-d^2}\,\mathcal W(u,v),
\]

\[
J_2=\frac12\oint\frac{du\,dv}{(2\pi i)^2}
\frac{d(2uv+1)}{1-d^2}\,\mathcal W(u,v).
\tag{15}
\]

These last integrals require no high-order residue expansion. If $F(u,v)$ is holomorphic on the product disk, integration by parts and $\operatorname{Res}_{u=0}g(u)=-1$ imply

\[
\oint\frac{du\,dv}{(2\pi i)^2}F(u,v)\mathcal W(u,v)
=-[(\partial_u-\partial_v)F](0,0).
\tag{16}
\]

The two rational functions in (15) have respective linear terms $3(u-v)$ and $u-v$, and their denominators stay nonzero because $2c<1$. Therefore

\[
J_0=-3,\qquad J_2=-1,
\]

\[
\boxed{
[t^2]\mathscr Q^{(2)}_\kappa(0,t)
=-\frac{3(\kappa^{-1}-1)+(\kappa-1)}{16}.
}
\tag{17}
\]

Adding (7) and (17) proves (1). The source-Hessian contributions are respectively $1/2$ and $-3/8$, giving (2).

## Microscopic comparison

The input Hamiltonian has current

\[
j_0=S_0^xS_1^y-S_0^yS_1^x.
\]

Product-trace factorization gives

\[
\tau(j_0^2)
=2\left(\frac14\right)^2=\frac18,
\tag{18}
\]

because the mixed terms contain $\tau(S^xS^y)=0$. The leading transfer variance across one cut is consequently $t^2/8$. This supplies an independent microscopic normalization with which (2) agrees, using the full infinite-temperature trace and unchanged time convention.

The comparison does not identify the rational $m=0$ generating function with a microscopic counting function. In particular, the separated spin coefficient at $m=1$ would require the source-Hessian coefficients at $m=0,1,2$ through the centered spatial difference. Only the first of those has been computed here. The result neither proves that spin-correlation jet nor supplies an all-order microscopic source identity or the long-time stationary profile.
