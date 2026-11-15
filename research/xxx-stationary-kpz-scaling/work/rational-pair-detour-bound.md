# Pair detour bound

Date: 2026-11-15. Status: exact phase and free-train determinant estimates, not independently reviewed. No numerical simulation or quadrature was performed. These bounds do not estimate source-anchor weights or establish a limiting profile.

The [vertical-chamber theorem](rational-vertical-chamber.md) centers free train tops at real part $s/2$, except for length two, whose centered line meets the source band near one. This note supplies the phase and free-train interaction bounds for [the pair boundary chamber](rational-pair-boundary-chamber.md). The left detour has a useful sign advantage at the nonnegative spatial separations of the physical source.

## Contour and phase

For a train of length $s$, use the top coordinate and the exact row phase

\[
w_j=v-j,\quad 0\leq j<s,
\qquad
B_s(v;m,t)=
\exp\!\left[-\frac{its}{2v(v-s)}\right]
\left(\frac{v}{v-s}\right)^m.
\tag{1}
\]

Here $t$ is real and $m$ is an integer. On the centered line $v=s/2+iy$, the energy in (1) is real and the momentum ratio has modulus one. Thus $|B_s|=1$ there.

For length two write $v=1+z$, $z=x+iy$, and replace the segment from $1-ir$ to $1+ir$ by either semicircle of $|z|=r$, with $0<r<1$. On the right semicircle $x\geq0$; on the left one $x\leq0$. Outside this disk the contour stays on the centered line. Both detours avoid the essential points $v=0,2$.

On the arc, the exact logarithmic modulus is

\[
\boxed{
\log|B_2(1+x+iy;m,t)|
=
-\frac{2txy}{|(x+iy)^2-1|^2}
+
m\,\operatorname{artanh}\!\left(\frac{2x}{1+r^2}\right).
}
\tag{2}
\]

Indeed, the length-two energy is $[(x+iy)^2-1]^{-1}$, while

\[
\log\left|\frac{1+z}{z-1}\right|
=\frac12\log\frac{(1+x)^2+y^2}{(1-x)^2+y^2}
=\operatorname{artanh}\!\left(\frac{2x}{1+r^2}\right).
\]

Since $2|xy|\leq r^2$ and $|z^2-1|\geq1-r^2$,

\[
\boxed{
|B_2|
\leq
\exp\left[
\frac{|t|r^2}{(1-r^2)^2}
+
|m|\log\frac{1+r}{1-r}
\right].
}
\tag{3}
\]

The time contribution is quadratic in $r$ because both $x$ and $y$ are small on the local arc. The same bound with $r^2$ in the time term is not asserted on an entire shifted vertical line with unrestricted $y$.

For the physical nonnegative separations $m\geq0$, the second term in (2) is nonpositive on the left semicircle. Therefore

\[
\boxed{
|B_2|_{\rm left}
\leq\exp\left[\frac{|t|r^2}{(1-r^2)^2}\right],
\qquad m\geq0.
}
\tag{4}
\]

This bound is uniform in $m$. The centered spatial difference at positive separation uses $m-1,m,m+1\geq0$, so the same sign advantage applies to each of its phase terms. The source factors $b_{m,t}(z_j)^{-1}$ are not included in (3) or (4).

## Free-train Cauchy determinant

Let the free train tops be

\[
v_\alpha=\frac{s_\alpha}{2}+x_\alpha+iy_\alpha,
\qquad |2x_\alpha|<s_\alpha.
\tag{5}
\]

The universal Cauchy matrix of their complete row-pair residue is

\[
K_{\alpha\beta}
=
\frac1{v_\alpha-v_\beta+s_\beta}
=
\frac1{(s_\alpha+s_\beta)/2+x_\alpha-x_\beta
+i(y_\alpha-y_\beta)}.
\tag{6}
\]

Introduce the two families of $L^2(0,\infty)$ vectors

\[
f_\alpha(u)=
e^{-(s_\alpha/2+x_\alpha+iy_\alpha)u},
\qquad
g_\alpha(u)=
e^{-(s_\alpha/2-x_\alpha+iy_\alpha)u}.
\]

Then $K_{\alpha\beta}=\int_0^\infty f_\alpha(u)\overline{g_\beta(u)}\,du$. The exterior-product Cauchy–Schwarz inequality and Hadamard's inequality give

\[
\boxed{
|\det K|
\leq
\prod_\alpha\|f_\alpha\|_2\|g_\alpha\|_2
=
\prod_\alpha
[(s_\alpha+2x_\alpha)(s_\alpha-2x_\alpha)]^{-1/2}.
}
\tag{7}
\]

This is a bi-Gram estimate. The off-center matrix need not be Hermitian or positive.

Suppose only length-two trains are detoured, and every other free train remains centered. Let $j_2$ be the number of train points lying on the detour arcs in the given configuration. Since $|x_\alpha|\leq r$ there,

