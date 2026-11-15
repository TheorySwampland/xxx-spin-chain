# Rational negative-anchor growth

Date: 2026-11-15. Status: exact one-order contour reduction and real-time saddle asymptotic, not independently reviewed. The calculation preserves both source families and the complete counting Hessian, spatial difference, and static subtraction. No simulation or quadrature was performed. The accompanying [exact algebra certificate](rational-negative-anchor-growth.py) uses rational arithmetic and radicals only.

The complete old-negative-anchor part at original order one grows exponentially at positive real time. Its shifted-source part has rate

\[
\gamma=\sqrt{\frac{13\sqrt{13}-35}{18}}>0.
\tag{1}
\]

The unshifted-source part is subexponential and cannot cancel this saddle. The exponential persists uniformly for integer generating separations $1\leq m\leq Bt^{2/3}$, with every fixed $B$. This is a concrete obstruction to discarding the retained old anchors, or estimating their absolute values by a decaying free-train law. It does not determine the sum of the old anchors and centered free terms in $\mathscr P(0)$; that collective cancellation remains necessary. The auxiliary positive-anchor correction cannot alter original order one, since its first possible order is three.

## Exact retained source

Let

\[
e(z)=\frac1{2z(z-1)},\qquad h(z)=\frac z{z-1}.
\]

The complete one-row densities and all-time source residues are already given in [the source-pole theorem](rational-source-pole-residue.md), equations (11)–(14) and (20)–(23). The sign below is the negative of that note's raw residue, because the vertical chamber retains the old loop with a minus sign. Including the occupation factor, the two densities are

\[
-\frac{(\kappa-1)\kappa^{m-1}}{2(w-a)^2(w-a+1)}
e^{it[e(a)-e(w)]}\left[\frac{h(w)}{h(a)}\right]^m
\tag{2}
\]

and

\[
-\frac{(\kappa-1)\kappa^m}{2(w-b-1)^2(w-b+1)}
e^{it[e(1+b)-e(w)]}\left[\frac{h(w)}{h(1+b)}\right]^m.
\tag{3}
\]

The old-anchor operation has a further minus sign. Taking the residues at $w=a-1$ and $w=b-1$ therefore gives the signed generating contribution

\[
Q_{1,-}(\kappa;m,t)
=\frac{(\kappa-1)\kappa^{m-1}}2J_A(m,t)
+\frac{(\kappa-1)\kappa^m}8J_B(m,t),
\tag{4}
\]

where each small source circle is positive and

\[
J_A(m,t)=\oint\frac{da}{2\pi i}\,R_A(a)^m e^{itE_A(a)},
\qquad
R_A(a)=\frac{(a-1)^2}{a(a-2)},
\qquad
E_A(a)=-\frac1{a(a-1)(a-2)},
\tag{5}
\]

\[
J_B(m,t)=\oint\frac{db}{2\pi i}\,R_B(b)^m e^{itE_B(b)},
\qquad
R_B(b)=\frac{b(b-1)}{(b-2)(b+1)},
\qquad
E_B(b)=\frac{1-2b}{b(b+1)(b-1)(b-2)}.
\tag{6}
\]

These are all-time identities, with the actual source phases. They do not replace $g$ by its Cauchy pole. Define the time-subtracted spin-source contribution, in the normalization of $4C$, by

\[
S_{1,-}(m,t)
=2\Delta_m\left.\partial_\kappa^2
[Q_{1,-}(\kappa;m,t)-Q_{1,-}(\kappa;m,0)]\right|_{\kappa=1}
=S_A(m,t)+S_B(m,t).
\tag{7}
\]

The complete shifted part is exactly

\[
\boxed{
S_B(m,t)=\frac12\oint\frac{db}{2\pi i}\,
R_B(b)^m H_m(R_B(b))e^{itE_B(b)},
\qquad
H_m(R)=m(R+R^{-1}-2)+(R-R^{-1}),
}
\tag{8}
\]

for every integer $m\geq1$. The static term is zero: $R_B^mH_m(R_B)$ is holomorphic at $b=0$, including $m=1$. Equation (8) retains the adjacent generating separations $m-1,m,m+1$, rather than applying an unmarked estimate after the spatial difference.

## Exact growth saddle

Set

\[
r=\frac{\sqrt{13}-1}{6},\qquad
\beta=\sqrt{r-\frac14},\qquad
b_*=\frac12+i\beta,\qquad R_*:=\frac r{r+2}.
\tag{9}
\]

Then $0<r<4/9$, $|b_*|=\sqrt r<1$, and

