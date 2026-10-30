# Quantitative current range approximation

Date: 2026-10-29. Status: analytic microscopic bound, not independently reviewed. No numerical computation was performed. The Hamiltonian, tracial ensemble, and thermodynamic-first convention are those of the input.

The exact boundary-force Gram admits a uniform finite-spin comparison. This turns the qualitative current range closure into the explicit bounds

\[
\boxed{
z\widetilde G(z)=O\!\left(\frac1{\log(1/z)}\right),
\qquad
M_2(t)=O\!\left(\frac{t^2}{\log t}\right).
}
\tag{1}
\]

The second estimate is pointwise in physical time and uses the integrated-current identity directly. A uniform momentum version also proves that the spin profile is frozen on every length scale \(\ell(t)\gg t/\sqrt{\log t}\), in the input's Schwartz-test topology. None of these bounds identifies the KPZ exponent or profile. The logarithm here is a proved upper-bound rate; it is not asserted to be the physical transport asymptotic.

## Exact finite-spin input

Use the zero-momentum susceptibility Hilbert space and generator \(\delta=i[H,\cdot]\) constructed in [current range closure](current-range-closure.md). Fix one spin component, write \(j=j^z\), and set

\[
F_a=\delta B_a^z,\qquad
c_a=a^2-\frac14,
\qquad a\in\{1,3/2,2,\ldots\}.
\]

Every \(B_a^z\) belongs to the susceptibility generator domain at finite \(a\). The exact norm and current overlap are

\[
\|j\|_0^2=\frac18,
\qquad
\|B_a^z\|_0^2=\frac{c_a(2a^2-1)}3\leq\frac23a^4,
\]

\[
P_a:=(j,F_a)_0
=\frac{c_a(a^2-1)}{6a^4}
=\frac16-\frac5{24a^2}+\frac1{24a^4}.
\tag{2}
\]

For a pair of sizes, abbreviate \(A=a^{-2}\), \(B=b^{-2}\), and \(\kappa=\kappa_{ab}(0)\). The exact full force Gram, including its two nearest spatial contacts, is

\[
\boxed{
G_{ab}:=(F_a,F_b)_0
=\frac{A+B}{12}
\left[(2+A+B-AB)\kappa-4c_ac_bAB\right].
}
\tag{3}
\]

All force correlations beyond nearest neighbors vanish exactly. Formula (3) follows from a one-gate stationary contraction and does not require a uniform classical diffusion approximation; its derivation and domain justification are in the linked range-closure note.

Put \(r=\min(a,b)/\max(a,b)\). The [uniform finite-kernel estimate](finite-kernel-quadrature.md) proves

\[
0\leq\kappa^{\mathrm{cl}}-\kappa\leq\frac12,
\qquad
\kappa^{\mathrm{cl}}=ab\,m(r),
\]

\[
m(r)=\frac{1+r^2}{2r}
-\frac{(1-r^2)^2}{4r^2}\log\frac{1+r}{1-r},
\qquad m(1)=1.
\tag{4}
\]

The positive-coefficient expansion of the logarithm also gives

\[
0\leq\kappa\leq\kappa^{\mathrm{cl}}
\leq\frac43\min(a,b)^2.
\tag{5}
\]

Define the comparison force Gram and its residual kernel by

\[
G_{ab}^{\mathrm{cl}}=\frac{A+B}{6}\kappa^{\mathrm{cl}}
=\frac29[1+e(r)],
\qquad
e(r)=\frac34(r+r^{-1})m(r)-1.
\]

As proved in [linear carrier reconstruction](linear-carrier-reconstruction.md),

\[
\frac12r^2\leq e(r)\leq\frac45r^2,
\qquad e(1)=\frac12.
\tag{6}
\]

## Uniform finite-spin residual bound

For \(a,b\geq2\), the finite correction in (3) has a favorable sign. Indeed (5) implies

\[
(A+B-AB)\kappa\leq\frac83,
\qquad
4c_ac_bAB
=4(1-A/4)(1-B/4)\geq\frac{225}{64}>\frac83.
\]

Together with \(\kappa\leq\kappa^{\mathrm{cl}}\), this proves the entrywise comparison

