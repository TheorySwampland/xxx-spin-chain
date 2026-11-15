# Rational pair-train source

Date: 2026-11-15. Status: exact finite-order residue calculation, not independently reviewed. No numerical quadrature or simulation was performed. This note evaluates a genuine two-row train residue after both source families and the complete spin mark are retained. It neither performs a contour deformation of the full series nor identifies a positive physical train measure.

The starting coefficient is the compact rational coefficient in [the convergence note](rational-series-convergence.md), with the exact source factorization from [the contour note](rational-source-contour.md). Its spin source has been identified physically at fixed time in [the endpoint note](physical-rational-source.md). The algebraic train phase alone, described in [the pole-train note](rational-pole-train.md), does not include the weights calculated here.

## Ordered row residue

Take $n=2$ and the ordered pole

\[
w_1=u,\qquad w_2=u+1+\delta,\qquad
x=u-z_1,\qquad y=u-z_2.
\tag{1}
\]

Residues below are coefficients of $\delta^{-1}$ with $u,z_1,z_2$ fixed. Direct substitution into the rational matrix gives

\[
\boxed{
\operatorname*{Res}_{\delta=0}\det M_\kappa
=(\kappa-1)(x-y)
\left[\frac{\kappa}{xy}-\frac1{(x+1)(y+1)}\right].
}
\tag{2}
\]

The potentially double pole cancels: the singular part of the first row comes from its $B$ term, the singular part of the second row from its $A$ term, and their two column vectors are proportional to

\[
\left(\frac1{x(x+1)},\frac1{y(y+1)}\right).
\]

Their determinant is zero. Keeping the regular row terms and the first-order change of the singular vectors gives (2). Thus the residue is simple and retains the exact untwisted zero $\kappa-1$.

All other factors are regular on a generic point of (1), so the residue of their product is their value at $\delta=0$ times (2). Subsequent formulas are meromorphic identities and extend wherever their apparent singularities cancel. Intersections with additional poles still require a specified iterated residue or contour prescription.

## Complete source weight

Let $r\in\{0,1,2\}$ count the shifted sources. Choose the order with unshifted sources first, so

\[
\begin{array}{c|c|c}
r&z&q\\ \hline
0&(a_1,a_2)&(a_1,a_2)\\
1&(a,1+b)&(a,b)\\
2&(1+b_1,1+b_2)&(b_1,b_2).
\end{array}
\tag{3}
\]

The shifted columns contribute the explicit factor $\kappa^r$. Write

\[
\left.P\det R_\kappa\right|_{w=(u,u+1)}
=\kappa^r C_r(x,y).
\tag{4}
\]

The complete rational functions are

\[
\boxed{
\begin{aligned}
C_0(x,y)
&=-\frac{3(x-y)}{(x+1)(x+2)(y+1)(y+2)[1-(x-y)^2]},\\
C_1(x,y)
&=\frac{3}{y(x+1)(x+2)(y+3)(x-y-1)},\\
C_2(x,y)
&=-\frac{3(x-y)}{xy(x+3)(y+3)[1-(x-y)^2]}.
\end{aligned}
}
\tag{5}
\]

For example, with $g(v)=1/[v(v^2-1)]$,

\[
g(x)g(y+1)-g(y)g(x+1)
=-\frac{3(x-y)}{xy(x-1)(x+1)(x+2)(y-1)(y+1)(y+2)}.
\tag{6}
\]

In the unshifted sector the source factorization multiplies (6) by

\[
\frac{(x-1)(y-1)xy}{1-(x-y)^2},
\]

which proves the first line of (5). Replacing the kernel determinant by $g(x+1)g(y+2)-g(y+1)g(x+2)$ and the numerator by $(x+1)(y+1)(x+2)(y+2)$ proves the last line. In the mixed sector the source factorization gives

\[
-\frac{(x-1)(y+1)x(y+2)}{(x-y-1)^2}
\left[g(x)g(y+2)-g(y+1)g(x+1)\right],
\]

which simplifies to the middle line. The remaining denominator $x-y-1=b-a$ is the genuine mixed-source pole; it has not been removed by setting the two source circles equal.

Set

\[
A_r=\frac{C_r(x,y)(x-y)}{xy},\qquad
B_r=-\frac{C_r(x,y)(x-y)}{(x+1)(y+1)},\qquad
p=m-2+r.
\tag{7}
\]

With

\[
h(v)=\frac{v}{v-1},\qquad e(v)=\frac1{2v(v-1)},
\]

\[
H_2(u)=\frac{u+1}{u-1},\qquad
E_2(u)=\frac1{u^2-1},\qquad
W=\frac{H_2(u)}{h(z_1)h(z_2)},\qquad
\Psi=e^{-it[E_2(u)-e(z_1)-e(z_2)]},
\tag{8}
\]

