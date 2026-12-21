# Worked example: calibration is not just a noise level

Consider repeated qubit contacts of one fixed duration. Each contact begins with a fresh inaccessible environment; the thermometer gap and relaxation coupling are known. Its inverse temperature in dimensionless units is unknown. A second physical parameter is the strength of independent pure dephasing during the contact. We seek a local estimate of temperature that is insensitive, to first order, to the unknown dephasing strength.

## 1. Begin with a thermometer that needs no phase coherence

Prepare the ground state and measure the output energy. Probability $`a`$ of observing an excitation depends on temperature but not on pure dephasing. Its binary Fisher information is

```math
F_0=\frac{a_\theta^2}{a(1-a)}.
```

Preparing the excited state instead gives probability $`b`$ of relaxation and information

```math
F_1=\frac{b_\theta^2}{b(1-b)}.
```

The better of the two experiments is a feasible, nuisance-insensitive benchmark. An unknown dephasing parameter imposes no penalty on these energy statistics. The interesting question is whether coherent control, memory or ancilla can do better.

## 2. Add a protected ancillary qubit

Prepare

```math
|\psi_w\rangle=\sqrt{w}|00\rangle+\sqrt{1-w}|11\rangle.
```

Retain the first qubit as a protected reference and send the second through the thermal contact. In the basis of reference followed by probe, the joint output has two jump outcomes $`|10\rangle, |01\rangle`$ and a no-jump block on $`|00\rangle, |11\rangle`$. The latter contains the off-diagonal element $`c\sqrt{w(1-w)}`$. With $`A=1-a`$, $`B=1-b`$, the normalized coherence is $`r=c/\sqrt{AB}`$.

The temperature score has a population part and a coherence part. The coherence contribution to the two-parameter SLD Fisher matrix is a rank-one matrix:

```math
C_w\begin{pmatrix}
r_\theta^2&r_\theta r_d\\
r_\theta r_d&r_d^2
\end{pmatrix},
\qquad
C_w=\frac{4w(1-w)AB}{[wA+(1-w)B](1-r^2)}.
```

If dephasing is supplied exactly, this contributes $`C_w r_\theta^2`$ temperature information per call. But when it is unknown, a variation in temperature accompanied by a variation in dephasing can keep $`r`$ unchanged. In particular for the given model $`r_d\ne0`$, take $`\theta'=1`$ and $`d'=-r_\theta/r_d`$. The rank-one contribution disappears from that tangent. A temperature estimator robust to the nuisance must work on this tangent too.

## 3. Pay for a separate calibration record

Suppose independent classical calibration data carries Fisher information *J* about dephasing only. There are $`N`$ fixed-duration thermal contacts, so write $`j=J/N`$. Its contribution per thermal contact to the nuisance Fisher entry is $`j`$. The state's Schur complement is

```math
f_w(j)=wF_0+(1-w)F_1+
C_w r_\theta^2\frac{j}{j+C_w r_d^2}.
```

The fraction multiplying the coherence information interpolates between zero and one. The exact optimum is $`f(j)=\max_{0\le w\le1} f_w(j)`$: the [adaptive converse](../science/adaptive-converse.md) shows that no permitted adaptive architecture beats it; the [state calculation and local receiver](../science/calibration-frontier.md) show attainment at the nominal point.

## 4. A representative numerical comparison

At the operating point with dimensionless inverse temperature about 0.0503124, fixed relaxation coupling times duration about 0.131947, and true extra dephasing strength 0.001, the binary information values are about 1.06654 and 0.004328. Information values below are per contact in the dimensionless inverse-temperature coordinate, not in kelvin.

| Independently supplied calibration FI per contact | Optimal nuisance-efficient FI per contact |
|---|---:|
| 0 (dephasing independently unknown) | 1.06654 |
| 0.01 | 14.28098 |
| 0.1 | 26.21009 |
| Known dephasing | 28.95268 |

All rows use the same physical channel. The large difference arises from the amount of independent calibration information, rather than changing true noise. To recover half of the difference between the first and last rows, the frontier needs approximately 0.0110818 dimensionless calibration FI per contact. The numbers are rounded numerical evaluations of the analytic frontier, not measurements from an experiment. Use the [verification route](../verification/README.md) to reproduce them.

## 5. Let the thermometer vary the duration

Now allow two specified durations with one shared unknown physical dephasing rate. The duration changes the accumulated dephasing but does not introduce another independent nuisance. One duration has a normalized-coherence tangent that cancels its coherence score; the other duration can have a different cancelling tangent.

A random duration label has no temperature or rate derivative of its own. Thus average the two information matrices *before* eliminating the common nuisance. Independently eliminating it for each duration would discard the information available from comparing the two outcomes. The [duration-menu theorem](../science/duration-menu.md) shows that two active settings suffice to attain the exact arbitrary-adaptive optimum, with a single protected reference and a labelled scalar measurement.

For nominal inverse temperature 0.1, relaxation coefficient 1, true unknown physical dephasing rate 0.001 and permitted durations 0.005 and 0.125, consider a fair random choice of duration and a Bell probe. The projected information exceeds 12.22 per call. A classical-feedback controller, even if it keeps the sensing qubit coherent between contacts and adapts the duration, has information below 5.866 per call. This is a factor greater than 2.08, with no independent calibration.

To see why the classical proof must be more than a one-probe QFI calculation, suppose a probe comes into a contact already carrying information. Its output tangent includes the transformed input tangent and the change of the channel itself. The proof uses the Bloch metric to bound the **increment** of this information for every possible input and tangent, then adds those increments using the channel and classical-record chain rule. See the [complete comparison and finite certificate](../science/coherent-feedback-gap.md).

## 6. Count the resource that the device actually limits

The duration-menu example is a comparison at the same prescribed menu and number of calls. It is not a comparison against a device allowed to interrupt the thermal semigroup at arbitrarily many free resets. If only total exposure time is charged and there is no cost to making or measuring many short contacts, the [time-only theorem](../science/contact-time.md) shows that energy clicks already achieve the exact attainable rate. Its mathematical proof subdivides the semigroup *for the converse* without introducing any physical operations between the virtual pieces.

These three statements fit together: single-duration ignorance loses coherent gain; a fixed menu can restore it; cost-free fine control changes the accounting and admits an energy-only optimum. None claims global minimax precision or a device's practical wall-clock advantage. See [physical interpretation and scope](../science/interpretation.md).