\[
\boxed{G_{ab}\leq G_{ab}^{\mathrm{cl}}\qquad(a,b\geq2).}
\tag{7}
\]

Only this entrywise statement is used; no operator order between the two Gram matrices is claimed. The averaging coefficients below are nonnegative.

Set \(R_a=j-\tfrac34F_a\). Equations (2), (6), and (7) give, for every finite pair \(a,b\geq2\),

\[
\begin{aligned}
(R_a,R_b)_0
&=\frac18-\frac34(P_a+P_b)+\frac9{16}G_{ab}\\
&\leq\boxed{\frac18e(r)+\frac5{32}(a^{-2}+b^{-2})}.
\end{aligned}
\tag{8}
\]

Choose an integer \(a_{\min}\geq2\), a positive integer \(n\), and the exact allowed dyadic sizes

\[
a_i=a_{\min}2^i,\qquad 0\leq i<n,
\qquad a_{\max}=a_{\min}2^{n-1}.
\]

Define the finite primitive and its residual by

\[
b_{n,a_{\min}}=\frac3{4n}\sum_{i=0}^{n-1}B_{a_i}^z,
\qquad r_{n,a_{\min}}=j-\delta b_{n,a_{\min}}.
\tag{9}
\]

The diagonal value \(e(1)=1/2\), the off-diagonal bound in (6), and the geometric sum give

\[
\frac1{n^2}\sum_{i,j}e(2^{-|i-j|})
\leq\frac1{n^2}
\left[\frac n2+\frac85\sum_{h=1}^{n-1}(n-h)4^{-h}\right]
\leq\frac{31}{30n}.
\]

Also \(\sum_i a_i^{-2}\leq4/(3a_{\min}^2)\). Averaging (8) therefore proves the entirely finite-parameter estimate

\[
\boxed{
\|r_{n,a_{\min}}\|_0^2
\leq E_{n,a_{\min}}
:=\frac{31}{240n}+\frac5{12n a_{\min}^2}.
}
\tag{10}
\]

In particular, a fixed \(a_{\min}\geq2\) suffices to prove range closure as \(n\to\infty\). No common-scale limit is necessary. For the primitive, (2) and the triangle inequality yield

\[
\begin{aligned}
\|b_{n,a_{\min}}\|_0
&\leq\frac3{4n}\sqrt{\frac23}\sum_i a_i^2\\
&=\sqrt{\frac23}\frac{a_{\max}^2}{n}(1-4^{-n}),
\end{aligned}
\]

so

\[
\boxed{
\|b_{n,a_{\min}}\|_0^2\leq\frac{2a_{\max}^4}{3n^2}.
}
\tag{11}
\]

## Current resolvent

Let \(\mathcal L\) be the self-adjoint generator with \(\delta=i\mathcal L\), and let \(\mu\) be the positive current spectral measure. Then

\[
\widetilde G(z)=\int\frac{z}{z^2+\omega^2}\,\mu(d\omega),
\qquad z>0.
\]

The contraction \(S_z=z(z^2+\mathcal L^2)^{-1/2}\) obeys

\[
\sqrt{z\widetilde G(z)}=\|S_zj\|_0,
\qquad
\|S_z\delta b\|_0\leq z\|b\|_0.
\]

Applying (9)–(11) proves, for every admissible finite choice of cutoffs,

\[
\boxed{
z\widetilde G(z)
\leq\left[
\sqrt{E_{n,a_{\min}}}
+\sqrt{\frac23}\frac{z a_{\max}^2}{n}
\right]^2.
}
\tag{12}
\]

For sufficiently small \(z\), set \(L=\log(1/z)\), take \(a_{\min}=\lceil\sqrt L\rceil\), and choose

\[
n=1+\left\lfloor
\log_2\frac{z^{-1/2}}{a_{\min}}
\right\rfloor.
\tag{13}
\]

Then \(a_{\max}\leq z^{-1/2}\), \(n\sim L/(2\log2)\), and the primitive term in (12) is \(O(n^{-1})\), smaller than the residual norm \(O(n^{-1/2})\). Thus

