# Thermal annulus and branch

Date: 2026-11-15. Status: a contour-extension lemma and a precise identification of the applicable high-temperature QTM theorem, not independently reviewed. No simulation or numerical quadrature was performed.

This note complements the local-circle auxiliary estimate and the thermal extension of [the rational series](rational-series-convergence.md). It does not repeat the contraction argument on that circle. Its analytic premise is the small-circle solution specified below. Its conclusion controls the entire region through which the thermal integration contour is moved, including all possible occupation poles there.

## Statement

Fix $0<c<b<1/2$, and an auxiliary physical field $h>0$. Let $\eta>0$ be small, or let $\eta=-i\gamma$ with $0<\gamma$ small. Write the scaled rapidity as $\lambda=\eta w$. Suppose the high-temperature nonlinear equation on $\Gamma_c=\{|w|=c\}$ has the selected solution

\[
A_{\beta,\eta}(w)=\log a_{\beta,\eta}(\eta w),
\qquad
\|A_{\beta,\eta}\|_{\Gamma_c}\leq M\beta,
\tag{1}
\]

with $M$ uniform for the parameter range under consideration. Use the branch of $\log(1+e^A)$ continuous from $\log2$.

Then its nonlinear-equation extension has the following properties for sufficiently small $\beta$, uniformly in small $|\eta|$:

* On the annulus $c\leq|w|$ inside the central canonical strip $|\operatorname{Re}w|\leq b$, $A=O(\beta)$ and $|1+e^A|\geq1$.
* All zeros of $1+a$ in that strip are confined to $|w|\leq C\beta$. The function $a=e^A$ has no zero or pole away from the thermal singularity at $w=0$ in the strip.
* The scaled linear kernel $\eta G(\eta w,\eta q)$ extends through the annulus without a thermal-root pole. Its only source pole in the central strip is at $w=q$; its dependence on $q$ is holomorphic for $q$ in a smaller source disk when $w$ lies on the integration contour.

Thus a fixed circle enclosing the source disk and the $O(\beta)$ thermal-root cluster can replace the canonical thermal contour. No thermal pole is discarded in this replacement.

## Nonlinear extension

At $J=1/4$, Sakai's equation (3.26) becomes

\[
A(w)=-\beta h-\beta d_\eta(w)
-\oint_{\Gamma_c}\frac{du}{2\pi i}\,
k_\eta(w-u)\log(1+e^{A(u)}),
\tag{2}
\]

where

\[
d_\eta(w)=\frac{\sinh^2\eta}{2\sinh(\eta w)\sinh(\eta(w+1))},
\qquad
k_\eta(v)=\frac{\eta\sinh(2\eta)}{\sinh(\eta(v+1))\sinh(\eta(v-1))}.
\tag{3}
\]

Take the fundamental periodic strip when $\eta>0$. In the massless case $\eta=-i\gamma$, the central strip is unbounded in $\operatorname{Im}w$, corresponding to the usual unbounded horizontal strip in $\lambda$.

For $|\operatorname{Re}w|\leq b$ and $u\in\Gamma_c$, the real parts of $w-u\pm1$ stay a fixed distance from zero. Their corresponding kernel poles lie outside the central strip because $b+c<1$. Consequently

\[
\oint_{\Gamma_c}k_\eta(w-u)\,du=0.
\tag{4}
\]

The logarithm in (2) may therefore be replaced by

\[
\log(1+e^{A(u)})-\log2=O(\beta).
\]

The scaled kernel is bounded uniformly in this region. For positive $\eta$, this follows from

\[
|\sinh(x+iy)|^2=\sinh^2x+\sin^2y
\]

and periodicity. For $\eta=-i\gamma$, the same identity gives a lower bound from $|\sin(\gamma\operatorname{Re}(w-u\pm1))|$, uniformly for small $\gamma$; the large-imaginary-rapidity direction only increases the hyperbolic part. The numerator of $k_\eta$ is $O(|\eta|^2)$, which cancels the two small-denominator scales.

Similarly, $d_\eta$ is uniformly bounded on the annulus $|w|\geq c$ inside this strip. Its only central-strip pole is at zero, which the annulus excludes; the shifted pole at $-1$ stays outside. Equation (2) now yields

\[
\sup_{\substack{|\operatorname{Re}w|\leq b\\|w|\geq c}}|A(w)|\leq C\beta.
\tag{5}
\]

Thus $|e^A-1|\leq C'\beta$ there, proving that $1+a$ cannot vanish in the contour-deformation region. This proves an annular statement, rather than extrapolating a boundary estimate by a maximum principle across the thermal essential singularity.

## Thermal root enclosure

The regular part of (2) is holomorphic on the disk $|w|<b$, and its norm is $O(\beta)$. The residue of $d_\eta$ at zero is

\[
r_\eta=\frac{\sinh\eta}{2\eta},
\qquad r_\eta\longrightarrow\frac12.
\]

Hence

\[
\boxed{
A(w)=-\frac{\beta r_\eta}{w}+\beta R_{\beta,\eta}(w),
\qquad
\|R_{\beta,\eta}\|_{|w|<b}\leq C.
}
\tag{6}
\]

The constant field contribution is part of the bounded regular function. If $1+a(w)=0$, then $A(w)=i\pi(2k+1)$ for an integer $k$, so $|A(w)|\geq\pi$. Equation (6) implies

\[
|w|\leq\frac{\beta|r_\eta|}{\pi-C\beta}\leq C_1\beta
\tag{7}
\]

for every such root in the disk. Together with (5), this confines every central-strip occupation pole to the stated cluster. It is not a claim that the cluster contains only finitely many roots after the Trotter limit. They may accumulate at the thermal essential singularity at zero.

