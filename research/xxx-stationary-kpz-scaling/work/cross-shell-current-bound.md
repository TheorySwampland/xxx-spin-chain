# Midpoint-current obstruction for the full high-spin tail

Date: 2026-10-29. Status: analytic consequence of the exact transfer-charge Gram and endpoint identities; not independently reviewed outside this exploration. No numerical integration or simulation was performed.

## Result

Let \(\mathcal K_n\) be the closed susceptibility span of the transfer charges with auxiliary spins \(s=1/2,1,\ldots,n/2\) and arbitrary real spectral parameter. Write

\[
\mathcal E_n=\mathcal K_n\ominus\mathcal K_{n-1},\qquad
\mathcal K=\overline{\bigcup_n\mathcal K_n},\qquad
\mathcal H_{\geq N}=\mathcal K\ominus\mathcal K_{N-1}.
\]

Let \(P_{\geq N}\) be the orthogonal projection onto \(\mathcal H_{\geq N}\). For the bounded endpoint operator \(B=-iT^\dagger\) from [the shell-current calculation](shell-current-bound.md),

\[
\boxed{\|P_{\geq N}BP_{\geq N}\|\leq\frac{C}{N}.}
\tag{1}
\]

One crude explicit choice is \(C=419\) for \(N\geq8\). The constant is not optimized. Consequently the full midpoint-gauge current obeys, uniformly over the entire orthogonal high-spin tail,

\[
\boxed{
\|j_{\mathrm{mid}}(q)\|^2
\geq\left(\frac14-\frac{2C^2}{3N^2}\right)\|q\|^2,
\qquad q\in\mathcal H_{\geq N}.
}
\tag{2}
\]

In particular,

\[
\liminf_{N\to\infty}\inf_{0\ne q\in\mathcal H_{\geq N}}
\frac{\|j_{\mathrm{mid}}(q)\|^2}{\|q\|^2}\geq\frac14.
\tag{3}
\]

This extends the [single-shell result](shell-current-bound.md) to arbitrary combinations of shells, including arbitrary spectral smearing. It excludes a vanishing relative midpoint-current cost obtained by cancellation between high-spin shells after exact projection away from all lower spins. It does not constrain a different density gauge or a family retaining a nonvanishing lower-spin component.

Combining this tail estimate with finite-cutoff spectral inversion gives a [strictly positive midpoint-current lower bound on the entire transfer span](midpoint-peripheral-spectrum.md), including families retaining lower-spin components. The density-gauge limitation remains.

## Exact inverse innovation

Use the rescaled charges \(Y_n(\lambda)\) with shifted auxiliary spin \(a=(n+1)/2\), whose Gram and orthogonalization are established in [the static-capacity calculation](static-charge-capacity.md). In Fourier frequency \(k\), put \(x=e^{-|k|}\) and

\[
D_n(x)=n(n+1)-(n-1)(n-2)x.
\]

The innovation is

\[
Z_n=Y_n-p_nY_{n-1}+r_nY_{n-2},\qquad
p_n=\sqrt{x}\,P_n(x),\quad r_n=xR_n(x),
\]

\[
P_n(x)=\frac{2n^2[(n+2)-(n-2)x]}{(n+1)D_n(x)},\qquad
R_n(x)=\frac{(n-1)D_{n+1}(x)}{(n+1)D_n(x)}.
\tag{4}
\]

Here \(Z_1=Y_1\), and nonexistent indices are absent. The diagonal Fourier Gram is \(\pi\kappa_n(k)\), where

\[
\kappa_n(k)=\frac{n^2}{(n+1)^2}e^{-|k|}
\frac{D_{n+1}(e^{-|k|})}{D_n(e^{-|k|})},\qquad
\frac14e^{-|k|}\leq\kappa_n(k)\leq e^{-|k|}.
\tag{5}
\]

The bounds follow from \(1\leq D_{n+1}/D_n\leq(n+2)/n\). The inverse innovation has the explicit form

\[
Y_n(k)=\sum_{m=1}^n A_{nm}(k)Z_m(k),
\]

\[
\boxed{
A_{nm}(k)=e^{-(n-m)|k|/2}F_{nm}(x),\qquad
F_{nm}(x)=\frac{m+1}{n+1}
\frac{(n-m+1)[nL_m(x)+2(m+1)]}{D_{m+1}(x)},
}
\tag{6}
\]

