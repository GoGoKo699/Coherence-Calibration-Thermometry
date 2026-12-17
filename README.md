# Coherence Calibration Thermometry

**How much of the quantum-memory advantage of a finite-time thermometer survives when its coherence decay is not calibrated?** At a fixed contact duration, even arbitrarily weak independent unknown pure dephasing removes the entire local precision advantage of coherent feedback. We give an exact calibration-information frontier, including a converse for arbitrary adaptive quantum strategies and a simple attaining experiment.

A qubit interacts with a thermal bath for the same duration on each of $`N`$ calls. The energy gap and population-relaxation law are supplied. Temperature coordinate $`\theta`$ and an extra positive dephasing parameter $`d`$ are independently unknown. The bath is inaccessible, but the receiver may use protected ancillas, interleaved controls, arbitrary measurement feedback and a final joint measurement. A separate, independent calibration record may supply Fisher information $`J`$ about dephasing alone.

Let $`a(\theta)`$ and $`b(\theta)`$ be the excitation and relaxation probabilities, and let $`c(\theta,d)`$ be the coherence transfer. Define

```math
A=1-a,\qquad B=1-b,\qquad r=\frac{c}{\sqrt{AB}},
\qquad F_0=\frac{a_\theta^2}{aA},\qquad F_1=\frac{b_\theta^2}{bB}.
```

At every regular interior operating point with $`r_d\ne0`$, the optimum local nuisance-adjusted Fisher information per call is

```math
\begin{aligned}
f(j)&=\max_{0\le w\le1}
\left[wF_0+(1-w)F_1+
\frac{C_w r_\theta^2 j}{j+C_w r_d^2}\right],\
C_w&=\frac{4w(1-w)AB}{(wA+(1-w)B)(1-r^2)},
\qquad j=J/N.
\end{aligned}
```

The zero-calibration term is interpreted as zero, including at the endpoint weights. In particular,

| Calibration supplied | Optimal information per contact |
|---|---|
| None | $`f(0)=\max(F_0,F_1)`$ |
| Finite independent information | Exact scalar optimization above |
| Perfectly known dephasing | Calibrated limit of the formula ($`j\to\infty`$) |

The converse is not limited to independent probes. Along a least-favorable nuisance direction, a physical change of dephasing can keep normalized coherence $`r`$ constant. An exact Kraus representation then bounds the directional information gained at every channel call, even with adaptive coherent control. Optimizing the direction and Kraus gauge gives the full frontier.

The attaining probe is $`\sqrt{w}|00\rangle+\sqrt{1-w}|11\rangle`$ (one sensing qubit and one protected ancillary qubit), with local efficient scalar SLD readout and the separately supplied calibration score. With no calibration, the better of the two energy inputs and ordinary energy readout is optimal; no ancilla is necessary. If $`J=o(N)`$, the per-contact calibration-induced improvement vanishes.

## A matched thermometry example

A [December 2026 study](https://arxiv.org/abs/2612.04655) shows a nearly twofold coherent-control advantage in a calibrated thermal channel. Reproducing its representative temperature and fixed contact, we add the same small positive dimensionless dephasing $`d=0.001`$ in all rows of the comparison below. The absolute information values are for dimensionless inverse temperature, not for kelvin.

| Knowledge of the same channel's dephasing | Optimum information per contact |
|---|---:|
| None | 1.06654 |
| Independent calibration $`J/N=0.01`$ | 14.28098 |
| Independent calibration $`J/N=0.1`$ | 26.21009 |
| Exact prior calibration | 28.95268 |

A calibrated Bell-input measurement already gives 28.82948, greater than 1.96 times the previously established no-dephasing classical-feedback upper bound at this operating point. The collapse in the uncalibrated row is a loss of usable parameter information, not simply physical decoherence. The earlier work's calibrated advantage remains valid in its stated model.

## Read the science

| Question | Source |
|---|---|
| What is the exact channel, calibration resource and estimation task? | [Model and main claim](science/model.md) |
| Why can no adaptive coherent strategy exceed the bound? | [Adaptive converse](science/adaptive-converse.md) |
| Why is the finite-calibration curve exact and attainable? | [Calibration frontier](science/calibration-frontier.md) |
| What changes experimentally, and what remains outside the claim? | [Interpretation](science/interpretation.md) |
| Where do the established ingredients and closest comparisons come from? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

Start with the [scientific index](science/README.md) for the connected proof route.

## Learn the project

The single educational anchor is **Jun Suzuki, Yuxiang Yang and Masahito Hayashi, _Quantum state estimation with nuisance parameters_ (2020; corrected in 2024)**. The [anchor and bridge](learning/ANCHOR.md) connect nuisance-score projection and the scalar SLD to the thermal-channel problem.

The [30-milestone map](learning/MILESTONES.md) builds from the channel and estimation ingredients to the unrestricted adaptive converse and attained calibration frontier. The [worked tutorial](learning/TUTORIAL.md) and [LLM reading guide](llms.txt) give complementary explanatory and direct-proof routes.

## Reproduce the finite checks

From the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

See the [verification guide](verification/README.md) for the tests and expected output. Numerical checks support the exact algebra and illustrative parameter values; the general adaptive result follows from the written proof.

## Scope

The result concerns a regular **local** scalar estimate that is unbiased to first order in both the temperature and nuisance directions, independent inaccessible environments, and identical fixed-duration contacts. It does not establish a global minimax precision law, a boundary-nuisance law at exactly zero dephasing, or optimality when controls change the bath-contact duration or access its microscopic output. The calibration resource is separately supplied nuisance-only Fisher information, not a free extra experiment or a claim about the physical cost of obtaining that information.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
