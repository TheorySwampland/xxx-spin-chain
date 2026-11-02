# A constructive rank-one bond normal form and its adjacent-bond remainder

Date: 2026-11-01. Status: analytic local normal-form construction and explicit three-site diagnostic, not independently reviewed. No numerical computation was performed.

On the full global-rank-one sector of a single pair, the second-order differential correction from [the exact bond expansion](second-order-bond-liouvillian.md) is a commutator with the classical generator. The calibrated correction is also such a commutator. The construction below supplies an explicit third-order differential operator, including the longitudinal zero-frequency branch. It is valid on compact subsets of the noncollinear region $0<u=|n+m|^2<4$.

This is a two-spin result. A globally rank-one source on a chain can have arbitrary ranks on a given local pair. Moreover, even after extending a pair normal form to the required local sectors, summing the pair gauges generates adjacent-bond commutators. A direct three-site calculation below exhibits a nonzero mixed action of the actual calibrated correction. That action does not exclude a more general global normal form.

## The exact rank-one gap identity

Use the exact harmonic conventions of [the second-order bond calculation](second-order-bond-liouvillian.md#exact-harmonic-convention), and write $\varepsilon=a^{-1}$. On the quantum operator Hilbert space,

\[
K_{a,\pm}=B_a\pm\varepsilon T_a,\qquad [B_a,T_a]=0.
\]

A global-rank-one operator connects physical total-spin sectors $J,J'$ with $|J-J'|\leq1$. On a block connecting $J$ and $J+1$, put $r=J+1$. The eigenvalues of $B_a$ and $T_a$ are respectively $r^2/a^2$ and $\pm r/a$. On a diagonal block $T_a=0$. The exact energy gap is $2H_{J+1}-2H_J=2/r$. Therefore the actual accelerated bond satisfies, on the entire rank-one operator sector,

\[
\boxed{
T_a^3=B_aT_a,\qquad
\mathscr L_a=-2i B_a^{-1}T_a.
}
\tag{1}
\]

The inverse is used on the nonzero-$T_a$ blocks and the expression is zero on the diagonal blocks. These identities retain every rank-one multiplicity. They are not a compression to the two bare spin vectors.

On the classical rank-one sector, let

\[
u=2+2n\cdot m,\qquad
T=J_n\cdot m+n\cdot J_m,\qquad
\mathscr L_0=-2iu^{-1}T.
\]

The exact expansion gives

\[
B_a=u+\varepsilon^2B_2+O(\varepsilon^4),\qquad
T_a=T+\varepsilon^2T_2+O(\varepsilon^4).
\tag{2}
\]

Here $B_2,T_2$ are the actual operators in equation (9) of the [bond expansion](second-order-bond-liouvillian.md#exact-central-difference-representation). In particular

\[
[u,T_2]+[B_2,T]=0.
\tag{3}
\]

Equation (1) also gives $T^3=uT$ and its order-$\varepsilon^2$ coefficient. The harmonic-number correction and cubic central-difference term in the general formula for $\mathscr L_2$ cancel on this sector. Consequently

\[
\boxed{
\mathscr L_2=-2i\left[u^{-1}T_2-u^{-1}B_2u^{-1}T\right].
}
\tag{4}
\]

## A radial eigenframe with all three branches

Work on a compact interval $I\Subset(0,4)$. Define

\[
e_0=\frac{n+m}{\sqrt u},\qquad
e_1=\frac{n-m}{\sqrt{4-u}},\qquad
e_2=\frac{2(n\times m)}{\sqrt{u(4-u)}},
\]

\[
e_\pm=\frac{e_1\pm i e_2}{\sqrt2}.
\tag{5}
\]

Every smooth rotation-covariant vector on the regular pair is a linear combination of these three vectors with coefficients depending on $u$. This represents the full two-spin rank-one sector on this patch. In the order $(e_0,e_+,e_-)$,

\[
\boxed{
T=\operatorname{diag}(0,\sqrt u,-\sqrt u)=:\operatorname{diag}(\lambda_0,\lambda_+,\lambda_-).
}
\tag{6}
\]

Let $R=\partial_u$ act on the coefficient functions in this moving frame. Thus $Re_j=0$ by definition; $R$ is not differentiation of the displayed Cartesian formulas while keeping $n$ or $m$ fixed. Product spherical measure induces a constant multiple of $du$ on these coefficient norms, so $R^*=-R$ on compactly supported coefficients in $I$.

For an explicit implementation, $B_2$ in this frame is

\[
\boxed{B_2=p(u)R^2+p'(u)R+b(u),\qquad p(u)=\frac{u^2(4-u)}4,}
\tag{7}
\]

where

\[
b(u)=
\begin{pmatrix}
\frac14-\frac{5u}{16}&0&0\\
0&\beta(u)&\frac{4-u}{32}\\
0&\frac{4-u}{32}&\beta(u)
\end{pmatrix},
\qquad
\beta(u)=\frac38-\frac{9u}{32}-\frac{u}{4(4-u)}.
\tag{8}
\]

One way to check (7)–(8) is to use $B_2=-\{\Lambda_n+\Lambda_m,u\}/16$ on rank one. In the real frame $(e_0,e_1,e_2)$, the angular parts of $\Lambda_n+\Lambda_m$ are diagonal with entries

\[
\frac2u+\frac12,\qquad
\frac12+\frac2{4-u},\qquad
\frac2u+\frac2{4-u},
\]

and its radial part is $-2u(4-u)R^2+(4u-8)R$. Substitution gives (7)–(8). This also verifies directly that $B_2$ is formally selfadjoint with the stated coefficient measure.

## The actual differential gauge

Define the following third-order differential operator, with every coefficient written to the left of $R$:

\[
K_{\rm raw}=-b(u)R-\frac{p'(u)}2R^2-\frac{p(u)}3R^3,
\qquad
K_B=\frac{K_{\rm raw}-K_{\rm raw}^*}{2}.
\tag{9}
\]

Since $[u,R]=-1$, equation (7) implies

\[
\boxed{[u,K_B]=B_2.}
\tag{10}
\]

Antisymmetrization preserves this identity because $B_2$ is selfadjoint. Thus (9) specifies an actual formally skew-adjoint operator; it is not an assumption that a radial homological equation can be solved.

Transform the explicit $T_2$ from the bond expansion into the same frame, and set

\[
Z=T_2-[T,K_B].
\tag{11}
\]

Equations (3) and (10) give $[u,Z]=0$. A differential operator in one scalar coordinate that commutes with its coordinate multiplication has order zero. Hence $Z$ is a smooth $3\times3$ matrix function on $I$, even though the two terms in (11) individually can have order three. It is selfadjoint because $T_2$ is selfadjoint and $K_B$ is skew-adjoint.

Conjugate the two formal expansions in (2) by $I+\varepsilon^2K_B$. Their order-$\varepsilon^2$ parts become $B_a'=u$ and $T_a'=T+\varepsilon^2Z$. The exact cubic identity in (1) then yields

\[
T^2Z+TZT+ZT^2=uZ.
\tag{12}
\]

Its matrix entries satisfy

\[
(\lambda_i^2+\lambda_i\lambda_j+\lambda_j^2-u)Z_{ij}=0.
\]

For $i=j=0$ the coefficient is $-u$, and for $i=j=\pm$ it is $2u$. Thus every diagonal entry vanishes, including the longitudinal zero branch. The remaining entries are removed by the explicitly defined multiplication matrix

\[
\boxed{
(K_T)_{ij}=\frac{Z_{ij}}{\lambda_i-\lambda_j}\quad(i\ne j),
\qquad (K_T)_{ii}=0.
}
\tag{13}
\]

All denominators are nonzero on $I$. This matrix is skew-adjoint and obeys $[T,K_T]=Z$, while $[u,K_T]=0$. Therefore

\[
\boxed{
K_2=K_B+K_T,
\qquad [u,K_2]=B_2,
\qquad [T,K_2]=T_2.
}
\tag{14}
\]

Equations (8)–(13), together with the explicit local formula for $T_2$, completely specify $K_2$. Its order is at most three. All of its coefficients and every fixed number of their derivatives are bounded on each fixed compact $I$.

Substitution in (4) proves the constructive normal form

\[
\boxed{\mathscr L_2=[\mathscr L_0,K_2]}
\tag{15}
\]

on $C_c^\infty(I)$ in the full pair rank-one sector. For the calibrated correction $\mathscr C_2=\mathscr L_2-\mathscr L_0/8$, define

\[
K_{\rm clock}=\frac u4R+\frac18I.
\]

The constant term makes this operator formally skew-adjoint. Since $\mathscr L_0$ is diagonal with its two nonzero eigenvalues proportional to $u^{-1/2}$,

\[
[\mathscr L_0,K_{\rm clock}]=\frac18\mathscr L_0.
\]

Consequently the calibrated normal form is also a pure commutator:

\[
\boxed{
\mathscr C_2=[\mathscr L_0,\widehat K_2],
\qquad \widehat K_2=K_2-K_{\rm clock}.
}
\tag{16}
\]

Formal skew-adjointness on compactly supported regular coefficients does not assert essential skew-adjointness, existence of a global gauge group, or bounds on a propagated chain source. The eigenframe degenerates at both $u=0$ and $u=4$; neither endpoint is included in this normal-form claim. These additional restrictions belong to this gauge construction, not to the earlier local bond expansion away from the antipodal set alone.

## An actual neighboring-current calculation

The following identity uses the general calibrated differential operator from [equations (15) and (21) of the bond expansion](second-order-bond-liouvillian.md#the-explicit-second-order-differential-correction), with no projection onto pair rank one. Let $F$ depend on only the endpoint $n$, with the other endpoint $m$ acting as a parameter. Put

\[
w=n\cdot m,\quad v=1+w,\quad
K=m\cdot J_n,\quad
V=(m-wn)\cdot\nabla_n.
\]

Direct substitution and the spherical commutator rules give

\[
\boxed{
\mathscr C_{2,nm}F
=-\frac{iK}{24v^3}
\left[3vw\Lambda_n+3(w-1)V+2K^2-(3w^2+9w+2)\right]F.
}
\tag{17}
\]

Here $K$ commutes with $w,V$ and $\Lambda_n$. To verify the reduction, for a one-endpoint function one has $T_2F=-TF/8$. Also, with $E=(m-wn)\cdot\nabla_n+(n-wm)\cdot\nabla_m$ and $\Sigma=J_n+J_m$,

\[
\mathfrak D_{v\mapsto v^{-1}}(B_2)
=\frac{(1+w)(\Lambda_n+\Lambda_m)-\Sigma^2+E}{16(1+w)^2},
\]

where the argument of the function on the left is $u=2(1+w)$ as in the bond formula. Inserting these two identities into that formula and using the one-sphere rotation and gradient commutators gives (17).

For an explicit regular three-spin configuration take

\[
n=e_z,\qquad m=e_x,\qquad p=e_y,
\qquad F(n)=g(n,p):=\frac{n\times p}{1+n\cdot p}.
\]

Use polar coordinates about $m$ with
$n=(w,-\sqrt{1-w^2}\sin\phi,\sqrt{1-w^2}\cos\phi)$.
Then $K=-i\partial_\phi$, $V=(1-w^2)\partial_w$, and at $w=0$ equation (17) becomes

\[
\mathscr C_{2,nm}F
=\frac18\partial_\phi\partial_wF
+\frac1{12}\partial_\phi^3F
+\frac1{12}\partial_\phi F.
\]

At $(w,\phi)=(0,0)$ the three derivatives are respectively $e_z,-2e_x,-e_x$. Therefore

\[
\boxed{
\mathscr C_{2,nm}g(n,p)=-\frac14m+\frac18n.
}
\tag{18}
\]

The same calculation with $m,p$ exchanged gives
$\mathscr C_{2,np}g(n,m)=-p/4+n/8$. Thus the two mixed contributions on the central spin add to

\[
\boxed{
\mathscr C_{2,nm}g(n,p)
+\mathscr C_{2,np}g(n,m)
=\frac14(n-m-p)\ne0.
}
\tag{19}
\]

All bonds in this calculation have $1+n\cdot m=1+n\cdot p=1$. It is an interior local calculation, not a singular-cutoff effect. For the open three-site generator, $\mathscr L_0n=g(n,m)+g(n,p)$ and $\mathscr C_2n=0$. Hence the adjacent-bond part of $[\mathscr L_0,\mathscr C_2]n$ is $(m+p-n)/4$ at this configuration. A smooth regular cutoff equal to one near this configuration preserves these pointwise identities.

## The distinction from a chain normal form

There are two separate requirements before (16) can be used in a chain. First, its pair rank-one domain must be extended to every local pair sector occupied by the actual source. A globally rank-one chain vector does not meet this condition automatically: coupling to the other sites can compensate an arbitrarily large rank on the chosen pair. The neighboring current in (18) is handled by the general differential formula, not by silently restricting it to pair rank one.

Second, suppose suitable extensions $\widehat K_{2,b}$ have been constructed for bonds $b$. Disjoint bonds commute, but adjacent ones need not. The exact algebra is

\[
\left[\sum_b\mathscr L_{0,b},\sum_c\widehat K_{2,c}\right]
=\sum_b\mathscr C_{2,b}
+\sum_{b\sim c}[\mathscr L_{0,b},\widehat K_{2,c}],
\tag{20}
\]

where the last sum is over ordered distinct adjacent bonds. Thus a summed pair gauge creates an additional three-site correction that must itself be removed or controlled. The mixed action in (19) is a concrete diagnostic of neighboring-bond coupling, not an evaluation of every term in the last sum of (20), and not a nonexistence proof for a wider normal form.