\[
E_B(b_*)=-i\gamma,\qquad E_B'(b_*)=0,\qquad R_B(b_*)=R_*\in(0,1).
\tag{10}
\]

The small source circle in (8) can be enlarged to $|b|=\sqrt r$, because the only enclosed singular point remains $b=0$; the other energy poles $-1,1,2$ are outside. On this circle, write $b=x+iy$. Partial fractions give

\[
-\operatorname{Im}E_B(b)=\frac y2 G_r(x),
\quad
G_r(x)=\frac1r+\frac1{r+1-2x}-\frac1{r+1+2x}-\frac1{r+4-4x}.
\tag{11}
\]

The following exact inequality makes the saddle dominant on the actual source cycle:

\[
\boxed{
|\operatorname{Im}E_B(b)|\leq\gamma
\quad (|b|=\sqrt r),
}
\tag{12}
\]

with equality only at $b=1/2\pm i\beta$. The upper point is the unique maximum of $-\operatorname{Im}E_B$ and gives growth $e^{\gamma t}$ for $t>0$; the lower point gives decay.

For an elementary certificate of (12), put

\[
\begin{aligned}
P_r(x)={}&(4752r+5616)x^6-(12816r+8784)x^5
+(17412r-8052)x^4\\
&+(384r+12648)x^3-(6408r+1476)x^2
-(2196r+1800)x+1205r+916.
\end{aligned}
\tag{13}
\]

Using $3r^2+r-1=0$, direct polynomial division gives

\[
\gamma^2-\frac{r-x^2}{4}G_r(x)^2
=\frac{(2x-1)^2P_r(x)}
{81r^2(r+2)^2(r+1-2x)^2(r+4-4x)^2(r+1+2x)^2}.
\tag{14}
\]

All degree-six Bernstein coefficients of $P_r$ are greater than $40$ on each of the intervals $[-2/3,0]$, $[0,1/3]$, and $[1/3,2/3]$. The attached script verifies this using the rational enclosure $18/5<\sqrt{13}<361/100$. Therefore $P_r(x)>0$ throughout $[-\sqrt r,\sqrt r]$, proving (12) and its equality statement without numerical maximization.

On the vertical direction through the saddle, write $b=1/2+iy$. The exact real functions are

\[
iE_B(1/2+iy)=f(y)
=\frac{2y}{(y^2+1/4)(y^2+9/4)},
\qquad
R_B(1/2+iy)=R(y)=\frac{y^2+1/4}{y^2+9/4}.
\tag{15}
\]

They satisfy

\[
f(\beta)=\gamma,\qquad f'(\beta)=0,\qquad
\lambda:=-f''(\beta)=\frac{4\sqrt{13}\,\beta}{r^2(r+2)^2}>0.
\tag{16}
\]

The orientation inherited from the positive source circle is upward through this saddle, so $db/(2\pi i)=dy/(2\pi)$. The analytic local Morse coordinate deforms the circle segment to that steepest direction. The strict inequality away from $b_*$ makes the remaining cycle exponentially smaller. Hence, at every fixed integer $m\geq1$,

\[
\boxed{
S_B(m,t)=
\frac{R_*^mH_m(R_*)}{2\sqrt{2\pi\lambda t}}
e^{\gamma t}\,[1+O_m(t^{-1})].
}
\tag{17}
\]

The coefficient never vanishes at an integer $m\geq1$: $H_m(R_*)=0$ would require

\[
m=\frac{1+R_*}{1-R_*}=1+r\in(1,2).
\tag{18}
\]

In particular, the fully marked result at positive separation one has the explicit negative leading coefficient

\[
\boxed{
S_B(1,t)=\frac{R_*(R_*-1)}{\sqrt{2\pi\lambda t}}
e^{\gamma t}\,[1+O(t^{-1})].
}
\tag{19}
\]

## Growing separation

The same saddle argument is uniform on the hydrodynamic separation window. Set $\rho=m/t$, $\ell(y)=\log R(y)$, and let $y_\rho$ be the real analytic solution near $\beta$ of

\[
f'(y_\rho)+\rho\ell'(y_\rho)=0,
\qquad y_0=\beta.
\tag{20}
\]

