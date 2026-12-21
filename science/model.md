# Fixed-contact channel and calibration contract

This page treats one fixed duration and the accumulated extra dephasing strength. The [duration-menu theorem](duration-menu.md) extends the contract to a shared unknown physical dephasing rate across several supplied durations; the fixed-slot formula here remains its one-duration benchmark.

## 1. Thermalization with a separately unknown coherence decay

Use the energy basis $`\{|0\rangle,|1\rangle\}`$ of a probe qubit, with ground state first and known positive gap $`E=\hbar\Delta`$. A thermal contact of fixed duration maps the input density matrix $`\rho`$ to $`\sigma=\mathcal E_{\theta,d}(\rho)`$ as

```math
\sigma_{00}=(1-a)\rho_{00}+b\rho_{11},
```

```math
\sigma_{11}=a\rho_{00}+(1-b)\rho_{11},
```

```math
\sigma_{01}=c\rho_{01},
```

with Hermitian-conjugate lower off-diagonal entry. Here $`a=a(\theta)`$ is the excitation probability of a ground input, $`b=b(\theta)`$ the relaxation probability of an excited input, and $`c=c(\theta,d)`$ the real coherence-transfer factor in the rotating frame. The scalar parameter of interest $`\theta`$ is a temperature coordinate, and $`d`$ is an independent nuisance parameter. The population law is known as a function of $`\theta`$: it has no $`d`$ dependence.

Define stay probabilities and normalized coherence by

```math
A=1-a,\qquad B=1-b,\qquad r=\frac{c}{\sqrt{AB}}.
```

At the nominal parameter point assume continuously differentiable channel functions, $`0\lt a,b\lt 1`$, $`\lvert r\rvert\lt 1`$, and $`r_d\ne0`$. The subscripts $`\theta`$ and $`d`$ denote partial derivatives evaluated at that point. The model contains an open neighborhood of that point, with the nuisance independently adjustable in both directions locally. The displayed positivity conditions ensure complete positivity: the only nondiagonal block of the Choi matrix is the stay-amplitude block, whose determinant is $`AB-c^2`$. The complementary probabilities guarantee trace preservation.

A physical realization uses a qubit coupled for time $`\tau`$ to a bosonic thermal bath with known relaxation-rate coefficient $`\gamma`$. In the conventional rotating-frame Markov model, write

```math
\theta=\frac{\hbar\Delta}{k_B T},\qquad
\bar n=\frac{1}{e^\theta-1},\qquad
p=\frac{\bar n}{2\bar n+1},\qquad
\eta=e^{-\gamma\tau(2\bar n+1)}.
```

Then

```math
a=p(1-\eta),\qquad b=(1-p)(1-\eta),\qquad
c=\sqrt{\eta}\,e^{-d},
```

where $`d\gt 0`$ is the dimensionless *extra* pure-dephasing strength accumulated during the contact. It is fixed across all invocations but independently unknown. The gap, $`\gamma`$ and $`\tau`$ are supplied. One may equivalently parameterize the dephasing via its physical rate and $`\tau`$, with the corresponding Fisher-information Jacobian. The normalized coherence satisfies

```math
AB=\eta+p(1-p)(1-\eta)^2>\eta,
\qquad r_d=-r\ne0.
```

Thus the channel satisfies the regular local hypotheses at all finite positive temperatures, relaxation contact strength, and interior finite positive dephasing. The same theorem applies to the more general displayed population/coherence model; it does not require a Gibbs law.

## 2. Which resources are available?

- Exactly $`N\ge1`$ calls to the fixed channel, each with a fresh inaccessible environment. Calls may be made on arbitrary probe states, including parts of entangled registers.
- Arbitrary parameter-independent controls, noiseless ancillary systems, memory, instruments, classical feed-forward and final collective measurements. Interleaved controls do not give access to the bath or its dilation. The duration of the thermal channel itself cannot be changed, and the controller cannot intervene inside it.
- An optional, independent classical calibration record $`Y`$ has a regular likelihood depending only on $`d`$. Its local Fisher information about $`d`$ is *J* ≥ 0. It has no direct temperature information. It may be supplied before the channel calls, and the strategy may condition on it. Its independence means that given the two parameters, no unmodeled common environmental randomness correlates it with the channel sequence. We count its information as a separate resource, not as a free known nuisance.
- Every channel call and every outcome are counted, including any failure flags. There is no postselected precision claim. Parameter-independent randomization is allowed.

