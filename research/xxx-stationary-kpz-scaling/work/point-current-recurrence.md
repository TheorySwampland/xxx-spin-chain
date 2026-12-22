# What the point-current response permits at individual times

Date: 2026-11-01. Status: analytic spectral consequence and sharp limitation of the available scalar bounds, not independently reviewed. No numerical computation was performed.

The two-frequency argument in the newly supplied [current-spectrum attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/pointwise-transport.md) gives a growing pointwise lower bound for the second spatial moment, using the translation-summed current spectrum. Applying that argument to the different spectrum of a current at one bond gives no growing pointwise lower bound. The distinction is quantitative and cannot be repaired from the present scalar response bounds alone.

An explicit positive spectral measure satisfies even the stronger log-free fixed-bond response bounds, has the correct total mass and every finite frequency moment, and nevertheless has integrated-current variance tending to zero along infinitely many times. This is a countermodel to an abstract spectral inference, not a Hamiltonian model of XXX and not a counterexample to the KPZ conjecture.

## Fixed-bond input

Use the physical current $j_0=(\boldsymbol S_0\times\boldsymbol S_1)^z$, and write

\[
g_{\rm loc}(t)=\tau(\alpha_t(j_0)j_0),
\qquad
A(z)=\int_0^\infty e^{-zt}g_{\rm loc}(t)\,dt.
\]

The [separation-current bound](separation-current-bound.md) proves

\[
\boxed{
cz^{7/9}[\log(1/z)]^{-2/9}
\leq A(z)\leq Cz^{1/7}
}
\tag{1}
\]

for all sufficiently small $z>0$. Let $\mu$ be the positive even temporal spectral measure of $j_0$. It has mass $1/8$, and the exact current identity gives

\[
A(z)=\int\frac{z}{z^2+\omega^2}\,\mu(d\omega),
\qquad
M_1(t)=4\sum_x|x|C(x,t)
=8\int\frac{1-\cos(\omega t)}{\omega^2}\,\mu(d\omega).
\tag{2}
\]

The expression at zero is defined by continuity. This $\mu$ is not the zero-momentum susceptibility measure used to bound $M_2$ in the cited attempt.

## The two-frequency consequence

For every positive finite spectral measure,

\[
\mu([-r,r])\geq zA(z)-\frac{2z^2}{r}A(r),
\qquad
\mu([-r,r])\leq2rA(r).
\tag{3}
\]

These are the same elementary inequalities used in the supplied attempt. Their proof only splits the positive integral at $|\omega|=r$; it remains valid when the Abel transform vanishes at zero.

Put $L_r=\log(1/r)$ and choose

\[
z=\eta r^{27/7}L_r^{-1},
\qquad 0<\eta<1.
\tag{4}
\]

At fixed $\eta$, the logarithms of $1/z$ and $1/r$ are comparable as $r\downarrow0$. The lower input in (1) then gives

\[
zA(z)\geq c\eta^{16/9}r^{48/7}L_r^{-2},
\]

whereas the subtracted term is bounded above by

\[
\frac{2z^2}{r}A(r)
\leq C\eta^2r^{48/7}L_r^{-2}.
\]

Since $2>16/9$, a sufficiently small fixed $\eta$ makes the first term dominate. Together with the upper half of (3), this proves

\[
\boxed{
cr^{48/7}[\log(1/r)]^{-2}
\leq\mu([-r,r])\leq Cr^{8/7}.
}
\tag{5}
\]

Keeping only $|\omega|\leq t^{-1}$ in (2), where $1-\cos(\omega t)\geq(11/24)\omega^2t^2$, yields the valid but decaying pointwise consequence

\[
\boxed{
M_1(t)\geq ct^{-34/7}(\log t)^{-2}
\quad\text{for every sufficiently large }t.
}
\tag{6}
\]

This estimate cannot replace the growing lower bound on a dyadic time average. The sign of the exponent is a consequence of the large gap between the two fixed-bond Abel powers, rather than a defect in the choice of logarithmic factor.

## A positive spectrum with arbitrarily late returns

Choose a sufficiently large integer $T_1$ and define

