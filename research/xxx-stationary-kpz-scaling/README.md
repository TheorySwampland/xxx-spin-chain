# Stationary KPZ exploration

The exploration is active. The fixed XXX-chain conjecture has not been proved or disproved. The analytic work establishes exact reformulations, transport and response constraints, and explicit giant-string data for a possible dynamical resummation.

Read [ENTRY.md](ENTRY.md) in full when resuming. The authoritative problem is [Physics Atlas 98](input/98-xxx-stationary-kpz-scaling.md), with provenance in [the input guide](input/README.md). The input has been preserved.

## Current result

The [research report](output/report.md) gives the current assessment, evidence, and continuation priority.

## Microscopic route

| Record | Main contribution | Status |
| --- | --- | --- |
| [Exact correlation structure](work/exact-structure.md) | Uniform Fourier bound, compactness, temporal spectral positivity, exact current identities | Derived |
| [Resolvent criterion](work/resolvent-criterion.md) | Averaged resolvent convergence is equivalent to the requested weak limit | Derived |
| [Thermal resolvent](work/thermal-resolvent.md) | Positive spectral sum and alternating operator-weight bounds with explicit cutoff error | Derived microscopic hierarchy |
| [Weight-resolvent asymptotic](work/weight-resolvent-asymptotic.md) | Exact third-weight fiber, spectral atom, leakage and improved two-sided bounds | Derived; higher-weight resummation missing |
| [Fusion path dynamics](work/fusion-path-dynamics.md) | Exact corner amplitudes and coherent rank-one spin resolvent | Derived representation; temporal profile missing |
| [Projected memory](work/memory-route.md) | Exact density resolvent and profile-sensitive memory target; a scalar power-law closure gives a different profile | Derived reduction; microscopic asymptotic missing |
| [Transport bound](work/transport-bound.md) | Optimized bilocal-charge bound excludes sublinear second-moment growth | Derived microscopic inequality; not a superdiffusion bound |
| [Boost identity](work/boost-identity.md) | Exact all-time drift response and the distinction between a state bias and a boost flow | Derived microscopic identity; profile response unproved |
| [Local current Hessian](work/local-current-hessian.md) | Exact \(Q_3\) current and coupling to energy and the next conserved charge | Derived local algebra |

## Giant-string route

| Record | Main contribution | Status |
| --- | --- | --- |
| [Integrable route](work/integrable-route.md) | Failure of a Markov shortcut, singular string limit, residual slow-mode hierarchy | Exact finite-volume calculation and conditional TBA analysis |
| [Giant-string measure](work/giant-string-measure.md) | Explicit susceptibility weight of mass \(1/4\) and algebraic free-streaming velocity tail | Derived equilibrium TBA limit |
| [Giant-string drift](work/giant-string-drift.md) | Common velocity shift under a finite scaled energy-current bias, with uniform control of the string sum | Derived within TBA; fluctuating-field boost covariance unproved |
| [Nonthermal boost](work/nonthermal-boost.md) | Common-frame covariance for small nonthermal giant-shell fields | Derived within TBA/GHD; does not select the two-field coupling |
| [Giant diffusion](work/giant-diffusion.md) | Full continuum diffusion form, surviving off-diagonal coupling, and screened source-edge bound | Derived GHD coefficient limit; microscopic fluctuation law missing |
| [Spin diffusion resolvent](work/spin-diffusion-resolvent.md) | Global spin-domain bound and non-KPZ profile of the complete linear surrogate | Derived surrogate exclusion; not a microscopic counterexample |
| [Giant current vertex](work/giant-vertex.md) | Full nonlinear current Hessian, resonant null condition and singular spin/current projection | Derived TBA vertex; nonlinear resummation missing |
| [Zero-field boundary](work/zero-field-boundary.md) | Susceptibility escapes finite giant labels as the field ratio vanishes | Derived singular-limit constraint |

## Static law and effective model

| Record | Main contribution | Status |
| --- | --- | --- |
| [Critical-cell fluctuation](work/critical-cell-fluctuation.md) | Exact Gaussian spin limit and failure of independent frozen-charge giant counts | Derived static constraint |
| [Collective static law](work/giant-static-law.md) | Exact SU(2) cell law, surviving magnetic descendants, and nonlinear entropy/tilt contraction | Derived collective law; spatial giant-label measure unconstructed |
| [Hydrodynamic route](work/hydrodynamic-route.md) | Coupling selection, symmetry, boost and matrix Burgers analysis | Effective-model derivation; microscopic matching missing |
| [Matrix route](work/matrix-route.md) | Auxiliary coupled-KPZ construction and tangent response; limits of matrix Cole–Hopf methods | Effective-model result; microscopic identification missing |

The derivations are exploratory and have not undergone independent review. No numerical simulation was performed. A targeted [exact Pauli calculation](work/local-current-algebra.py) resolves the local-current coefficient and records its thermodynamic contractions.

## Continuation

The central target is the momentum-averaged low-frequency resolvent in [the equivalence theorem](work/resolvent-criterion.md). The exact weight-three calculation identifies spin-current acceleration coupled to a distant spin as the next leakage channel. Its weight-four return operator and the corresponding higher-weight correction are concrete targets within the positive hierarchy.

The complete linear giant surrogate has now been excluded as a source of the KPZ profile. A viable giant route must retain the singular zero-field spin/orientation sector and resum the calculated nonlinear current vertex with the correct collective fluctuation law. The exact fusion-path representation supplies a separate microscopic way to retain that orientation and its coherences. None of these constructions yet identifies the stationary profile.

Progress and source scope are recorded in the report and linked derivations; there is no running computation to resume.