\[
\boxed{
|\det K|
\leq
\exp\left[\frac{j_2r^2}{2(1-r^2)}\right]
\prod_\alpha\frac1{s_\alpha}.
}
\tag{8}
\]

The estimate follows from $-\log(1-x^2)\leq x^2/(1-r^2)$ for $|x|\leq r$. In particular it is uniform in every train length, the number of free trains, and all imaginary coordinates.

The determinant in (7)–(8) contains free trains only, or is the free–free principal block of a larger Cauchy matrix. Anchored train tops generally do not satisfy (5). These bounds are not estimates for the full mixed free/anchored determinant or for its anchor Schur complement.

## Combined growth bound

Let $\mathcal B=\prod_\alpha B_{s_\alpha}(v_\alpha;m,t)$ contain only the free-train row phases. Combining (3) and (8) gives

\[
\boxed{
|\mathcal B\det K|
\leq
\exp\left\{
j_2\left[
\frac{|t|r^2}{(1-r^2)^2}
+|m|\log\frac{1+r}{1-r}
+\frac{r^2}{2(1-r^2)}
\right]\right\}
\prod_\alpha\frac1{s_\alpha}.
}
\tag{9}
\]

For a left detour and $m\geq0$, the middle term can be deleted:

\[
\boxed{
|\mathcal B\det K|_{\rm left}
\leq
\exp\left\{
j_2\left[
\frac{|t|r^2}{(1-r^2)^2}
+\frac{r^2}{2(1-r^2)}
\right]\right\}
\prod_\alpha\frac1{s_\alpha}.
}
\tag{10}
\]

Points outside the arcs contribute neither phase growth nor determinant excess. In an upper bound one may replace $j_2$ by the total number $k_2$ of free length-two trains.

These are density bounds. A semicircle has length $\pi r$, and its complex differential retains the prescribed orientation. The source factors, endpoint denominators, grouped anchor loops and their integration are not replaced by these bounds.

## Radius in the finite physical window

Set $T=1+|t|$. Suppose the established finite window obeys

\[
n\leq K T,\qquad 0\leq m\leq M T,
\qquad k_2\leq n/2,
\tag{11}
\]

with fixed $K,M$. The same conclusion holds for the three spatial-source terms after increasing the upper bound for $m$ by one.

For left detours, take

\[
r(t)=\rho T^{-1-\delta},
\qquad 0<\rho\leq\frac12,\quad \delta\geq0.
\tag{12}
\]

Then (10) has an upper-bound excess at most

\[
\exp[C_K\rho^2T^{-2\delta}].
\tag{13}
\]

Thus $r=O(T^{-1})$ is sufficient for a uniformly bounded phase-and-interaction growth factor on the whole finite window. If $r=o(T^{-1})$, that upper-bound excess tends to one.

For the conservative diagonal used in the boundary chamber, choose

\[
\boxed{r(t)=\rho T^{-2}.}
\tag{14}
\]

Then (13) gives a uniform upper-bound excess $1+O_K(\rho^2T^{-2})$ on the complete window (11). This remains only a bound on growth.

For right detours or a bound treating both sides without their sign distinction, take instead

\[
r(t)=\rho T^{-2-\delta}.
\tag{15}
\]

Equation (9) then has an upper-bound excess at most

\[
\exp[C_{K,M}(\rho T^{-\delta}+\rho^2T^{-2-2\delta})].
\tag{16}
\]

For a separately restricted observation window $m=O(T^{2/3})$, the spatial term in (9) is $O(T^{5/3}r)$, so a two-sided bound permits $r=O(T^{-5/3})$. That improvement is not substituted for the full $m=O(T)$ window in (11).

The statements that the upper-bound excess tends to one are growth estimates, not claims that the deformed phases or contour integrals approach their centered values. On a left arc the omitted momentum logarithm is nonpositive and can cause substantial damping when many train points lie on arcs.

## Source geometry remains separate

A shrinking detour must still enclose every source band and retained join loop required by its exact contour operation. After making the physical spatial/order cutoff, choose the smaller source radii and grouped anchor radii before rerunning the complete finite-coefficient chamber. They can be placed below a fixed fraction of $r(t)$ using the original coefficient's contour invariance. They must not be shrunk independently in isolated leaves of an already separated chamber sum. Equations (12)–(16) alone do not authorize such a leafwise rearrangement or control the resulting source weights.

The useful conclusion is limited but uniform: the free length-two boundary detour can be chosen so that the free row phases and universal train interaction introduce no growing factor on the finite physical window. Choosing the left semicircle improves the sufficient radius from $T^{-2}$ to $T^{-1}$ at nonnegative separation. The grouped anchor contribution and the complete source-dependent weight remain the quantities requiring further control.
