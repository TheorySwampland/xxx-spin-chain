# Uniform finite-spin mixed-kernel estimate

Date: 2026-10-29. Status: exact finite-spin contraction and analytic quadrature estimate, not independently reviewed. No numerical calculation was performed.

The mixed quadratic boundary-spin contraction is fixed exactly by the known mixed-spin kernel. Its continuum approximation has an error bounded uniformly in the ratio of the two auxiliary sizes. The corresponding equal-site force covariance differs from its classical value by at most \((a^{-2}+b^{-2})/12\). No uniform joint diffusion limit is assumed.

## Exact quadratic contraction

Let \(a,b\in\{1,3/2,2,\ldots\}\), with zero rapidity, and abbreviate

\[
c_a=a^2-\frac14,\qquad r_a=1-a^{-2},\qquad
\kappa_{ab}=\sum_\alpha\tau(B_a^\alpha B_b^\alpha).
\]

All boundary spins in a product are at the same spatial site. Define the symmetric tensors

\[
S_a^{\alpha\beta}=\frac12\{B_a^\alpha,B_a^\beta\},\qquad
T_a^{\alpha\beta}=c_a\delta_{\alpha\beta}-S_a^{\alpha\beta},\qquad
Q_a^{\alpha\beta}=S_a^{\alpha\beta}-\frac{c_a}{3}\delta_{\alpha\beta}.
\tag{1}
\]

