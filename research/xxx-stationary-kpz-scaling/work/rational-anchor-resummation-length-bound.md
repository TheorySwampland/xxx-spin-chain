# Length bound for the complete-train anchor sum

Date: 2026-11-15. Status: exact generating function and uniform multiplier bound, not independently reviewed. No numerical calculation was performed. The negative-anchor stopping family and the remaining source weight are not bounded by this result.

The [complete-train anchor resummation](rational-complete-train-anchor-resummation.md) supplies the exact multiplier for a terminal free train of length $L\geq2$,

\[
\mathcal A_L(v;q)=
\sum_{h\geq0}a_{L,h}
\frac{P_q(v)P_q(v+1)}{P_q(v+h)P_q(v+h+1)},
\quad
a_{L,h}=\frac1{4^h}
\frac{(L+h)!(L+h+1)!}{h!(h+1)!L!(L+1)!}.
\tag{1}
\]

Here $P_q(x)=\prod_{j=1}^L(x-q_j)$ uses the surviving common source coordinates. All positive-anchor history multiplicities and their crossing signs have already been included in $a_{L,h}$. This note evaluates the sharp source-independent majorant of (1), uniformly in terminal length.

## Half-plane bound

Suppose $\Re(v-q_j)\geq0$ for every remaining source. This holds on the terminal centered free lines and their prescribed left pair detour, with the small source circles inside that detour. For $h\geq0$,

\[
|v+h-q_j|^2-|v-q_j|^2
=2h\Re(v-q_j)+h^2\geq0.
\]

The same inequality applies with $v+1$ in place of $v$. Consequently

\[
\boxed{
|\mathcal A_L(v;q)|\leq S_L:=\sum_{h\geq0}a_{L,h}.
}
\tag{2}
\]

Every finite truncation satisfies the same bound. At fixed $L$ and bounded sources, the polynomial ratio in (1) tends to one as $|\Im v|\to\infty$ on a fixed admissible vertical line. Dominated convergence then gives $\mathcal A_L(v;q)\to S_L$. Thus $S_L$ is the sharp uniform multiplier envelope on those lines; it is not a positivity statement about the full contour source.

## Exact length generating function

For $0\leq z<1$, write

\[
S_L(z)=\sum_{h\geq0}z^h
\frac{(L+h)!(L+h+1)!}{h!(h+1)!L!(L+1)!}.
\]

The elementary hypergeometric transformation gives

\[
S_L(z)=(1-z)^{-2L-1}P_L(z),
\quad
P_L(z)=\sum_{j=0}^{L-1}
\frac1L\binom L{j+1}\binom Lj z^j.
\tag{3}
\]

It can be verified without an asymptotic argument by multiplying the series on the left by $(1-z)^{2L+1}$ and comparing coefficients: all degrees at least $L$ cancel, and the remaining coefficients are the polynomial displayed in (3).

Let $C(t;z)=\sum_{L\geq1}P_L(z)t^L$. The binomial coefficient formula is equivalently

\[
P_L(z)=\frac1L[u^{L-1}](1+u)^L(1+zu)^L.
\]

Formal coefficient extraction therefore yields the quadratic relation

\[
C=t(1+C)(1+zC),\qquad C(0;z)=0.
\tag{4}
\]

Solving this relation, substituting $z=1/4$ and $t=16x/9$, and including the factor $4/3$ from (3), gives

\[
\boxed{
\sum_{L\geq1}S_Lx^L
=\frac{3}{2x}
\left[
1-\frac{20x}{9}
-\sqrt{(1-4x)(1-4x/9)}
\right],
\qquad |x|<\frac14.
}
\tag{5}
\]

The square root is the branch equal to one at zero. For example, its first coefficient is $S_1=64/27$; the formula is algebraically valid at $L=1$ although the terminal family under discussion stops at $L\geq2$.

## Positive integral and asymptotic

Equation (5) gives the exact positive integral

\[
\boxed{
S_L=\frac{3}{2\pi}\int_{4/9}^{4}
y^{L-1}\sqrt{(4-y)(y-4/9)}\,dy,
\qquad L\geq1.
}
\tag{6}
\]

For a direct verification, sum the geometric series for the integral's length generating function and use

\[
\int_A^B\frac{\sqrt{(B-y)(y-A)}}{z-y}\,dy
=\pi\left[z-\frac{A+B}{2}
-\sqrt{(z-A)(z-B)}\right].
\]

This identity follows by $y=(A+B)/2+(B-A)\cos\theta/2$, with the root branch chosen by its large-$z$ behavior. It gives precisely (5) with $A=4/9$, $B=4$. Thus (6) is an identity for the majorant coefficients, not an imposed probabilistic representation of the physical weights.

Set $y=4x$ in (6). Then

\[
4^{-L}S_L
=\frac6\pi\int_{1/9}^{1}
x^{L-1}\sqrt{(1-x)(x-1/9)}\,dx.
\tag{7}
\]

Since $\sqrt{x-1/9}\leq2\sqrt2/3$,

\[
\boxed{
4^{-L}|\mathcal A_L(v;q)|
\leq4^{-L}S_L
\leq 2\sqrt{\frac2\pi}\,
\frac{\Gamma(L)}{\Gamma(L+3/2)}.
}
\tag{8}
\]

The beta integral gives the last expression. In particular, the right side is $O(L^{-3/2})$ with an absolute constant.

The bound has the exact leading asymptotic. In (7), substitute $x=1-u/L$ and apply dominated convergence, using the exponential bound on $(1-u/L)^{L-1}$. This yields

\[
\boxed{
S_L\sim2\sqrt{\frac2\pi}\,4^L L^{-3/2}
\qquad(L\to\infty).
}
\tag{9}
\]

This proof requires no inference of a scaling profile from a coefficient exponent.

## Physical scope

The multiplier in (1) is independent of counting parameter, separation and time. Its bound therefore remains valid when it multiplies the complete physical counting/spatial source. On the terminal free cycles, the remaining ordinary one-train density can be integrated using its fixed-order absolute bound. The source factor (1) itself introduces at most the explicit length growth (9).

The normalization $4^{-L}$ in (8) compensates this multiplier's exponential growth only. Other factorials, determinants, source integrals, train partitions and negative-anchor stopping terms remain in the complete correlation. No uniform-in-time estimate for those remaining factors, no all-terminal-length interchange, and no dominance of the complete-train family is claimed. The result supplies an actual length-uniform estimate for one resummed positive-anchor factor while preserving the unresolved collective problem.
