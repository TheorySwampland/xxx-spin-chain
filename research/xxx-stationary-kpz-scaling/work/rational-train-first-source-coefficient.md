# Rational train first source coefficient

Date: 2026-11-15. Status: exact arbitrary-length source integration, not independently reviewed. No numerical quadrature or simulation was performed. The result concerns an ordered contour residue, not a separate physical contribution.

The [row-train formula](rational-row-train-residue.md) gives the complete counting polynomial of a pure length-$s$ row train. The [dressed determinant formula](rational-train-dressed-determinant.md) evaluates its second determinant. Combining them permits an exact source integration at the first nonvanishing static separation. Every finite train length survives both source-family integrations there. The [fused-contour calculation](rational-train-fused-residue.md) further shows that the remaining $u$ integral is nonzero at every length, with alternating sign.

## Convention

Fix $s\geq2$, take $n=s$, and use the ordered train

\[
w_j=u+j-1,\qquad j=1,\ldots,s,
\]

obtained as the coefficient of $\prod_{j=1}^{s-1}(w_{j+1}-w_j-1)^{-1}$ with the unit-Jacobian train coordinates of the row-train note. The original occupation and factorial normalization is

\[
\frac1{2^s(s!)^2}.
\tag{1}
\]

No extra train-permutation multiplicity is inserted. Let $\mathscr R_{\kappa,s}(M,0;u)$ be this ordered generating residue at time zero, integrated over all source variables and summed over the two source-contour families with their original multiplicities. Here $M\geq0$ is the generating separation; the physical spin separation will be $m=s-1$.

The source circles are $|a_i|=\varepsilon$, $|b_j|=\varepsilon/2$, with $\varepsilon$ small, and initially $|u|=1/4$. All displayed identities continue meromorphically in $u$ away from their poles.

## Static source selection

Every sector containing a shifted source integrates to zero at $t=0$. Its source momentum factor is

\[
h(1+b)^{-M}=\left(\frac b{1+b}\right)^M,
\]

which is holomorphic at zero. The rational train weight is holomorphic in that variable on its smaller circle: mixed poles $b=a_i$ are outside, and train endpoint poles stay outside the source disk. Integrating the shifted variables first therefore gives zero. This evaluates the shifted family rather than deleting it from the general dynamical representation.

It remains to integrate the pure unshifted sector. Put

\[
A(x)=\prod_{i=1}^s(x-a_i),\qquad
\Delta(a)=\prod_{i<j}(a_j-a_i),\qquad
D(a)=\prod_{i,j=1}^s(a_i-a_j-1),
\]

\[
F_s=\prod_{j=1}^{s-2}j!,\qquad
G_{s+1}=\prod_{j=1}^{s+1}j!,\qquad
\mathcal B_s(\kappa;u,a)
=\sum_{j=0}^{s-1}(-1)^{s-1-j}\binom{s-1}{j}\kappa^j A(u+j).
\tag{2}
\]

The first and dressed second determinant residues are respectively

\[
(\kappa-1)\frac{\Delta(a)\mathcal B_s(\kappa;u,a)}
{F_sA(u)A(u+s-1)},
\tag{3}
\]

\[
\mathcal U_{\rm tr}
=\frac{(-1)^{s(s-1)/2}}{2^s}
\frac{G_{s+1}\Delta(a)}{D(a)A(u+s-1)A(u+s)}.
\tag{4}
\]

Its remaining counting factor is $\kappa^{M-s}$, and the static momentum factor is

\[
\left(\frac{u+s-1}{u-1}\right)^M
\prod_{i=1}^s\left(\frac{a_i-1}{a_i}\right)^M.
\tag{5}
\]

Combining (1), (3)–(5) gives $\Delta(a)^2\prod_i a_i^{-M}$ times a function holomorphic in the source polydisk. The Vandermonde square is homogeneous of degree $s(s-1)$. A source residue would require total degree $s(M-1)$, so

\[
\boxed{\mathscr R_{\kappa,s}(M,0;u)=0\qquad(0\leq M<s).}
\tag{6}
\]

At $M=s$, only the degree-zero term of the remaining holomorphic factor can contribute. The central Vandermonde coefficient is exactly

