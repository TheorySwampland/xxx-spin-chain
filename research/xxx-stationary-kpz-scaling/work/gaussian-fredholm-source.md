# Gaussian Fredholm source

Date: 2026-11-15. Status: a convergent full-series reorganization, not independently reviewed. No numerical simulation or quadrature was performed. The long-time KPZ profile remains unevaluated.

The actual rational generating series can be written as the expectation of one scalar Fredholm determinant on a fixed contour. Its auxiliary field is a static complex Gaussian field on four contour components. Its covariance, specified below, is independent of position, time and counting field. Both source families and every integration order are retained.

The expectation is absolutely integrable. This is stronger than a formal dual-field identity: expectation, the Fredholm expansion, counting differentiation and fixed-time subtraction can be interchanged. The proof retains the source alternants which gave [normal convergence of the original series](rational-series-convergence.md). The [physical endpoint identity](physical-rational-source.md) therefore makes the representation a fixed-time representation of the specified XXX source, relative to its adopted finite-temperature input.

Auxiliary-field Fredholm representations have a substantial history, including [Essler–Frahm–Izergin–Korepin, arXiv:hep-th/9406133v2](https://arxiv.org/abs/hep-th/9406133v2). The construction here is derived directly from the present rational coefficients; no asymptotic result for another ensemble is imported.

## Contour and kernel

Fix a sufficiently small $\epsilon>0$, as specified by the convergence proof below, and use

\[
w=c e^{i\theta},\quad c=\frac14;
\qquad q_0=\epsilon e^{i\vartheta},\quad
q_1=\frac\epsilon2e^{i\vartheta},
\qquad 0\leq\theta,\vartheta<2\pi.
\tag{1}
\]

All Hilbert-space measures below are the positive angular measure $d\theta/(2\pi)$. The complex factors $w$ and $q_\sigma$ from the original contour differentials are included explicitly in the vertex weights.

Let

\[
b(w)=\exp\!\left[-\frac{it}{2w(w-1)}\right]
\left(\frac{w}{w-1}\right)^m,
\qquad
g(w-q)=\frac1{(w-q)((w-q)^2-1)},
\]

\[
t_s(w,z)=\frac1{(w-z)(w-z+s)},
\qquad s\in\{-1,+1\},\quad \sigma\in\{0,1\}.
\tag{2}
\]

There are two row components $W_s$, both on the $w$ circle, and two source components $Q_\sigma$, on the $q_\sigma$ circles. Define the weights

\[
\alpha_s(w)=\frac{s w}{2}\,
\kappa^{\mathbf1_{s=+1}-1}b(w),
\qquad
\beta_\sigma(q)=q\,\kappa^\sigma b(q+\sigma)^{-1}.
\tag{3}
\]

The signs in $\alpha_s$ are part of the representation. They must be retained when taking the counting derivative.

Let $V_{W_s}(w)$ and $V_{Q_\sigma}(q)$ be the Gaussian multipliers constructed below. On $L^2$ of the single $w$ circle, set

\[
\boxed{
\begin{aligned}
\mathsf L^{V}_{\kappa,m,t}(w,w')
={}&\sum_{s=\pm1}\alpha_s(w)V_{W_s}(w)
\sum_{\sigma=0}^1
\int_0^{2\pi}\frac{d\vartheta}{2\pi}\,
t_s(w,q_\sigma+\sigma)\,
\beta_\sigma(q_\sigma)V_{Q_\sigma}(q_\sigma)
g(w'-q_\sigma).
\end{aligned}
}
\tag{4}
\]

For almost every auxiliary field this operator is trace class. The exact generating function is

\[
\boxed{
\mathcal Q_\kappa^{\rm rat}(m,t)
=\kappa^m\,\mathbb E\operatorname{Det}
\big(I-\mathsf L^{V}_{\kappa,m,t}\big).
}
\tag{5}
\]

Equation (5) holds for $m\geq0$, complex $t$, and $\kappa$ in a neighborhood of one. Its right side has no integration-order-dependent kernel or auxiliary dimension. The Gaussian expectation remains an essential operation.

## Exact pair interaction

The field is defined to reproduce the following symmetric pair factors. For two row vertices $x=(w,s)$ and $x'=(w',s')$,

\[
J_{WW}(x,x')
=\frac1{(w-w'+s)(w'-w+s')}.
\tag{6}
\]

For two source vertices $y=(q,\sigma)$ and $y'=(q',\sigma')$,

\[
J_{QQ}(y,y')=
\begin{cases}
\displaystyle\frac1{1-(q-q')^2},&\sigma=\sigma',\\[2mm]
\displaystyle-\frac1{(q-q')^2},&\sigma\ne\sigma'.
\end{cases}
\tag{7}
\]

For a row and a source vertex,

\[
J_{WQ}((w,s),(q,\sigma))
=(w-q-\sigma+s)(w-q-1+\sigma).
\tag{8}
\]

All these factors are finite and nonzero on the chosen contour components. The two source radii are different precisely where the second line of (7) occurs.

To derive them, expand each row of the first rational determinant into its $s=-1$ and $s=+1$ contributions. For a choice $s_1,\ldots,s_n$, its row prefactor is

\[
\prod_{j,k=1}^n
\frac{w_j-z_k+s_j}{w_j-w_k+s_j},
\]

and the remaining determinant is $\det[t_{s_j}(w_j,z_k)]$. Split each source as $z_k=q_k+\sigma_k$ and use the complete source factorization from [the contour note](rational-source-contour.md). The ordered source-pair factor can be written using

\[
f_{\sigma\sigma'}(d)=
\begin{cases}(d-1)^{-1},&\sigma=\sigma',\\d^{-1},&\sigma\ne\sigma'.\end{cases}
\]

Its diagonal entries contribute $(-1)^n$. The diagonal row factors contribute $\prod_j s_j$. The unordered pairs are exactly (6)–(8). Thus an order-$n$ coefficient is

\[
\begin{aligned}
\frac{\kappa^m(-1)^n}{(n!)^2}
\sum_{s_1,\ldots,s_n}\sum_{\sigma_1,\ldots,\sigma_n}
\int &\prod_j\frac{d\theta_j}{2\pi}\frac{d\vartheta_j}{2\pi}\,
\prod_j\alpha_{s_j}(w_j)\beta_{\sigma_j}(q_j)\\
&\times\det[t_{s_j}(w_j,q_k+\sigma_k)]\det[g(w_j-q_k)]
\prod_{i<j}J_{WW}(x_i,x_j)
\prod_{i<j}J_{QQ}(y_i,y_j)
\prod_{i,j}J_{WQ}(x_i,y_j).
\end{aligned}
\tag{9}
\]

This identity includes the original factor $2^{-n}$ through (3), both source contour assignments, all row choices, and their signs. In particular the pair factors are not independent scattering probabilities.

## Gaussian field with winding retained

Choose a symmetric logarithm $C(x,y)$ of $J(x,y)$ on the parameter intervals in (1). It is not necessary, or in general possible, to choose a globally periodic analytic logarithm. The following choices specify the winding explicitly.

For row pairs put $d=w-w'$ and

\[
C_{WW}=c_{ss'}-\log(1+s d)-\log(1-s'd),
\quad
c_{ss'}=\begin{cases}0,&s=s',\\ i\pi,&s\ne s'.\end{cases}
\tag{10}
\]

For same-family source pairs use $C_{QQ}=-\log(1-(q-q')^2)$. For a mixed pair write $a=\epsilon e^{i\vartheta_a}$ and $b=(\epsilon/2)e^{i\vartheta_b}$, independently of which argument comes first, and set

\[
\boxed{
C_{01}(a,b)
=2\log(1/\epsilon)+i\pi-2i\vartheta_a
-2\log(1-b/a).
}
\tag{11}
\]

This is symmetric as a kernel on the two labelled components. Its exponential is $-1/(a-b)^2$. The bounded argument term is a finite-rank kernel on the parameter intervals and keeps the angular winding.

For row-source pairs put $d=w-q$ and $\log w=\log c+i\theta_w$. A convenient table is

| $(s,\sigma)$ | $C_{WQ}$ |
| --- | --- |
| $(-1,0)$ | $2\log(1-d)$ |
| $(+1,0)$ | $i\pi+\log(1-d^2)$ |
| $(-1,1)$ | $\log2+i\pi+\log w+\log(1-d/2)+\log(1-q/w)$ |
| $(+1,1)$ | $2\log w+2\log(1-q/w)$ |

All other logarithms here are their convergent power series about one: $|w-w'|\leq1/2$, $|b/a|=1/2$, and the remaining ratios are smaller than one. These choices give $C(x,x)=0$ on each component.

There exists a centered complex Gaussian field $\phi$ with bilinear covariance

\[
\mathbb E[\phi(x)\phi(y)]=C(x,y)
\tag{12}
\]

and bounded measurable sample paths. This is a complex Gaussian field built from real independent Gaussian variables; $C$ need not be a positive Hermitian covariance. No positive-kernel assertion is made for $C$.

For completeness, the construction can be made explicit enough to give uniform bounds. Extract the only coefficient growing as $\epsilon\downarrow0$,

\[
c_\epsilon=2\log(1/\epsilon),
\]

and let independent standard real Gaussians $X,Y$ define the field

\[
\zeta_{Q_0}=\sqrt{c_\epsilon/2}(X+iY),\qquad
\zeta_{Q_1}=\sqrt{c_\epsilon/2}(X-iY),\qquad
\zeta_{W_s}=0.
\tag{13}
\]

Its covariance is $c_\epsilon$ between the two source components and zero within either one. The remaining covariance $C^{\rm rem}=C-\mathbb E\zeta\zeta$ has a symmetric separated-function expansion with coefficients whose square roots are absolutely summable, uniformly for small $\epsilon$.

To see the summability, expand the small-ratio logarithms. For example, expanding $(w-w')^k/k$ gives square-root coefficient sum at most $\sqrt{k+1}(2c)^{k/2}/\sqrt{k}$, summable in $k$. The mixed source logarithm has square-root coefficient sum $\sum_{k\geq1}2^{-{k}/2}/\sqrt{k}<\infty$. The argument terms and constants are finite rank. The other logarithms satisfy the same geometric bound.

A symmetric term $a[f(x)g(y)+g(x)f(y)]$, with bounded normalized $f,g$, is realized by

\[
\sqrt{a/2}\,[Z(f+g)+iW(f-g)],
\tag{14}
\]

using two new independent real standard Gaussians. The square-root summability makes the resulting series for a remainder field $\psi$ uniformly absolutely convergent almost surely. It gives

\[
\sup_x\mathbb E|\psi(x)|^2\leq C
\tag{15}
\]

with a constant independent of $\epsilon$. Set $\phi=\zeta+\psi$, with the two parts independent.

Define the Wick multiplier

\[
V(x)=\exp\big(\phi(x)-C(x,x)/2\big).
\tag{16}
\]

The chosen covariance has zero diagonal, but (16) states the required self-contraction convention explicitly. For every finite configuration,

\[
\boxed{
\mathbb E\prod_{j=1}^{N}V(x_j)
=\exp\left[\sum_{i<j}C(x_i,x_j)\right]
=\prod_{i<j}J(x_i,x_j).
}
\tag{17}
\]

Different admissible logarithm branches yield the same right side. The field is an auxiliary algebraic representation of the coherent weights, not a stochastic replacement for the quantum dynamics.

## Fredholm summation

First use the Hilbert space of all four contour components. Define the off-diagonal block operator

\[
\mathsf K^V=
\begin{pmatrix}0&\mathsf A^V\\ \mathsf B^V&0\end{pmatrix},
\]

\[
\mathsf A^V_{s\sigma}(w,q)
=t_s(w,q+\sigma)\beta_\sigma(q)V_{Q_\sigma}(q),
\qquad
\mathsf B^V_{\sigma s}(q,w)
=g(w-q)\alpha_s(w)V_{W_s}(w).
\tag{18}
\]

The undressed kernels are analytic on separated contour neighborhoods, hence trace class. Multiplication by a bounded measurable sample of $V$ preserves that property. The Fredholm expansion of $\operatorname{Det}(I+\mathsf K^V)$ has only balanced configurations with $n$ row and $n$ source vertices. Their coefficient is $(-1)^n/(n!)^2$ times the two determinants and vertex weights in (9). Taking expectation and using (17) gives exactly (9), once the interchange is justified below.

The standard block determinant identity gives

\[
\operatorname{Det}(I+\mathsf K^V)
=\operatorname{Det}(I-\mathsf A^V\mathsf B^V).
\]

Finally $\mathsf B^V$ factors through a single $w$-circle space: its dependence on the input row label occurs only in $\alpha_sV_{W_s}$. Applying $\operatorname{Det}(I-UV)=\operatorname{Det}(I-VU)$ to this factorization gives the scalar kernel (4). This proves the algebraic part of (5).

## Absolute expectation and growing order

It is not enough to apply the generic trace-norm bound $|\operatorname{Det}(I+K)|\leq e^{\|K\|_1}$ and average it: that would introduce an uncontrolled exponential of a lognormal variable. Instead use the source alternants in the Fredholm coefficients.

For a configuration with $\ell$ sources on $Q_0$ and $r$ on $Q_1$, $\ell+r=n$, the two undressed determinants in (9) obey

\[
|\det t\,\det g|
\leq n^n C^{n^2+n}
|\Delta(a)|^2|\Delta(b)|^2
\prod_{i,j}|b_j-a_i|.
\tag{19}
\]

This is the same column divided-difference estimate as in the original convergence proof, now applied before introducing pair interactions. Including the source contour factors $q$ in (3) gives the small-radius power

\[
\epsilon^{n^2-\ell r}\leq \epsilon^{3n^2/4}
\quad\text{as a suppression bound}.
\tag{20}
\]

For clarity, because $0<\epsilon<1$, the actual factor is bounded above by $\epsilon^{3n^2/4}$. The row and source phase weights cost at most $B(m,t,\epsilon)^n$, with

\[
B(m,t,\epsilon)\leq C e^{C|t|/\epsilon}(C/\epsilon)^m.
\]

The absolute Gaussian moment has a compatible bound. The real parts of both source fields in (13) equal $\sqrt{c_\epsilon/2}X$. There are exactly $n$ source vertices, so

\[
\mathbb E\exp\left(\sum\operatorname{Re}\zeta(x_j)\right)
=e^{c_\epsilon n^2/4}=\epsilon^{-n^2/2}.
\tag{21}
\]

There are $2n$ vertices altogether. By (15), the variance of the real Gaussian sum of their remainder fields is at most $Cn^2$. Hence

\[
\mathbb E\left|\prod_{j=1}^{2n}V(x_j)\right|
\leq e^{Cn^2+Cn}\epsilon^{-n^2/2}.
\tag{22}
\]

Combining (19)–(22), with the sector multiplicities and the factors $1/(n!)^2$, gives

\[
\boxed{
\mathbb E\,[\text{absolute order-}n\text{ Fredholm coefficient integral}]
\leq
\frac{n^n}{(n!)^2}
B_1(m,t,\epsilon)^n
\big(C_1\epsilon^{1/4}\big)^{n^2}.
}
\tag{23}
\]

Choose one sufficiently small fixed $\epsilon$ so that $C_1\epsilon^{1/4}<1$. The bound is summable uniformly on compact time sets and a counting neighborhood. Tonelli and Fubini then justify the expectation and every expansion in (5), and prove

\[
\mathbb E\big|\operatorname{Det}(I-\mathsf L^V_{\kappa,m,t})\big|<\infty.
\tag{24}
\]

The same estimate, with Cauchy's formula in $\kappa$, controls the spin Hessian. It also retains the previously obtained Gaussian order tail after a cutoff $n\geq C(1+m+|t|)+R$. Thus the representation is valid on the controlled growing-order window of [the hydrodynamic rational-window theorem](hydrodynamic-rational-window.md), without losing its absolute tail estimate.

## Spin source as a resolvent response

All counting-field dependence is explicit in (3). The scalar operator has the Laurent form

\[
\mathsf L_\kappa=\kappa^{-1}\mathsf L_{-1}
+\mathsf L_0+\kappa\mathsf L_{+1},
\tag{25}
\]

where the three random operators do not depend on $\kappa$. They correspond respectively to $(s,\sigma)=(-1,0)$, the two zero-charge choices, and $(+1,1)$. In particular,

\[
\mathsf L'_1=-\mathsf L_{-1}+\mathsf L_{+1},
\qquad \mathsf L''_1=2\mathsf L_{-1}.
\tag{26}
\]

For a sample with $I-\mathsf L_1$ invertible, let $R=(I-\mathsf L_1)^{-1}$ and $D=\operatorname{Det}(I-\mathsf L_1)$. Differentiating the Fredholm determinant gives the explicit source

\[
\begin{aligned}
q_2^{\rm rat}(m,t)=\mathbb E\,D\Big[{}
&m(m-1)-2m\operatorname{Tr}(R\mathsf L'_1)
+[\operatorname{Tr}(R\mathsf L'_1)]^2\\
&-\operatorname{Tr}(R\mathsf L'_1R\mathsf L'_1)
-\operatorname{Tr}(R\mathsf L''_1)\Big].
\end{aligned}
\tag{27}
\]

The squared trace means $[\operatorname{Tr}(R\mathsf L'_1)]^2$. At a zero of $D$, the whole bracket multiplied by $D$ is defined by the analytic determinant derivative. It must not be split into separately averaged singular resolvent terms. Equation (23) justifies the expectation of this complete derivative.

For positive separation the actual spin correlation can therefore be evaluated by

\[
4C(m,t)=2\Delta_m\left.\partial_\kappa^2
\left\{\kappa^m\mathbb E\left[
\operatorname{Det}(I-\mathsf L^V_{\kappa,m,t})
-\operatorname{Det}(I-\mathsf L^V_{\kappa,m,0})\right]\right\}\right|_{\kappa=1}.
\tag{28}
\]

The same auxiliary field is used in both terms. Time subtraction, counting differentiation, and the finite spatial difference all lie inside the justified expectation. The physical contact is restored by the susceptibility identity already used in the rational-window theorem.

## Remaining long-time task

Equation (5) is an actual all-order summation into a scalar Fredholm determinant with a time-independent auxiliary law. It is not a deterministic scalar Fredholm determinant: averaging its source response is still necessary. At $\kappa=1$, the expectation is exactly one because the original untwisted source determinant vanishes at each positive order, while the individual random determinant need not equal one.

The current bound controls expectation and growing-order tails but does not estimate the averaged resolvent response (27) in the window $m\asymp t^{2/3}$. The complex auxiliary fields retain interference and angular winding. Their law has not been replaced by a positive transport process or its mean. A useful next step is a long-time analysis of this averaged scalar operator, with the two source multipliers and their cross covariance retained. No Fredholm kernel limit identifying the Prähofer–Spohn function is established here.