the complete ordered residue before spin differentiation, including the occupation and factorial factor, is

\[
\boxed{
\mathcal T_{\kappa,r}(m,t;u,z)
=\frac1{16}\,\Psi W^m
\kappa^p(\kappa-1)(\kappa A_r+B_r).
}
\tag{9}
\]

Here $1/16=1/[2^2(2!)^2]$. Formula (9) retains the source variables, the second determinant, the first determinant's zero, and the fused dynamical phase.

## Exact spin mark

Put $d(W)=W+W^{-1}-2$. Since

\[
\left.\partial_\kappa^2
\left[\kappa^p(\kappa-1)(\kappa A_r+B_r)\right]
\right|_{\kappa=1}
=2[(p+1)A_r+pB_r],
\]

the full physical source operation at positive separation gives

\[
\boxed{
2\Delta_m\left.\partial_\kappa^2\mathcal T_{\kappa,r}\right|_1
=\frac14\Psi W^m
\left\{
d(W)[(p+1)A_r+pB_r]
+(W-W^{-1})(A_r+B_r)
\right\}.
}
\tag{10}
\]

The last term is required because $p=m-2+r$ changes under the lattice difference. Multiplying only by $d(W)$ would omit part of the microscopic spin mark.

To integrate the sources, use $|a|=\varepsilon$, $|b|=\varepsilon/2$ with the fixed radii from the compact coefficient. Integrate (10) in the sector specified by (3), then sum with multiplicities $\binom2r$. The mixed sector therefore appears twice. The contour theorem permits exchanging the two source nesting orders after integration, but (5) itself still has its mixed pole. This formula specifies the source-preserving ordered pair residue at arbitrary finite time.

## Nonvanishing after source integration

At $t=0$ and nonnegative integer $m$, every sector with a shifted source integrates to zero. Its reciprocal source phase is

\[
h(1+b)^{-m}=\left(\frac b{1+b}\right)^m,
\]

which is holomorphic at $b=0$. For fixed remaining source variables, the mixed poles lie outside the smaller shifted-source circle. All remaining rational factors are holomorphic there when $u$ is on $|u|=1/4$. Thus the shifted-source integral vanishes by Cauchy's theorem. This argument keeps those sectors and evaluates them; it does not delete them from the finite-time formula.

In the unshifted sector, the rational product of (2) and $C_0$ has a double zero at $a_1=a_2$. Consequently its source integral vanishes for $m=0,1$. At $m=2$, only its leading quadratic term can contribute. As $a_1,a_2\to0$,

\[
C_0\operatorname*{Res}\det M_\kappa
=-\frac{3(\kappa-1)[\kappa(u+1)^2-u^2]}{u^2(u+1)^4(u+2)^2}
(a_2-a_1)^2+O((|a_1|+|a_2|)^3).
\tag{11}
\]

The source phase is

\[
W^2=H_2(u)^2\frac{(a_1-1)^2(a_2-1)^2}{a_1^2a_2^2}.
\]

The coefficient of $a_1a_2$ in $(a_2-a_1)^2$ is $-2$. Therefore, with the $1/16$ normalization retained,

\[
\boxed{
\oint\frac{da_1\,da_2}{(2\pi i)^2}\,
\mathcal T_{\kappa,0}(2,0;u,a)
=\frac38\frac{(\kappa-1)[\kappa(u+1)^2-u^2]}{u^2(u-1)^2(u+1)^2(u+2)^2}.
}
\tag{12}
\]

At spin separation $m=1$, the centered difference samples source separations $0,1,2$. The first two have just been shown to vanish after their source integrations. Applying $2\partial_\kappa^2|_1$ to (12) gives the complete source-integrated ordered pair residue

\[
\boxed{
\sum_{r=0}^2\binom2r\oint_{\text{source sector }r}
\left.2\Delta_m\partial_\kappa^2
\mathcal T_{\kappa,r}(m,0;u,z)\right|_{\kappa=1,m=1}
=\frac{3}{2u^2(u-1)^2(u+2)^2}.
}
\tag{13}
\]

The right side is not identically zero. It remains nonzero after the fused-variable contour integral:

\[
\boxed{
\oint_{|u|=1/4}\frac{du}{2\pi i}\,
\frac{3}{2u^2(u-1)^2(u+2)^2}
=\frac38.
}
\tag{14}
\]

Indeed, only $u=0$ lies inside, and its residue is the derivative at zero of $3/[2(u-1)^2(u+2)^2]$, namely $3/8$.

## Dynamic residue after time subtraction

The static residue is not the only surviving part. Let $\mathscr T(t)$ denote the left side of (13), integrated over $|u|=1/4$, at separation one but arbitrary time. Its source circles remain fixed and distinct, so it is entire in $t$. Exact rational residues give