\[
T_{n+1}=T_n^6,
\qquad r_n=\frac{2\pi}{T_n},
\qquad w_n=c_*r_n^{8/7},
\]

\[
\boxed{
\mu_* =\frac12\sum_{n\geq1}w_n
(\delta_{r_n}+\delta_{-r_n}),
\qquad \sum_n w_n=\frac18.
}
\tag{7}
\]

The last condition fixes $c_*>0$. The support is bounded, there is no atom at zero, and all nonnegative frequency moments are finite. The frequency scales satisfy $r_{n+1}=(2\pi)^{-5}r_n^6$. Their rapid separation gives

\[
\sum_{m\leq n}r_m^{-6/7}\leq Cr_n^{-6/7},
\qquad
\sum_{m\geq n+1}r_m^{8/7}\leq Cr_{n+1}^{8/7}.
\tag{8}
\]

Let $A_*$ be its Abel transform. For $r_{n+1}\leq z\leq r_n$, splitting the spectral sum at $n$ gives

\[
A_*(z)\leq C\left[zr_n^{-6/7}+\frac{r_{n+1}^{8/7}}z\right]
\leq Cz^{1/7}.
\tag{9}
\]

The last inequality uses $z\leq r_n$ in the first term and $r_{n+1}\leq z$ in the second. Keeping only the two neighboring scales gives the opposite estimate

\[
A_*(z)\geq c\left[zr_n^{-6/7}+\frac{r_n^{48/7}}z\right].
\tag{10}
\]

After division by $z^{7/9}$, the expression is

\[
r_n^{-6/7}z^{2/9}+r_n^{48/7}z^{-16/9}.
\]

Its minimum over $z>0$ is a positive constant independent of $n$: the two coefficients enter as $A^{8/9}B^{1/9}=1$. Hence

\[
\boxed{cz^{7/9}\leq A_*(z)\leq Cz^{1/7}}
\tag{11}
\]

for every sufficiently small $z$. This has a stronger lower bound than the physical input (1), since the logarithmic loss has been removed.

At the special times $t=T_n$, divisibility of the integer sequence gives

\[
r_mT_n=2\pi(T_n/T_m)\in2\pi\mathbb Z
\qquad(m\leq n).
\]

All these spectral atoms make exactly zero contribution to the integrated variance. The remaining tail, using $1-\cos u\leq u^2/2$, satisfies

\[
\begin{aligned}
M_{1,*}(T_n)
&=8\int\frac{1-\cos(\omega T_n)}{\omega^2}\,\mu_*(d\omega)\\
&\leq4T_n^2\sum_{m>n}w_m
\leq CT_n^2r_{n+1}^{8/7}
\leq CT_n^{-34/7}.
\end{aligned}
\tag{12}
\]

Conversely, the log-free version of (3)–(6), applied to (11), gives $M_{1,*}(t)\geq ct^{-34/7}$ for all sufficiently large $t$. Thus (12) realizes the pointwise power forced by the scalar inputs. Its variance tends to zero on this sequence even though the same positive spectral window argument used for the physical chain gives growing dyadic averages of order at least $T^{2/9}$.

The example has very sparse resonant frequencies. It is not asserted to satisfy the XXX chain's joint momentum-dependent current bounds, spatial locality, or any exact source overlap identity beyond the displayed scalar normalization. It isolates what the fixed-bond Abel bounds alone can and cannot imply.

## Consequence for the two-seam route

The current-spectrum attempt's pointwise $M_2$ theorem remains a valid new input, with its original stronger time quantifier. Its positive exponent does not transfer to $M_1$ by changing the name of the current spectrum. The local response vanishes at low frequency, and its present exponent interval permits the recurrences above.

A growing pointwise bound for the actual fixed-bond or separated-current variance would therefore need more than (1): a sharper Abel exponent, quantitative nonresonance, or genuinely joint momentum/source information that excludes the scalar countermodel. The complete two-seam echo retains such shared spatial information, but its asymptotic has not been evaluated. No conclusion about the truth or failure of the KPZ profile follows from the spectral countermodel.