where \(L_m(x)=(m+1)-(m-1)x\). To verify (6), conjugate the homogeneous recurrence by \(Y_n=x^{n/2}g_n/(n+1)\). It becomes

\[
D_n(x)g_n-2n[(n+2)-(n-2)x]g_{n-1}
+D_{n+1}(x)g_{n-2}=0.
\tag{7}
\]

Two independent solutions are \(g_n=n(n+2)\) and \(g_n=(1-x)n+2\). The combination satisfying \(A_{mm}=1\) and \(A_{m-1,m}=0\) gives (6).

For later estimates, set \(M_m(x)=(m+1)+(m-1)x\). Polynomial division gives

\[
F_{nm}(x)=\frac{m+1}{D_{m+1}(x)}
\left[L_m(x)(n-m)+2(m+1)-\frac{mM_m(x)}{n+1}\right].
\tag{8}
\]

Extend this formula to \(F_{m-1,m}=0\). For \(j\geq m\),

\[
F_{jm}-F_{j-1,m}
=\frac{m+1}{D_{m+1}(x)}
\left[L_m(x)+\frac{mM_m(x)}{j(j+1)}\right].
\]

This increment is positive, equals one at \(j=m\), and decreases with \(j\). Hence

\[
0\leq F_{nm}\leq n-m+1,\qquad
0\leq F_{jm}-F_{j-1,m}\leq1.
\tag{9}
\]

## Off-diagonal kernel

The exact eigenvector relation is

\[
BY_n(\lambda)=c_n(\lambda)Y_n(\lambda),\qquad
c_n(\lambda)=\frac{\lambda}{\lambda^2+(n+1)^2/4},
\]

\[
\widehat c_n(d)=-i\pi\operatorname{sgn}(d)e^{-(n+1)|d|/2},
\tag{10}
\]

with Fourier convention \(\widehat f(k)=\int e^{-ik\lambda}f(\lambda)d\lambda\). Since every \(\mathcal K_n\) is invariant under \(B\), the shell matrix has entries only for target index \(m\leq n\). In the coefficient representation with norm \(\sum_n\int\kappa_n(k)|f_n(k)|^2dk\), its unnormalized integral kernel is

\[
\frac1{2\pi}\left[
A_{nm}(k)\widehat c_n(k-p)
-p_n(p)A_{n-1,m}(k)\widehat c_{n-1}(k-p)
+r_n(p)A_{n-2,m}(k)\widehat c_{n-2}(k-p)
\right].
\tag{11}
\]

Absent inverse coefficients are zero. Passing to unweighted \(\ell^2(L^2)\) multiplies (11) by \(\sqrt{\kappa_m(k)/\kappa_n(p)}\).

Consider \(n>m\). Write

\[
t=|k|,\quad u=|p|,\quad\delta=|k-p|,\quad
x=e^{-t},\quad y=e^{-u},\quad
h=\frac{t+\delta-u}{2}\in[0,\delta].
\]

After extracting the common factor
\(-i\operatorname{sgn}(k-p)e^{-(n-m)t/2}e^{-(n+1)\delta/2}/2\), the bracket in (11) is

\[
\mathcal R_{nm}
=F_{nm}(x)-e^hP_n(y)F_{n-1,m}(x)
+e^{2h}R_n(y)F_{n-2,m}(x).
\tag{12}
\]

First set \(h=0\). Applying the recurrence (7) at parameter \(y\) to the two polynomial solutions at parameter \(x\) gives the exact residual

\[
\mathcal R^{(0)}_{nm}
=-\frac{4(m+1)(m^2-1)(x-y)}
{(n+1)D_{m+1}(x)D_n(y)}.
\tag{13}
\]

The \(n(n+2)\) solution is annihilated at every parameter; the residual on \((1-x)n+2\) is \(4(x-y)\). Equation (13) also holds for \(n=m+1\), because \(F_{m-1,m}=0\). Since \(D_{m+1}\geq4m+2\), \(D_n\geq4n-2\), and \(|x-y|\leq\delta\),

\[
|\mathcal R^{(0)}_{nm}|\leq\frac\delta3.
\tag{14}
\]

For \(n\geq2\), direct subtraction in (4) gives

\[
0\leq P_n(y)\leq2,\qquad 0\leq R_n(y)\leq1,
\]

\[
2R_n(y)-P_n(y)
=-\frac{2[(n+2)+ny]}{(n+1)D_n(y)},\qquad
|2R_n-P_n|\leq\frac2n.
\tag{15}
\]