The exact identity $R_B'/R_B=2E_B$ implies $\ell'(y)=2f(y)$, so (20) is also $f'(y_\rho)+2\rho f(y_\rho)=0$. Put $\lambda_\rho=-f''(y_\rho)-\rho\ell''(y_\rho)>0$. For sufficiently small fixed $|\rho|$, the perturbed saddle stays in the same analytic neighborhood. Use the positive circle of radius $|1/2+iy_\rho|$, which remains below one. The unique strict maximum and nondegenerate saddle persist from (12) by continuity; outside a fixed saddle neighborhood the phase gap is of order $t$, whereas $R_B^m$ changes its logarithm by only $O(m)$. Thus the gap persists whenever $m\leq Bt^{2/3}$. The amplitude $H_m(R(y))$ and its derivatives, divided by its nonzero value at $y_\rho$, stay uniformly bounded for all such integer $m\geq1$; $m=1$ and $m\geq2$ have separate fixed signs near the saddle, since $R(y_\rho)<1/3$ and the only zero in $m$ lies strictly between one and two.

There is no additional complex phase in the leading coefficient. With $b_\rho=1/2+iy_\rho$, the second derivative of $iE_B+\rho\log R_B$ in $b$ is $\lambda_\rho$. Along the positive circle its quadratic coefficient is $-\lambda_\rho b_\rho^2$, while $db/(2\pi i)=b_\rho\,d\theta/(2\pi)$. Since $\operatorname{Re}b_\rho>0$, the Gaussian square root is $\sqrt{\lambda_\rho b_\rho^2}=\sqrt{\lambda_\rho}\,b_\rho$, canceling that contour factor.

Uniform analytic steepest descent therefore yields

\[
\boxed{
S_B(m,t)=
\frac{H_m(R(y_\rho))}
{2\sqrt{2\pi t\lambda_\rho}}
\exp\{t f(y_\rho)+m\ell(y_\rho)\}
[1+O_B(t^{-1})],
\quad 1\leq m\leq Bt^{2/3}.
}
\tag{21}
\]

In particular,

\[
\log|S_B(m,t)|
=\gamma t+m\log R_*+O_B(m^2/t+\log t),
\tag{22}
\]

and $t^{-1}\log|S_B(m,t)|\to\gamma$ uniformly on this window. The damping $R_*^m$ is subexponential in $t$ there and does not remove the instability.

## Unshifted family

The unshifted family has no competing exponential rate. This can be proved without a saddle approximation. Let $a(E)$ be the inverse branch of $E_A(a)$ with

\[
a(E)=-\frac1{2E}+O(E^{-2})\qquad (E\to\infty).
\tag{23}
\]

Writing $x=a-1$, its equation is $x^3-x+1/E=0$. Its only finite branch values are $0$ and $\pm3\sqrt3/2$. The branch from (23) continues analytically to the sphere minus the real slit $[-3\sqrt3/2,3\sqrt3/2]$: that domain is simply connected, and the discriminant has no zero there. Transforming the small positive $a$ loop gives a clockwise large $E$ loop and hence

\[
J_A(m,t)=-\oint_{\Gamma_E}\frac{dE}{2\pi i}
e^{itE}R_A(a(E))^m a'(E),
\tag{24}
\]

where $\Gamma_E$ is any positive contour around the slit. For every fixed $\delta>0$, choose a compact dogbone with $|\operatorname{Im}E|\leq\delta$. The remaining amplitude is bounded on that contour, giving

\[
|J_A(m,t)|\leq C_\delta B_\delta^m e^{\delta|t|}.
\tag{25}
\]

The complete spin operation is

\[
S_A(m,t)=2\Delta_m\{(m-1)[J_A(m,t)-J_A(m,0)]\}.
\tag{26}
\]

Using the three nonnegative generating separations gives, after increasing constants,

\[
|S_A(m,t)|\leq C_\delta(m+1)B_\delta^{m+1}e^{\delta|t|}.
\tag{27}
\]

For $m\leq Bt^{2/3}$, choose $0<\delta<\gamma$. Equations (21) and (27) show that $S_A/S_B\to0$ exponentially, uniformly in the window. Consequently the complete two-family old-negative contribution satisfies the same asymptotic (21), with $S_B$ replaced by $S_{1,-}$.

## Scope

The retained old-anchor family is already exponentially large after source integration and the full spin mark. Thus its omission from the zero-positive-fugacity source cannot be justified by individual oscillation, a free Cauchy determinant bound, static subtraction, or a claim that the two source families cancel it. Its needed cancellation is collective with other terms.

The result does not prove exponential growth of $\mathscr P(0)$, which also contains centered free terms, left pair arcs, and every higher original order. Nor does it exclude a useful kernel after those terms have been combined. It identifies a specific nonnegligible family and the precise saddle that any proposed simplification or asymptotic estimate must retain and cancel.