\[
\boxed{
\limsup_{z\downarrow0}
\log(1/z)\,z\widetilde G(z)
\leq\frac{31\log2}{120}.
}
\tag{14}
\]

The explicit constant is an upper bound from this trial family; optimality is not claimed. Since the filter in \(z\widetilde G(z)\) is at least \(1/2\) on \([-z,z]\), one also obtains

\[
\limsup_{z\downarrow0}\log(1/z)\,\mu([-z,z])
\leq\frac{31\log2}{60}.
\tag{15}
\]

## Pointwise second-moment bound

Let \(U_t=e^{t\delta}\). The exact integrated-current identity is

\[
M_2(t)=4\left\|\int_0^tU_sj\,ds\right\|_0^2.
\]

Because the finite primitive in (9) lies in the generator domain,

\[
\int_0^tU_sj\,ds
=U_tb-b+\int_0^tU_sr\,ds.
\]

Unitarity, (10), and (11) prove directly

\[
\boxed{
\frac{M_2(t)}{t^2}
\leq4\left[
\sqrt{E_{n,a_{\min}}}
+2\sqrt{\frac23}\frac{a_{\max}^2}{nt}
\right]^2
\qquad(t>0).
}
\tag{16}
\]

Choose \(L=\log t\), \(a_{\min}=\lceil\sqrt L\rceil\), and
\(n=1+\lfloor\log_2(\sqrt t/a_{\min})\rfloor\). The same calculation as in (13)–(14) yields

\[
\boxed{
\limsup_{t\to\infty}
\log t\,\frac{M_2(t)}{t^2}
\leq\frac{31\log2}{30}.
}
\tag{17}
\]

No Tauberian argument, nonnegativity of the spatial correlation, or pointwise decay of the current correlation is used. The auxiliary cutoff may depend on the observation time because (16) is an exact bound for every finite cutoff at that time.

## Uniform momentum estimate

The same finite trial works in every translation fiber. For centered exponentially localized densities, use

\[
(A,B)_k=\sum_xe^{-ikx}\tau(A_0^\dagger B_x),
\qquad k\in[-\pi,\pi].
\]

The fiber norms are positive semidefinite, and their quotient completions carry the physical unitary dynamics. The fixed-auxiliary domain argument from current range closure holds in these fibers: its absolute density and differentiated-density sums bound all phases uniformly. Thus the finite trial vectors below lie in the fiber generator domains.

Shift each primitive one site to the right to align its leading force with \(j_0\), and define

\[
b(k)=\frac3{4n}\sum_i B_{a_i,1}^z(k),
\qquad r(k)=j(k)-\delta b(k).
\]

The exact current-force contacts in the range-closure note give

\[
P_a(k):=(j,F_{a,1})_k
=\frac{c_a}{6a^2}-\frac{c_a}{6a^4}e^{ik},
\]

\[
\operatorname{Re}P_a(k)
=P_a+\frac{c_a}{6a^4}(1-\cos k).
\tag{18}
\]

Let \(J_{ab}\) be minus the sum of the two nearest force contacts. Equations (3) and the exact contact formulas imply

\[
J_{ab}=\frac{A+B}{12}
\left[4c_ac_bAB-(A+B-AB)\kappa\right],
\qquad 0\leq J_{ab}\leq\frac{A+B}{3}
\tag{19}
\]

for \(a,b\geq2\). The lower bound is the same favorable sign used in (7). The upper bound follows from \(c_ac_bAB\leq1\), \(\kappa\geq0\), and \(A+B-AB\geq0\).

In the double average the two oriented contact coefficients are equal, because exchanging labels exchanges the contacts. Hence the averaged force norm at momentum \(k\) equals its zero-momentum value plus
\((1-\cos k)n^{-2}\sum_{i,j}J_{a_i a_j}\). Combining this with (18) gives the exact residual identity

\[
\begin{aligned}
\|r(k)\|_k^2-\|r(0)\|_0^2
=(1-\cos k)\left[
\frac9{16n^2}\sum_{i,j}J_{a_i a_j}
-\frac1{4n}\sum_i\frac{c_{a_i}}{a_i^4}
\right].
\end{aligned}
\tag{20}
\]

In particular, using (19) and discarding the nonpositive last term,