\[
\left[\prod_i a_i^{s-1}\right]\Delta(a)^2
=(-1)^{s(s-1)/2}s!.
\tag{7}
\]

To see (7), expand each Vandermonde as a permutation determinant. Each exponent pair must sum to $s-1$, so the second permutation is forced to be the reversal of the first. There are $s!$ choices, all with the displayed sign.

At $a=0$, $D(a)=(-1)^{s^2}$ and $\prod_i(a_i-1)^s=(-1)^{s^2}$ cancel. The sign in (4) cancels (7). The factorial product reduces to

\[
\frac{s!\,G_{s+1}}{4^s(s!)^2F_s}
=\frac{(s+1)!(s-1)!}{4^s}.
\tag{8}
\]

Define

\[
C_s=\frac{(s+1)!(s-1)!}{4^s},\qquad
\mathcal D_s(u)=[u(u-1)(u+s-1)(u+s)]^s,
\]

\[
B_s(\kappa;u)=\sum_{j=0}^{s-1}
(-1)^{s-1-j}\binom{s-1}{j}\kappa^j(u+j)^s.
\tag{9}
\]

The complete first nonzero source coefficient is therefore

\[
\boxed{
\mathscr R_{\kappa,s}(s,0;u)
=C_s\frac{(\kappa-1)B_s(\kappa;u)}{\mathcal D_s(u)}.
}
\tag{10}
\]

All source contours, the first determinant zero, the second determinant, and the original normalization have been included.

## Physical spin mark at the first separation

At spin separation $m=s-1\geq1$, the centered difference samples generating separations $s-2,s-1,s$. By (6), only the final one survives. Thus the completely source-integrated spin residue is

\[
\mathscr S_s(u)
:=\left.2\Delta_M\partial_\kappa^2
\mathscr R_{\kappa,s}(M,0;u)\right|_{\kappa=1,M=s-1}
=\frac{4C_s B_s'(1;u)}{\mathcal D_s(u)}.
\tag{11}
\]

The binomial identity $j\binom{s-1}{j}=(s-1)\binom{s-2}{j-1}$ gives

\[
B_s'(1;u)
=(s-1)\Delta^{s-2}x^s\big|_{x=u+1}
=(s-1)!\frac{s(s-1)}2
\left[\left(u+\frac s2\right)^2+\frac{s-2}{12}\right].
\tag{12}
\]

The last equality follows by applying $s-2$ forward differences to a monomial of degree $s$; it is also the zero-source specialization of the row-train note's explicit counting Hessian. Consequently

\[
\boxed{
\mathscr S_s(u)
=K_s\,
\frac{(u+s/2)^2+(s-2)/12}
{[u(u-1)(u+s-1)(u+s)]^s},
\qquad
K_s=\frac{2s(s-1)(s+1)![(s-1)!]^2}{4^s}.
}
\tag{13}
\]

This is a nonzero rational function at every $s\geq2$. At $s=2$ its numerator cancels $(u+1)^2$, recovering exactly

\[
\mathscr S_2(u)=\frac{3}{2u^2(u-1)^2(u+2)^2}
\]

from the explicit [pair-train calculation](rational-pair-train-source.md).

The [fused-contour note](rational-train-fused-residue.md) gives a finite positive coefficient formula for the magnitude of $\oint_{|u|=1/4}\mathscr S_s(u)\,du/(2\pi i)$ and proves that its sign is $(-1)^s$ for every $s\geq2$. Thus neither the source integration nor the remaining fused contour cancels all long trains.

## Scope

Equation (13) upgrades the arbitrary-length pointwise residue statement to survival after both source-family integrations at a controlled separation. The additional fused contour statement makes that survival complete for the displayed ordered residue cycle. No global deformation of the original compact series is asserted. Its other crossed poles, remaining contours, orientations and train-permutation multiplicities have not been summed.

The physical off-site static correlation vanishes at $m=s-1$. Therefore every nonzero ordered residue above must have cancellation partners in a valid complete contour reorganization. The result is evidence for the necessity of keeping arbitrary train lengths and their complex signed weights, not for their dominance. Time subtraction removes these static coefficients; finite-time survival after that subtraction is proved for length two in the pair-train note. An arbitrary-length time-dependent integrated asymptotic and the stationary KPZ profile remain open.