Away from zero, (2) gives a single holomorphic logarithm $A$, so $a=e^A$ itself is finite and nonzero. The potentially crossed poles of $1/(1+a)$ are therefore precisely the zeros just enclosed. They must remain inside the compact contour, even though their location tends to zero as $\beta\downarrow0$.

## Linear kernel and compactification

Let

\[
\mathcal G_{\beta,\eta}(w,q)=\eta G_{\beta,\eta}(\eta w,\eta q),
\qquad
p_{\beta,\eta}(w)=\frac1{1+e^{A(w)}}.
\]

On the compact contour its defining equation is

\[
\mathcal G(w,q)
=t_\eta(q,w)
+\oint_{\Gamma_c}\frac{du}{2\pi i}\,
k_\eta(w-u)p_{\beta,\eta}(u)\mathcal G(u,q),
\tag{8}
\]

\[
t_\eta(q,w)=\frac{\eta\sinh\eta}{\sinh(\eta(q-w))\sinh(\eta(q-w+1))}.
\]

Assume the bounded inverse on the circle supplied by the local linear-kernel lemma. The inverse is independent of $q$, while the source is holomorphic for $|q|<\epsilon<c$. Thus $\mathcal G(w,q)$ is holomorphic in that source disk for $w\in\Gamma_c$. Its continuation to the canonical strip is defined by the same right side of (8). The integral term is holomorphic there, and the source term has only its pole $w=q$ in the central strip; the translated source pole is outside. In particular, zeros of $1+a(w)$ do not create poles of $\mathcal G$ itself. They enter the master equation through the separate occupation factor $p(w)$.

For positive $\eta$, periodicity on the rapidity cylinder proves compactification as in [the source contour theorem](rational-source-contour.md). The new ingredient is that (5) excludes additional occupation poles in the annulus.

For $\eta=-i\gamma$, work at each fixed $\gamma>0$ before sending it to zero. As $\operatorname{Re}\lambda\to\pm\infty$ within the canonical horizontal strip, the source and kernel in (8) decay exponentially, so $G(\lambda,\zeta)=O(e^{-2|\operatorname{Re}\lambda|})$. Also $a(\lambda)\to e^{-\beta h}$, making the occupation factor bounded. For one integration variable $\lambda_j$ tending to an end, with the others fixed, the first determinant is $O(e^{-n|\operatorname{Re}\lambda_j|})$: its own row contributes one such factor, and each other row acquires one factor from its denominator involving $\lambda_j$. The preceding rational/trigonometric product contributes $O(e^{n|\operatorname{Re}\lambda_j|})$, while the second determinant supplies the exponential decay from the $j$th row of $G$. The phase remains bounded at that end. Thus the complete one-variable integrand is $O(e^{-2|\operatorname{Re}\lambda_j|})$.

In the iterated canonical-contour formula this permits closing that variable and replacing its contour by the small circle; repeat for each remaining variable. The thermal-root enclosure ensures that the deformation crosses no occupation pole. This is a fixed-coefficient contour statement. It does not claim a bound uniform in $n$ from the end-decay estimate; that bound belongs to the separate compact-series argument.

## Physical branch

The required primary result is [Göhmann–Goomanee–Kozlowski–Suzuki, arXiv:1811.12020v2](https://arxiv.org/html/1811.12020v2), with its version fixed to 2019-01-23. Theorem 5.4 proves high-temperature fixed-point uniqueness and convergence in the Trotter number. Theorem 6.1 identifies the branch with no auxiliary particle or hole sources, whose limiting logarithm at $\beta=0$ is zero, with the simple dominant quantum-transfer eigenvalue. Its equation (6.3) gives the small-circle $O(\beta)$ behavior. These results select the physical branch; closeness of a formal solution to one is not being used as a substitute for that selection.

The paper uses $\eta=-i\zeta$, generic $0<\zeta<\pi$, in equation (1.11), and assumes $h>0$. Its limiting equation (1.14) agrees exactly with Sakai's (3.26): $\sinh^2\eta=-\sin^2\zeta$ and the kernel factor $-\sinh(2\eta)/(2\pi i)$ becomes $\sin(2\zeta)/(2\pi)$. Both use the same $J$ and the drive $-\beta h$. The scalar difference between their Hamiltonian conventions changes the free energy but not this auxiliary equation. This equation matching allows the unique local small-circle branch to be identified with the physical one at each fixed generic massless anisotropy, after using the same contour and logarithm convention.

No uniform-in-$\zeta$ physical-branch theorem is quoted. It is unnecessary for the sequential endpoint route: first take $\beta\downarrow0$ at fixed generic $\zeta>0$, then take $\zeta\downarrow0$ using the compact endpoint series and continuity of finite-time local dynamics. The theorem's stated extension to $|\Delta|\geq1$ need not be invoked.

Nor is a zero-field extension of its hypothesis needed. Keep any fixed $h>0$ while taking $\beta\downarrow0$. The Zeeman term commutes with each longitudinal spin and with the zero-field Hamiltonian, so longitudinal Heisenberg dynamics is unchanged. The Gibbs state tends to the full product trace, $\beta h\to0$, and the mean magnetization tends to zero. Thus this auxiliary approximation reaches the exact ensemble in the input without introducing a magnetic-field scaling into its long-time statement.

The annulus argument above supplies the missing geometric implication of a small-circle auxiliary bound. Combining it with an all-order compact-series limit and Sakai's finite-temperature source identity is a route to physical endpoint identification. It supplies neither that entire combination by itself nor the subsequent KPZ asymptotic.