Using (9), including the adjacent-shell case,

\[
|-P_nF_{n-1,m}+2R_nF_{n-2,m}|
\leq2|F_{n-1,m}-F_{n-2,m}|
+\frac2nF_{n-2,m}\leq4.
\]

Expand (12) around \(e^h=1\):

\[
\mathcal R_{nm}=\mathcal R^{(0)}_{nm}
+(e^h-1)(-P_nF_{n-1,m}+2R_nF_{n-2,m})
+(e^h-1)^2R_nF_{n-2,m}.
\]

The estimates \(e^h-1\leq\delta e^\delta\) and \(F_{n-2,m}\leq n\) now imply

\[
|\mathcal R_{nm}|\leq(5\delta+n\delta^2)e^{2\delta}.
\tag{16}
\]

By (5), the metric ratio is at most \(2e^{\delta/2}\), cancelling the factor \(1/2\) in (11). Thus the normalized off-diagonal kernel \(\mathsf B_{mn}\) satisfies, for \(n>m\) and \(n\geq8\),

\[
\boxed{
|\mathsf B_{mn}(k,p)|
\leq(5\delta+n\delta^2)e^{-n\delta/4}.
}
\tag{17}
\]

Indeed, before dropping the additional factor \(e^{-(n-m)t/2}\leq1\), the remaining exponential is \(e^{-(n-4)\delta/2}\leq e^{-n\delta/4}\). This estimate retains the two cancellations that a termwise bound on the inverse coefficients would miss.

## Tail Schur estimate

Integration of the right side of (17) over either frequency gives

\[
\int_{\mathbb R}(5|d|+n|d|^2)e^{-n|d|/4}dd
=\frac{416}{n^2}.
\tag{18}
\]

For the strictly off-diagonal tail \(n>m\geq N\geq8\), the row and column bounds are therefore

\[
\sup_k\sum_{n>m}\int|\mathsf B_{mn}(k,p)|dp
\leq416\sum_{n>m}\frac1{n^2}\leq\frac{416}{m},
\]

\[
\sup_p\sum_{N\leq m<n}\int|\mathsf B_{mn}(k,p)|dk
\leq\frac{416(n-N)}{n^2}\leq\frac{416}{n}.
\]

Schur's test gives an off-diagonal operator norm at most \(416/N\). The diagonal shell estimate already proved in [the shell-current note](shell-current-bound.md) is

\[
\|P_nBP_n\|\leq\frac{2\sqrt{R_n^*}}n,\qquad
R_n^*=\frac{(n+2)(2n-1)}{n(2n+1)}\leq\frac65.
\]

Its tail norm is less than \(3/N\). Adding the two parts proves (1), with the stated explicit constant. The derivation first applies to finite shell sums with smooth frequency coefficients and extends by density; boundedness of the original endpoint operator identifies the extension with \(P_{\geq N}BP_{\geq N}\).

## Current consequence

Put \(B_{\geq N}=P_{\geq N}BP_{\geq N}\). The exact endpoint identity for all transfer-span vectors is

\[
\|j_{\mathrm{mid}}(q)\|^2
=\frac14\|q\|^2+\frac32\|Bq\|^2
+2\operatorname{Re}(q,B^2q)+\frac14\|P_2q\|^2,
\tag{19}
\]

where \(P_2\) denotes exact spatial span two, not the second auxiliary-spin shell. For \(q\in\mathcal H_{\geq N}\), invariance of \(\mathcal K_{N-1}\) implies

\[
(q,B^2q)=(q,B_{\geq N}^2q),\qquad
\|Bq\|\geq\|B_{\geq N}q\|.
\]

Set \(b=\|B_{\geq N}\|\) and \(z=\|B_{\geq N}q\|\). Dropping the last nonnegative term in (19) and completing the square gives

\[
\|j_{\mathrm{mid}}(q)\|^2
\geq\frac14\|q\|^2+\frac32z^2-2b\|q\|z
\geq\left(\frac14-\frac23b^2\right)\|q\|^2.
\]

Together with (1), this proves (2) and (3). Thus exact static orthogonalization and cross-shell cancellation do not supply a slow full current in this fixed midpoint gauge. The linked global extension also excludes evading this obstruction by retaining lower-spin components. A successful slow-current construction must use additional dynamical control, a different density gauge, or directions outside the specified transfer span. This result does not establish or refute the stationary KPZ scaling limit.