The local nominal point $`(\theta_0,d_0)`$ is the point at which inputs, measurements and estimators are compared; controls may be designed using those numerical nominal values, but have no derivative with respect to the actual parameters. The calibration likelihood and sensed output are assumed regular enough for the Fisher-information and scalar Cramér–Rao identities below; for example an experiment with a differentiable-in-quadratic-mean statistical model and estimators of finite variance.

## 3. The charged precision objective

For a scalar random estimate $`\widehat\theta`$, require local unbiasedness with respect to both directions:

```math
\mathbb E_0[\widehat\theta]=\theta_0,\qquad
\left.\partial_\theta\mathbb E[\widehat\theta]\right|_0=1,
\qquad
\left.\partial_d\mathbb E[\widehat\theta]\right|_0=0.
```

The third condition is essential. Treating the coherence decay as an uncertain nuisance while optimizing only the first two conditions would still give a calibrated one-parameter bound rather than a robust temperature bound.

Define $`I^*(N,J)`$ as the supremum of reciprocal variance at the nominal point among all protocols and scalar estimators satisfying these conditions. If there is no finite-variance estimator, the available information is zero. This definition does not presume that arbitrary multi-parameter quantum Fisher information matrices can be saturated simultaneously.

The information of one energy-basis experiment is

```math
F_0=\frac{a_\theta^2}{aA},\qquad
F_1=\frac{b_\theta^2}{bB}.
```

These are the classical Bernoulli Fisher informations from ground input and excited input, respectively. Both experiments have zero sensitivity to $`d`$. Define, for a weight $`0\le w\le1`$,

```math
F_w=wF_0+(1-w)F_1,\qquad
C_w=\frac{4w(1-w)AB}{(wA+(1-w)B)(1-r^2)}.
```

The coefficient $`C_w`$ measures how much normalized-coherence sensitivity survives in the energy-correlated probe and reference described in [attainment](calibration-frontier.md). It is nonnegative and vanishes at the two energy-basis endpoints.

## 4. Main theorem: exact calibration frontier

For any integer $`N\ge1`$ under the resource contract above, put $`j=J/N`$. The optimal nuisance-efficient information is

```math
\boxed{
 I^*(N,J)=N f(j),\qquad
 f(j)=\max_{0\le w\le1}\left[
 F_w+\frac{C_w r_\theta^2 j}{j+C_w r_d^2}
 \right].
}
```

For finite positive $`j`$, the formula is well-defined for all $`w`$, including the endpoints. At $`j=0`$, the coherence term is defined as zero even when $`C_w=0`$. The limit $`j\to\infty`$ is the best calibrated information,

```math
f(\infty)=\max_{0\le w\le1}(F_w+C_w r_\theta^2).
```

This is also the optimum of the corresponding single-parameter model with $`d`$ exactly known. It is not a finite-cost calibration experiment with literally infinite Fisher information.

In particular, without independent calibration,

```math
I^*(N,0)=N\max\{F_0,F_1\}.
```

Thus energy preparation and energy readout attain the optimum even against arbitrary allowed coherent adaptation. No additional coherence information is robust to the independent unknown dephasing. At finite *J*, a product of energy-correlated probe–reference states with one selected common weight and local scalar score measurements attains the formula. Whenever the right-hand side is positive, its inverse is the minimum possible nominal variance, exactly for finite $`N`$.

The proof in [adaptive converse](adaptive-converse.md) and [matching frontier](calibration-frontier.md) includes singular endpoint choices. Assumptions that matter for this conclusion are revisited in [interpretation](interpretation.md).
