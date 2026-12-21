# Coherence Calibration Thermometry

**Can a finite-time thermometer regain a coherent-feedback advantage without separately calibrating its dephasing?** Varying the duration of otherwise identical thermal contacts can recover that advantage. At a single duration, unknown dephasing eliminates it; a prescribed menu of two durations can supply its own calibration. A finite two-duration experiment gives more than **2.08 times** the information of any classical-feedback controller, even one that keeps the sensing qubit coherent between contacts.

These results distinguish the number of contacts from their total exposure time.

| Resource | Result |
| --- | --- |
| One duration, unknown dephasing, no side calibration | Energy preparation and readout are exactly optimal. |
| One duration, independent calibration | Exact information frontier in the supplied calibration Fisher information. |
| A prescribed finite duration menu | [Exact adaptive frontier](science/duration-menu.md), attained by randomizing over at most two settings. |
| Two durations, no side calibration | [Strict coherent-feedback gap](science/coherent-feedback-gap.md), exceeding a factor 2.08 in an explicit finite experiment. |
| Only total exposure time charged, arbitrarily short contacts and cost-free reset | [Exact energy-probe rate](science/contact-time.md); no coherent advantage in this idealization. |

## The fixed-duration benchmark

A qubit interacts with a thermal bath for the same duration on each of $`N`$ calls. The energy gap and population-relaxation law are supplied. Temperature coordinate $`\theta`$ and an extra positive dephasing parameter $`d`$ are independently unknown. The bath is inaccessible, but the receiver may use protected ancillas, interleaved controls, arbitrary measurement feedback and a final joint measurement. A separate, independent calibration record may supply Fisher information *J* about dephasing alone.

Let $`a(\theta)`$ and $`b(\theta)`$ be the excitation and relaxation probabilities, and let $`c(\theta,d)`$ be the coherence transfer. Define

```math
A=1-a,\qquad B=1-b,\qquad r=\frac{c}{\sqrt{AB}},
\qquad F_0=\frac{a_\theta^2}{aA},\qquad F_1=\frac{b_\theta^2}{bB}.
```

At every regular interior operating point with $`r_d\ne0`$, the optimum local nuisance-adjusted Fisher information per call is

```math
f(j)=\max_{0\le w\le1}
\left[wF_0+(1-w)F_1+
\frac{C_w r_\theta^2 j}{j+C_w r_d^2}\right].
```

```math
C_w=\frac{4w(1-w)AB}{(wA+(1-w)B)(1-r^2)},
\qquad j=J/N.
```

The zero-calibration term is interpreted as zero, including at the endpoint weights. In particular,

| Calibration supplied | Optimal information per contact |
|---|---|
| None | $`f(0)=\max(F_0,F_1)`$ |
| Finite independent information | Exact scalar optimization above |
| Perfectly known dephasing | Calibrated limit of the formula ($`j\to\infty`$) |

The converse is not limited to independent probes. Along a least-favorable nuisance direction, a physical change of dephasing can keep normalized coherence $`r`$ constant. An exact Kraus representation then bounds the directional information gained at every channel call, even with adaptive coherent control. Optimizing the direction and Kraus gauge gives the full frontier.

The attaining probe is $`\sqrt{w}|00\rangle+\sqrt{1-w}|11\rangle`$ (one sensing qubit and one protected ancillary qubit), with local efficient scalar SLD readout and the separately supplied calibration score. With no calibration, the better of the two energy inputs and ordinary energy readout is optimal; no ancilla is necessary. If *J* = o(*N*), the per-contact calibration-induced improvement vanishes.

## A duration-menu thermometer

When the extra dephasing has one common unknown physical rate $`\nu`$ rather than an independently adjustable value at each setting, choose a duration $`\tau`$ from a prescribed positive menu. The [menu theorem](science/duration-menu.md) gives the exact inverse variance per call, in the same local scalar objective:

```math
\frac{I^*(N,J)}{N}=\min_{z\in\mathbb R}
\left[\frac{J}{N}z^2+\max_{\tau,w}
\left\{F_{\tau,w}+C_{\tau,w}(r_{\tau,\theta}+zr_{\tau,\nu})^2\right\}\right].
```

Here $`F_{\tau,w}`$ is the weighted population information at that duration and $`C_{\tau,w}`$ is its normalized-coherence coefficient. One common nuisance tangent must account for every supplied duration. A matched experiment with no independent calibration is:

- Dimensionless inverse temperature 0.1 and relaxation coefficient 1 in fixed time units; true unknown dephasing rate 0.001.
- Allowed durations 0.005 and 0.125, each selected with probability one half.
- A Bell probe with one protected reference during each call, measured by its efficient local scalar score.

The attainable information per call exceeds 12.22; every allowed classical-feedback controller has information below 5.866. The comparison includes adaptive duration selection and arbitrary single-qubit controls, without requiring the classical controller to measure and reset after every call. The [analytical converse and outward numerical bounds](science/coherent-feedback-gap.md) prove the separation. In an ordered high-temperature family of prescribed menus the per-contact advantage can become arbitrarily large. It does not claim a gain over protocols permitted every possible duration or free division into arbitrarily short contacts.

## A matched thermometry example

A [December 2026 study](https://arxiv.org/abs/2612.04655) shows a nearly twofold coherent-control advantage in a calibrated thermal channel. Reproducing its representative temperature and fixed contact, we add the same small positive dimensionless dephasing $`d=0.001`$ in all rows of the comparison below. The absolute information values are for dimensionless inverse temperature, not for kelvin.

| Knowledge of the same channel's dephasing | Optimum information per contact |
|---|---:|
| None | 1.06654 |
| Independent calibration *J/N* = 0.01 | 14.28098 |
| Independent calibration *J/N* = 0.1 | 26.21009 |
| Exact prior calibration | 28.95268 |

A calibrated Bell-input measurement already gives 28.82948, greater than 1.96 times the previously established no-dephasing classical-feedback upper bound at this operating point. The collapse in the uncalibrated row is a loss of usable parameter information, not simply physical decoherence. The earlier work's calibrated advantage remains valid in its stated model.

## Read the science

| Question | Source |
|---|---|
| What is the exact channel, calibration resource and estimation task? | [Model and main claim](science/model.md) |
| Why can no adaptive coherent strategy exceed the bound? | [Adaptive converse](science/adaptive-converse.md) |
| Why is the finite-calibration curve exact and attainable? | [Calibration frontier](science/calibration-frontier.md) |
| How can duration diversity self-calibrate, and what is the exact menu frontier? | [Duration-menu theorem](science/duration-menu.md) |
| Does the gain beat every classical-feedback controller, including a retained coherent sensor? | [Matched coherent-feedback comparison](science/coherent-feedback-gap.md) |
| What if elapsed contact time, not calls, is charged? | [Time-only boundary](science/contact-time.md) |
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
python verification/verify-menu.py
```

See the [verification guide](verification/README.md) for the tests and expected output. The fixed-contact checks support the exact algebra and illustrative parameter values. The menu suite also gives outward interval bounds for the finite separation and checks the affine Bloch increment and local efficient-score construction. The arbitrary-adaptive results follow from the written proofs.

## Scope

The results concern regular **local** scalar estimation, unbiased to first order in temperature and nuisance, with independent inaccessible environments. The menu results count every contact in a prescribed menu; its two durations are fixed design settings and share one unknown physical dephasing rate. The time-only limit instead permits arbitrarily short contacts and free resets. None claims global minimax precision, a boundary-nuisance law at zero dephasing, control inside the microscopic bath interaction, or a physical implementation advantage with uncharged control overhead. The independent calibration Fisher information is a statistical resource, not a model of the physical cost of obtaining it.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