The exact [one-gate recursion](joint-boundary-spin-law.md#exact-local-increment) is

\[
B_a'^\alpha=r_aB_a^\alpha+a^{-2}\sum_\beta\sigma^\beta T_a^{\alpha\beta}.
\tag{2}
\]

The fresh physical Pauli matrices commute with both old boundary algebras. Their normalized trace contracts two Pauli matrices to \(\delta_{\alpha\beta}\). Translation invariance therefore gives

\[
\kappa_{ab}=r_ar_b\kappa_{ab}
+\frac1{a^2b^2}\sum_{\alpha,\beta}
\tau(T_a^{\alpha\beta}T_b^{\alpha\beta}).
\]

Thus

\[
\boxed{
\sum_{\alpha,\beta}\tau(T_a^{\alpha\beta}T_b^{\alpha\beta})
=(a^2+b^2-1)\kappa_{ab}.
}
\tag{3}
\]

Since \(\sum_\alpha T_a^{\alpha\alpha}=2c_aI\), this also proves

\[
\boxed{
\sum_{\alpha,\beta}\tau(Q_a^{\alpha\beta}Q_b^{\alpha\beta})
=(a^2+b^2-1)\kappa_{ab}-\frac43c_ac_b.
}
\tag{4}
\]

These identities keep the displayed grouped order of the boundary variables and require no commutation between labels. For example, the exact same-label spin commutator also gives

\[
\sum_{\alpha,\beta}
\tau(B_a^\alpha B_a^\beta B_b^\alpha B_b^\beta)
=\left(a^2+b^2-\frac32\right)\kappa_{ab}-c_ac_b.
\tag{5}
\]

Reversing the two \(b\)-factors replaces \(-3/2\) by \(-1/2\). To see this, decompose each ordered pair into its symmetric part and \((i/2)\epsilon_{\alpha\beta\gamma}B^\gamma\), then contract the two epsilon tensors.

## Uniform quadrature bound

Assume \(a\leq b\), and put

\[
d=b-a,\qquad S=a+b,\qquad
f(r)=\frac{(r^2-d^2)(S^2-r^2)}r.
\]

The [exact mixed-spin kernel](mixed-spin-kernel.md) reads

\[
\boxed{
\kappa_{ab}=\frac1{4ab}
\sum_{j=1}^{2a-1}f(d+j).
}
\tag{6}
\]

When \(d=0\), define \(f(0)=0\); then \(f(r)=r(S^2-r^2)\). Although \(d\) and \(S\) can be half-integers, \(S-d=2a\) is an integer and the sum in (6) is exactly the interior part of a composite trapezoidal rule of mesh one. Both endpoint values are zero.

Let

\[
\kappa_{ab}^{\rm cl}=\frac1{4ab}\int_d^S f(r)\,dr.
\tag{7}
\]

For \(r>0\),

\[
f''(r)=-6r-\frac{2d^2S^2}{r^3}\leq0.
\tag{8}
\]

On every unit interval \([l,l+1]\), the integral minus the trapezoidal rule is

\[
\int_l^{l+1}\frac{(r-l)(l+1-r)}2\,[-f''(r)]\,dr.
\]

The kernel lies between zero and \(1/8\). Summing the intervals proves

\[
0\leq\kappa_{ab}^{\rm cl}-\kappa_{ab}
\leq\frac{f'(d)-f'(S)}{32ab}.
\tag{9}
\]

If \(d>0\), the endpoint derivatives are \(f'(d)=8ab\) and \(f'(S)=-8ab\). If \(d=0\), they are \(f'(0)=4a^2\) and \(f'(2a)=-8a^2\); the polynomial extension makes the same quadrature argument valid directly. Consequently

\[
\boxed{0\leq\kappa_{ab}^{\rm cl}-\kappa_{ab}\leq\frac12}
\qquad(a,b\geq1).
\tag{10}
\]

At \(a=b\), the sharper exact identities are \(\kappa_{aa}^{\rm cl}=a^2\) and \(\kappa_{aa}=a^2-1/4\).

Writing \(r=a/b\), direct integration in (7) gives

\[
\kappa_{ab}^{\rm cl}=ab\,m(r),
\qquad
m(r)=\frac{1+r^2}{2r}
-\frac{(1-r^2)^2}{4r^2}\log\frac{1+r}{1-r},
\qquad m(1)=1.
\tag{11}
\]

This is the mean relative angle of the stationary classical pair in [the joint boundary law](joint-boundary-spin-law.md). Its second moment \(m_2(r)=\mathbb E[(N_a\cdot N_b)^2]\) satisfies

\[
1+m_2(r)=(r+r^{-1})m(r).
\tag{12}
\]

Equation (12) follows either from its explicit angle density or by applying stationarity to the first power of the relative angle. It includes the coincident-label case \(m_2(1)=1\).

Equations (3), (10), and tracial Cauchy–Schwarz, \(0\leq\kappa_{ab}\leq\sqrt{c_ac_b}\leq ab\), now imply

\[
\boxed{
0\leq 1+m_2(r)
-\frac{(a^2+b^2-1)\kappa_{ab}}{a^2b^2}
\leq\frac{a^{-2}+b^{-2}}2+\frac1{ab}
\leq\frac2{a^2}.
}
\tag{13}
\]

In particular, the quadrupole contraction has the uniform estimate

\[
\left|
\frac1{a^2b^2}\sum_{\alpha,\beta}
\tau(Q_a^{\alpha\beta}Q_b^{\alpha\beta})
-\left(m_2(r)-\frac13\right)
\right|\leq\frac2{a^2}.
\tag{14}
\]

Indeed the difference in (14), up to sign, is the nonnegative expression in (13) minus
\((a^{-2}+b^{-2})/3-(12a^2b^2)^{-1}\), which lies in \([0,2/(3a^2)]\). For unordered sizes, replace \(a\) in (13)–(14) by \(\min(a,b)\).

## Equal-site physical force

Let \(\delta=i[H,\cdot]\) be the physical-time derivation. The exact [boundary time equation](boundary-spin-time-law.md) separates

\[
\delta B_{a,x}^\alpha=A_{a,x}^\alpha+I_{a,x}^\alpha,
\]

where

\[
A_{a,x}^\alpha=i[h_{x-1,x},B_{a,x}^\alpha],
\qquad
I_{a,x}^\alpha=-\frac1{2a^2}
\sum_{\beta,\gamma}\sigma_x^\beta
\epsilon_{\alpha\beta\gamma}B_{a,x+1}^\gamma.
\tag{15}
\]

The bond term contains a traceless Pauli matrix at \(x-1\), while the internal term is supported on \([x,\infty)\), so their cross covariance vanishes, including for different auxiliary labels. Inserting (2) into the bond term and tracing the two physical spins gives

\[
\tau(A_{a,x}^\alpha A_{b,x}^\alpha)
=\frac1{6a^2b^2}\sum_{\beta,\gamma}
\tau(T_a^{\beta\gamma}T_b^{\beta\gamma}).
\]

Here one uses \(\operatorname{tr}(i[h,\sigma^\beta]i[h,\sigma^\gamma])=\delta_{\beta\gamma}/2\), followed by rotational invariance. The internal term similarly has covariance \(\kappa_{ab}/(6a^2b^2)\). Thus the complete equal-site force Gram is exactly

\[
\boxed{
K_{ab}:=\tau(\delta B_{a,x}^\alpha\delta B_{b,x}^\alpha)
=\frac{(a^2+b^2)\kappa_{ab}}{6a^2b^2}.
}
\tag{16}
\]

The continuum value is \(K_{ab}^{\rm cl}=(1+m_2(a/b))/6\). Equation (10) gives the sharper force estimate

\[
\boxed{
0\leq K_{ab}^{\rm cl}-K_{ab}
\leq\frac{a^{-2}+b^{-2}}{12}.
}
\tag{17}
\]

The bound is uniform over all dyadic separations. If every auxiliary size in a finite average is at least \(A\), its averaged equal-site force error is at most \(1/(6A^2)\). Offsite force contractions and the norm of the trial primitive are separate inputs to a quantitative transport bound; they are not estimated here.
