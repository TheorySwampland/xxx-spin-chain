# Rational train fused residue

Date: 2026-11-15. Status: exact scalar contour theorem, not independently reviewed. No numerical quadrature or simulation was performed. This note evaluates the remaining fused-row integral of the source-integrated static spin weight derived in [the first source-coefficient note](rational-train-first-source-coefficient.md). The result establishes nonvanishing at every finite train length. It supplies no contour deformation or large-time resummation.

The [pair-train source calculation](rational-pair-train-source.md) independently obtains the length-two case, including its source integrations and its first dynamic jets. The present calculation addresses the arbitrary-length scalar expression.

## Fused weight

For integer $s\geq2$, define

\[
K_s=\frac{2s(s-1)(s+1)![(s-1)!]^2}{4^s},
\qquad
N_s(u)=\left(u+\frac s2\right)^2+\frac{s-2}{12},
\]

\[
\boxed{
M_s(u)=K_s\frac{N_s(u)}{[u(u-1)(u+s-1)(u+s)]^s}.
}
\tag{1}
\]

This is the source-integrated ordered train spin weight at time zero and spin separation $s-1$. Equation (1) is the input to the theorem below; its determinant and source-fusion derivation is given in [the companion calculation](rational-train-first-source-coefficient.md).

Let $0<\rho<1$ and orient the fused-variable circle positively. Its integral is

\[
R_s=\oint_{|u|=\rho}\frac{du}{2\pi i}\,M_s(u)
=\operatorname*{Res}_{u=0}M_s(u),
\tag{2}
\]

since the other possible poles are $1,1-s,-s$.

## Exact coefficient formula

Put

\[
a_s=\frac{(3s-2)(s+1)}{12},\qquad
A_s=\frac{s^2-3s+1}{s(s-1)},\qquad
B_s=\frac2s,\qquad
C_s=\frac1{s(s-1)}.
\tag{3}
\]

Define the coefficients $c_n^{(s)}$ by

\[
(1-A_su-B_su^2-C_su^3)^{-s}
=\sum_{n=0}^{\infty}c_n^{(s)}u^n,
\qquad c_n^{(s)}=0\quad(n<0).
\tag{4}
\]

Then the exact answer is

\[
\boxed{
R_s=\frac{(-1)^sK_s}{[s(s-1)]^s}
\left[a_sc_{s-1}^{(s)}+s c_{s-2}^{(s)}+c_{s-3}^{(s)}\right].
}
\tag{5}
\]

To prove (5), first expand $N_s(u)=u^2+su+a_s$. Next factor the three denominator terms that are nonzero at $u=0$:

\[
[(u-1)(u+s-1)(u+s)]^{-s}
=\frac{(-1)^s}{[s(s-1)]^s}
\left[(1-u)\left(1+\frac u{s-1}\right)\left(1+\frac us\right)\right]^{-s}.
\]

Their cubic product is exactly

\[
(1-u)\left(1+\frac u{s-1}\right)\left(1+\frac us\right)
=1-A_su-B_su^2-C_su^3.
\tag{6}
\]

The remaining factor is $u^{-s}$. Extracting the coefficient of $u^{s-1}$ after multiplication by $u^2+su+a_s$ proves (5).

## Finite sum and recurrence

The coefficients in (4) have the finite multinomial expression

\[
\boxed{
c_n^{(s)}
=\sum_{\substack{i,j,k\geq0\\i+2j+3k=n}}
\frac{(s)_{i+j+k}}{i!j!k!}
A_s^iB_s^jC_s^k,
}
\tag{7}
\]

where $(s)_q=s(s+1)\cdots(s+q-1)$ and $(s)_0=1$. Indeed, expand $(1-X)^{-s}=\sum_{q\geq0}(s)_qX^q/q!$ with $X=A_su+B_su^2+C_su^3$, then apply the multinomial theorem. Equation (7), substituted in (5), is a finite exact formula at any integer train length.

There is also a recurrence requiring only coefficients up to $s-1$:

\[
\boxed{
(n+1)c_{n+1}^{(s)}
=A_s(n+s)c_n^{(s)}
+B_s(n+2s-1)c_{n-1}^{(s)}
+C_s(n+3s-2)c_{n-2}^{(s)},
}
\tag{8}
\]

with $c_0^{(s)}=1$ and negative-index coefficients zero. Differentiate (4), multiply by $1-A_su-B_su^2-C_su^3$, and compare coefficients to obtain (8).

## Nonvanishing at every length

For $s\geq3$, all four numbers $a_s,A_s,B_s,C_s$ are strictly positive. In particular, the term $i=n,j=k=0$ in (7) proves

\[
c_n^{(s)}>0\qquad(n\geq0).
\]

The bracket in (5) is consequently strictly positive. Since $K_s>0$,

\[
\boxed{
(-1)^sR_s>0\qquad(s\geq3).
}
\tag{9}
\]

At $s=2$, $N_2(u)=(u+1)^2$ cancels the factor $(u+s-1)^s$. Thus

\[
M_2(u)=\frac{3}{2u^2(u-1)^2(u+2)^2},\qquad
R_2=\frac38>0.
\tag{10}
\]

The sign theorem therefore holds for every $s\geq2$. For a second explicit value, $s=3$ has $K_3=18$, $a_3=7/3$, $c_0^{(3)}=1$, $c_1^{(3)}=1/2$, and $c_2^{(3)}=13/6$. Formula (5) yields

\[
R_3=-\frac{17}{27}.
\tag{11}
\]

Equations (5) and (9) show that the fused-variable integral cannot annihilate any of the static weights (1). The alternating sign is an exact algebraic property at the fixed positive contour orientation. It is not a probability weight.

## Scope

The theorem concerns the scalar expression (1) and proves its contour integral is nonzero for arbitrarily large finite $s$. To apply this result to the master-equation coefficient, one must retain the determinant and source-fusion proof of (1), its original factorial and occupation normalization, and the specified ordering of row residues.

Even after those identities are established, the resulting ordered residues are not independent contributions to a physical correlation without a complete contour deformation. At time zero the separated physical spin correlation vanishes. Any decomposition containing these nonzero residues must therefore contain cancellations from its other residues and remaining contours. The theorem neither bounds those cancellations nor exchanges a sum over $s$ with a long-time or large-distance limit.