\[
\|r(k)\|_k^2
\leq E_{n,a_{\min}}
+\frac{2(1-\cos k)}{3n a_{\min}^2}
\leq\boxed{
E^*_{n,a_{\min}}
:=\frac{31}{240n}+\frac7{4n a_{\min}^2}}.
\tag{21}
\]

This is uniform in \(k\). The static single-carrier spectral density is

\[
\|B_a^z(k)\|_k^2
=\frac{c_a}{3}\frac{1-r_a^2}{1-2r_a\cos k+r_a^2}
\leq\|B_a^z(0)\|_0^2.
\]

Consequently the primitive estimate (11) is uniform in momentum as well.

For the physical Pauli density \(q_x=\sigma_x^z\), let
\(F(k,t)=4\sum_xC(x,t)e^{-ikx}\), as in [the exact correlation note](exact-structure.md). The microscopic continuity equation and unitarity give an exact positive identity in each fiber:

\[
\begin{aligned}
2[1-F(k,t)]
&=\|U_tq(k)-q(k)\|_k^2\\
&=4\lambda(k)\left\|\int_0^tU_sj(k)\,ds\right\|_k^2,
\qquad \lambda(k)=4\sin^2(k/2).
\end{aligned}
\tag{22}
\]

Here \(F(k,t)\) is real by reflection and tracial symmetry. The two factors of two in (22) follow from \(q=2S^z\) and \(\delta S_x^z=j_{x-1}-j_x\).

Equations (11), (21), and the fiber version of the integrated primitive identity therefore prove

\[
\boxed{
0\leq1-F(k,t)
\leq2\lambda(k)t^2
\left[
\sqrt{E^*_{n,a_{\min}}}
+2\sqrt{\frac23}\frac{a_{\max}^2}{nt}
\right]^2.
}
\tag{23}
\]

Choosing the time-dependent cutoffs used for (17), the error term is uniform over the whole momentum circle, and

\[
\boxed{
0\leq1-F(k,t)
\leq\min\!\left\{2,
\left[\frac{31\log2}{60}+o(1)\right]
\frac{\lambda(k)t^2}{\log t}\right\}.
}
\tag{24}
\]

The \(o(1)\) depends only on \(t\), not on \(k\). Thus (24) controls the full characteristic multiplier directly; it is not inferred from a spatial moment of a signed correlation kernel.

## Frozen profile above the logarithmic length bound

Let \(\ell(t)>0\) satisfy

\[
\frac{t}{\ell(t)\sqrt{\log t}}\longrightarrow0.
\]

For every fixed \(p\), (24) and \(\lambda(p/\ell)\leq p^2/\ell^2\) give
\(F(p/\ell(t),t)\to1\), uniformly for \(p\) in compact sets. The exact bound \(|F|\leq1\) permits Fourier dominated convergence against any Schwartz test. Therefore

\[
\boxed{
4\sum_x C(x,t)\,
\varphi\!\left(\frac{x}{\ell(t)}\right)
\longrightarrow\varphi(0)
\qquad\bigl(\varphi\in\mathcal S(\mathbb R)\bigr).
}
\tag{25}
\]

For example, this applies to \(\ell(t)=t/(\log t)^\beta\) for every fixed \(\beta<1/2\). It strengthens the frozen Euler profile while preserving exactly the weak topology specified in the input. No positivity of \(C(x,t)\) is needed. The bound does not prove a frozen limit on the borderline scale \(t/\sqrt{\log t}\).

## Relation to the unresolved scaling problem

The [previous logarithmic Abel lower bound](charge-locality-rate.md) and (14) leave a wide interval of possible low-frequency behavior. In particular, this upper bound is consistent with the proposed KPZ scale and with many other subballistic scales. Its content is a quantitative suppression of the physical current's low-frequency spectral weight and of the ballistic second moment, obtained from an explicit microscopic generator-range approximation.

The favorable finite-spin sign in (7) is what makes this stronger than a compactness argument. It allows arbitrarily many dyadic auxiliary scales within one exact finite trial and controls their primitive cost. Determining the actual spin profile still requires the dynamical information absent from these static Gram estimates.