\[
\boxed{
\mathscr T(t)=\frac38+\frac{3i}{16}t+\frac{15}{128}t^2+O(t^3).
}
\tag{15}
\]

In particular, replacing the generating source by its time-subtracted version leaves a nonzero ordered pair-train residue.

Here is a finite algebraic derivation. For the centered difference at spin separation one, write $M\in\{0,1,2\}$ for the generating-source separation and $c_M=(1,-2,1)_M$. Put $p=M-2+r$ in (7), and set

\[
\Omega=e(z_1)+e(z_2)-E_2(u),
\]

\[
J_{k;M,r}(u)
=\frac{c_M}{4}\binom2r
\oint_{\text{source sector }r}
\frac{dz_1\,dz_2}{(2\pi i)^2}\,
W^M[(p+1)A_r+pB_r]\,\Omega^k.
\tag{16}
\]

The normalized coefficient of $t^k$ is $i^k/k!$ times the $u$ integral of the sum of (16). The independent source-degree conditions are

\[
r(M+r)\leq k,\qquad (2-r)(2-r-M)\leq k.
\tag{17}
\]

They follow directly by shrinking one source family at a time in (5), retaining the same-family double alternant and the separate spatial powers. Equivalently, they follow by counting the necessary negative powers in the elementary source Laurent expansions. At $k=1,2$, the only surviving candidates are the following; a zero $u$ residue does not mean that its source integral is zero.

| $k$ | $M$ | $r$ | $J_{k;M,r}(u)$ | $\operatorname{Res}_{u=0}J_{k;M,r}$ |
| --- | --- | --- | --- | --- |
| $1$ | $0$ | $1$ | $-\dfrac{3}{4u(u-1)(u+1)^2(u+2)^2}$ | $3/16$ |
| $1$ | $2$ | $0$ | $-\dfrac{3(3u^2+2u-2)}{4u^3(u-1)^3(u+2)^3}$ | $0$ |
| $2$ | $0$ | $1$ | $\dfrac{3(2u^2-2u+1)}{8u^2(u-1)^2(u+1)^2(u+2)^2}$ | $-9/32$ |
| $2$ | $1$ | $0$ | $-\dfrac{3}{4(u-1)(u+1)^3(u+2)^2}$ | $0$ |
| $2$ | $1$ | $1$ | $\dfrac{3(2u^3+3u^2-2u-2)}{4u^2(u-1)^3(u+1)(u+2)^3}$ | $9/32$ |
| $2$ | $2$ | $0$ | $\dfrac{3(3u^2+2u-2)^2}{8u^4(u-1)^4(u+2)^4}$ | $-15/64$ |

These identities are obtained by expanding the rational expression (16), with the $b$ residue taken first in the mixed sector. For example,

\[
e(a)=-\frac1{2a}-\frac12-\frac a2-\cdots,
\qquad
e(1+b)=\frac1{2b}-\frac12+\frac b2-\cdots,
\]

and the spatial source factors are $[(a-1)/a]^M$ and $[b/(1+b)]^M$. Only finitely many of these terms can enter a fixed coefficient. The exact symbolic calculation is recorded in [the residue script](rational-pair-train-jet.py); it uses the residue formula $\operatorname{Res}_{v=0}f(v)=\partial_v^{d-1}[v^df(v)]_{v=0}/(d-1)!$ for a pole of order $d$, with rational symbolic coefficients throughout.

The first two $u$ residues sum to $3/16$. The four second-order residues sum to $-15/64$; multiplication by $i^2/2!=-1/2$ gives $15/128$. This proves (15). The imaginary linear term comes from the mixed source sector. Consequently the full source-family sum is essential even for the first dynamic jet of an individual train residue.

## Interpretation and limit

Equations (13)–(14) rule out a blanket claim that the spin Hessian, the second determinant, or the sum over the two source families annihilates every shifted-row train. The shortest nontrivial train has a genuine, completely integrated residue.

Equation (14) is an ordered contour residue with its displayed orientation. It is not a standalone contribution to the original compact integral until a deformation crossing that pole is specified together with every other crossed pole and remaining cycle. In particular, the physical separated static correlation is zero at $m=1$. A complete deformation at $t=0$ must cancel (14) against other pieces, with the appropriate crossing signs and multiplicities. The nonzero residue is therefore also a direct warning against assigning independent positive physical weights to individual trains.

The odd imaginary term in (15) also shows why an individual train residue cannot be treated as an independent real physical contribution. Its cancellation partners must enforce the reality and time symmetry of the full correlation.

This calculation establishes static and dynamic survival at length two and gives its full finite-time source weight. It does not estimate arbitrary train length, prove a train-only expansion, control the growing-order limit, or determine the stationary KPZ profile.
